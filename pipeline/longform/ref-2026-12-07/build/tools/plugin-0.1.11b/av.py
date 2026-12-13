"""av.py: measurement mechanics for short-check (decode, loudness, envelopes, whisper). No thresholds live here;
check_short.py owns every threshold and passes what it needs. Every subprocess is waited on before returning."""
import hashlib, json, os, re, sqlite3, subprocess, tempfile, threading
import numpy as np
import scipy.signal as ss

SR = 48000


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def probe(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate,nb_frames",
             "-of", "json", path])
    j = json.loads(r.stdout)
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    num, den = v["r_frame_rate"].split("/")
    return dict(duration=float(j["format"]["duration"]), w=int(v["width"]), h=int(v["height"]), fps=float(num) / float(den),
                nb_frames=int(v.get("nb_frames", 0) or 0))


def gray_frames(path, w, h, crop=None, prefilter=None):
    """Every frame as uint8 gray (n, h, w). crop=(cw, ch, cx, cy) in source pixels before scaling; prefilter = extra ffmpeg filter."""
    vf = []
    if prefilter:
        vf.append(prefilter)
    if crop:
        vf.append("crop=%d:%d:%d:%d" % crop)
    vf.append("scale=%d:%d:flags=area" % (w, h))
    vf.append("format=gray")
    p = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", path, "-vf", ",".join(vf), "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                       capture_output=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr.decode()[-400:])
    a = np.frombuffer(p.stdout, np.uint8)
    return a.reshape(-1, h, w)


def audio(path, ch=1, sr=SR, start=None, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-nostdin"]
    if start is not None:
        cmd += ["-ss", "%.4f" % start]
    if dur is not None:
        cmd += ["-t", "%.4f" % dur]
    cmd += ["-i", path, "-vn", "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"]
    p = subprocess.run(cmd, capture_output=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr.decode()[-400:])
    a = np.frombuffer(p.stdout, np.float32)
    return a.reshape(-1, ch) if ch > 1 else a


def ebur128(path):
    """Integrated loudness, LRA and true peak from ffmpeg's ebur128 (the audits' meter)."""
    r = run(["ffmpeg", "-nostats", "-nostdin", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"])
    s = r.stderr[r.stderr.rfind("Summary:"):]
    I = float(re.search(r"I:\s+(-?[\d.]+) LUFS", s).group(1))
    LRA = float(re.search(r"LRA:\s+(-?[\d.]+) LU", s).group(1))
    tp = re.search(r"True peak:\s+Peak:\s+(-?[\d.inf]+) dBFS", s)
    return dict(I=I, LRA=LRA, TP=float(tp.group(1)) if tp else None)


# --- BS.1770 integrated loudness of an array (K-weighting, 400 ms blocks 75% overlap, -70 abs gate, -10 rel gate) ---
def _kw(sr):
    # ITU-R BS.1770-4 pre-filter (high shelf) and RLB high-pass, 48 kHz coefficients
    b1 = [1.53512485958697, -2.69169618940638, 1.19839281085285]; a1 = [1.0, -1.69065929318241, 0.73248077421585]
    b2 = [1.0, -2.0, 1.0]; a2 = [1.0, -1.99004745483398, 0.99007225036621]
    assert sr == 48000
    return (b1, a1), (b2, a2)


def lufs(x, sr=SR):
    """x: (n,) or (n, ch) float. Returns gated integrated loudness, or -inf when every block is under the absolute gate."""
    x = np.asarray(x, np.float64)
    if x.ndim == 1:
        x = x[:, None]
    if len(x) < int(0.4 * sr):
        return float("-inf")
    (b1, a1), (b2, a2) = _kw(sr)
    y = ss.lfilter(b2, a2, ss.lfilter(b1, a1, x, axis=0), axis=0)
    blk, hop = int(0.4 * sr), int(0.1 * sr)
    p = np.array([np.mean(y[i:i + blk] ** 2, axis=0).sum() for i in range(0, len(y) - blk + 1, hop)])
    L = -0.691 + 10 * np.log10(p + 1e-20)
    g = p[L > -70]
    if not len(g):
        return float("-inf")
    rel = -0.691 + 10 * np.log10(g.mean()) - 10
    g2 = p[(L > -70) & (L > rel)]
    return float(-0.691 + 10 * np.log10(g2.mean()))


def rms_db(x, sr=SR, win=0.02):
    n = int(win * sr)
    m = len(x) // n
    if m == 0:
        return np.array([])
    v = x[:m * n].reshape(m, n)
    return 20 * np.log10(np.sqrt((v.astype(np.float64) ** 2).mean(axis=1)) + 1e-9)


def env(x, sr=SR, win=0.01):
    n = int(win * sr)
    m = len(x) // n
    return np.sqrt((x[:m * n].reshape(m, n).astype(np.float64) ** 2).mean(axis=1))


def best_lag(a, b, max_lag):
    """Integer lag L (in samples of a/b) maximizing correlation of a[i] with b[i-L]; returns (L, r)."""
    best = (0, -2.0)
    for L in range(-max_lag, max_lag + 1):
        if L >= 0:
            x, y = a[L:], b[:len(b) - L] if L else b
        else:
            x, y = a[:L], b[-L:]
        n = min(len(x), len(y))
        if n < 10:
            continue
        x, y = x[:n], y[:n]
        sx, sy = x.std(), y.std()
        if sx == 0 or sy == 0:
            continue
        r = float(((x - x.mean()) * (y - y.mean())).mean() / (sx * sy))
        if r > best[1]:
            best = (L, r)
    return best


# --- whisper ---
CACHE_DB = os.environ.get("SHORT_CHECK_CACHE", os.path.expanduser("~/litmus-shorts-work/.cache/short-check-whisper.sqlite"))


class Whisper:
    """whisper-cli with a cache keyed by the exact 16 kHz PCM bytes it is fed plus the model (name and size), so identical audio is
    never transcribed twice across runs (a text-only spec change re-runs zero transcriptions) and changed audio always misses.
    Thread-safe: every window gets its own temp file. SHORT_CHECK_CACHE='' turns the disk cache off."""

    def __init__(self, model, tmpdir, cache_path=CACHE_DB):
        self.model = model; self.tmp = tmpdir; self.calls = 0; self.hits = 0; self.cache = {}; self.n = 0
        self.lock = threading.Lock()
        self.mtag = "%s:%d" % (os.path.basename(model), os.path.getsize(model))
        self.db = None
        if cache_path:
            os.makedirs(os.path.dirname(cache_path), exist_ok=True)
            self.db = sqlite3.connect(cache_path, check_same_thread=False, timeout=30)
            self.db.execute("create table if not exists w (k text primary key, v text)"); self.db.commit()

    def _path(self, ext):
        with self.lock:
            self.n += 1
            return os.path.join(self.tmp, "w%d%s" % (self.n, ext))

    def _get(self, k):
        if self.db is None:
            return None
        with self.lock:
            r = self.db.execute("select v from w where k=?", (k,)).fetchone()
            if r is not None:
                self.hits += 1
        return None if r is None else json.loads(r[0])

    def _put(self, k, v):
        with self.lock:
            self.calls += 1
            if self.db is not None:
                self.db.execute("insert or replace into w values (?, ?)", (k, json.dumps(v))); self.db.commit()

    def _key(self, kind, wav, extra=""):
        return "%s|%s|%s|%s" % (kind, self.mtag, extra, hashlib.sha1(open(wav, "rb").read()).hexdigest())

    def words(self, wav16k_path, max_len=1):
        """[(word, t0, t1)] from whisper-cli word-level segments (-ml 1)."""
        k = self._key("words", wav16k_path, str(max_len)); hit = self._get(k)
        if hit is not None:
            return [tuple(x) for x in hit]
        of = self._path("")
        r = run(["whisper-cli", "-m", self.model, "-f", wav16k_path, "-ml", str(max_len), "-sow", "-np", "-oj", "-of", of])
        if r.returncode != 0:
            raise RuntimeError(r.stderr[-400:])
        j = json.load(open(of + ".json"))
        out = []
        for s in j.get("transcription", []):
            w = s["text"].strip()
            if w:
                out.append((w, s["offsets"]["from"] / 1000.0, s["offsets"]["to"] / 1000.0))
        os.remove(of + ".json")
        self._put(k, out)
        return out

    def text_of(self, src, start, dur):
        key = (src, round(start, 3), round(dur, 3))
        if key in self.cache:
            return self.cache[key]
        wav = self._path(".wav")
        p = run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-ss", "%.3f" % max(0, start), "-t", "%.3f" % dur, "-i", src, "-ac", "1", "-ar", "16000", wav])
        if p.returncode != 0:
            raise RuntimeError(p.stderr[-300:])
        k = self._key("text", wav); t = self._get(k)
        if t is None:
            r = run(["whisper-cli", "-m", self.model, "-f", wav, "-nt", "-np"])
            if r.returncode != 0:
                raise RuntimeError(r.stderr[-400:])
            t = r.stdout.strip()
            self._put(k, t)
        os.remove(wav)
        self.cache[key] = t
        return t


def norm_words(s):
    s = s.lower().replace("\u2019", "'")
    return [w for w in re.sub(r"[^a-z0-9' ]+", " ", s).split() if w]
