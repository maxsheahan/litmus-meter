import unittest
import numpy as np
import importlib.util, os
# a private copy of the module: test_rubric.py replaces check_turns.check_footage with a stub when both run in one process
_spec = importlib.util.spec_from_file_location("check_turns_under_test", os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_turns.py"))
ct = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ct)

SR = 16000


def tone(f, secs):
    t = np.arange(int(SR * secs)) / SR
    return (6000 * np.sin(2 * np.pi * f * t) * (1 + 0.3 * np.sin(2 * np.pi * 3 * t))).astype(np.int16)


def spec(boundary):
    w = lambda t: [{"w": "x", "t0": t, "t1": t + 0.5}]
    return {"pages": [
        {"role": "guest", "ack": False, "t0": 0.0, "t1": 4.0, "words": w(0)},
        {"role": "interviewer", "ack": False, "t0": boundary, "t1": 8.0, "words": w(boundary)},
    ]}


class Turns(unittest.TestCase):
    def test_pitch_jump_passes(self):
        x = np.concatenate([tone(120, 4), tone(240, 4)])
        bad, _ = ct.check(spec(4.0), x, SR)
        self.assertEqual(bad, [])

    def test_same_voice_across_boundary_is_flagged(self):
        # the Bessent bug: the host label starts in the middle of the guest's continuous speech
        x = tone(120, 8)
        bad, _ = ct.check(spec(4.0), x, SR)
        self.assertEqual(len(bad), 1)
        self.assertEqual(bad[0]["to"], "interviewer")


class FootageRefs(unittest.TestCase):
    """A host who is not Warren (Kennedy, 2026-12-17) is recognised from reference frames, not the teal blazer."""

    def _video(self, d, colours):
        import subprocess, os
        parts = []
        for i, c in enumerate(colours):
            f = os.path.join(d, f"p{i}.mp4")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c={c}:s=160x90:r=4:d=3", "-pix_fmt", "yuv420p", f], check=True)
            parts.append(f)
        lst = os.path.join(d, "l.txt")
        open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
        out = os.path.join(d, "v.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out], check=True)
        return out

    def test_reference_frames_label_host_and_guest_pages(self):
        import tempfile, os
        from PIL import Image
        d = tempfile.mkdtemp()
        Image.new("RGB", (160, 90), "gray").save(os.path.join(d, "h.png"))
        Image.new("RGB", (160, 90), "white").save(os.path.join(d, "g.png"))
        json_path = os.path.join(d, "turn-refs.json")
        open(json_path, "w").write('{"host": ["h.png"], "guest": ["g.png"]}')
        refs = ct.load_refs(json_path)
        v = self._video(d, ["gray", "white"])          # 0-3 s host on camera, 3-6 s guest on camera
        self.assertEqual(ct.host_on_screen(v, 0.0, 2.5, refs), 1.0)
        self.assertEqual(ct.host_on_screen(v, 3.2, 5.8, refs), 0.0)
        ok = {"pages": [{"role": "interviewer", "ack": False, "t0": 0.0, "t1": 3.0, "words": [{"w": "q"}]},
                        {"role": "guest", "ack": False, "t0": 3.1, "t1": 6.0, "words": [{"w": "a"}]}]}
        self.assertEqual(ct.check_footage(ok, v, refs), [])
        swapped = {"pages": [dict(ok["pages"][0], role="guest"), dict(ok["pages"][1], role="interviewer")]}
        self.assertEqual(len(ct.check_footage(swapped, v, refs)), 2)


if __name__ == "__main__":
    unittest.main()
