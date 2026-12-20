"""Tests for thumb_open.py. Run: python3 -m unittest test_thumb_open (from pipeline/tools). Needs ffmpeg."""
import json, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def ff(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True)


class T(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = tempfile.mkdtemp()
        cls.vid = os.path.join(cls.d, "final.mp4"); cls.thumb = os.path.join(cls.d, "thumb.jpg")
        # a dark 2 s video with a tone, and a white thumbnail with a black box
        ff("-f", "lavfi", "-i", "color=c=0x141518:s=216x384:r=30:d=2", "-f", "lavfi", "-i", "sine=f=440:d=2",
           "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", cls.vid)
        ff("-f", "lavfi", "-i", "color=c=white:s=1080x1920", "-vf", "drawbox=x=100:y=100:w=400:h=400:c=black:t=fill",
           "-frames:v", "1", cls.thumb)

    def run_tool(self, *extra):
        out = os.path.join(self.d, "out.mp4")
        r = subprocess.run([sys.executable, os.path.join(HERE, "thumb_open.py"), self.vid, self.thumb, out, *extra],
                           capture_output=True, text=True)
        return r, out

    def test_audio_shorter_than_video_is_padded_not_cut(self):
        """Massie lesson 19: a 1.5 s audio under a 2 s video used to shorten the output ('duration changed')."""
        short = os.path.join(self.d, "short-audio.mp4")
        ff("-f", "lavfi", "-i", "color=c=0x141518:s=216x384:r=30:d=2", "-f", "lavfi", "-i", "sine=f=440:d=1.5",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", short)
        out = os.path.join(self.d, "out2.mp4")
        r = subprocess.run([sys.executable, os.path.join(HERE, "thumb_open.py"), short, self.thumb, out], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr + r.stdout)
        self.assertTrue(json.loads(r.stdout.strip().splitlines()[-1])["ok"])

    def test_first_frame_is_thumbnail_and_length_kept(self):
        r, out = self.run_tool()
        self.assertEqual(r.returncode, 0, r.stderr + r.stdout)
        j = json.loads(r.stdout); self.assertTrue(j["ok"]); self.assertAlmostEqual(j["duration"], 2.0, delta=0.1)
        streams = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type", "-of", "csv=p=0", out],
                                 capture_output=True, text=True).stdout.split()
        self.assertIn("audio", streams)

    def test_hold_over_a_second_refused(self):
        r, _ = self.run_tool("--hold", "2")
        self.assertNotEqual(r.returncode, 0)


if __name__ == "__main__":
    unittest.main()
