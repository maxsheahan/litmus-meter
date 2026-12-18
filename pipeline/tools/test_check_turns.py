import unittest
import numpy as np
import check_turns as ct

SR = 16000
_check_footage = ct.check_footage   # test_rubric swaps the module's function out; keep the real one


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


class Footage(unittest.TestCase):
    def test_reference_frames_tell_a_non_warren_host_from_the_guest(self):
        import os, subprocess, tempfile
        from PIL import Image
        d = tempfile.mkdtemp()
        host, guest = os.path.join(d, "h.jpg"), os.path.join(d, "g.jpg")
        Image.new("RGB", (320, 180), (40, 40, 60)).save(host)      # dark suit
        Image.new("RGB", (320, 180), (200, 190, 170)).save(guest)  # light backdrop
        vid = os.path.join(d, "v.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=0x28283c:s=320x180:d=4", "-pix_fmt", "yuv420p", vid], check=True)
        self.assertEqual(ct.host_on_screen(vid, 0, 3, {"host": host, "guest": guest}), 1.0)
        self.assertEqual(ct.host_on_screen(vid, 0, 3, {"host": guest, "guest": host}), 0.0)
        spec = {"pages": [{"role": "interviewer", "ack": False, "t0": 0.0, "t1": 3.5, "words": [{"w": "x"}]}]}
        self.assertEqual(_check_footage(spec, vid, {"host": host, "guest": guest}), [])
        self.assertEqual(len(_check_footage(spec, vid)), 1)   # the teal-blazer default sees no host


if __name__ == "__main__":
    unittest.main()
