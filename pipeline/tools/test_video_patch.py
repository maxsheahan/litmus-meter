import json, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import video_patch

def mk(p, color, secs, w=320, h=180, tone=440):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"color=c={color}:s={w}x{h}:r=25:d={secs}", "-f", "lavfi", "-i", f"sine=f={tone}:d={secs}:r=48000",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(p)], check=True)

def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True, check=True).stdout)

def px(p, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", str(p), "-frames:v", "1", "-vf", "scale=1:1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True)
    return tuple(r.stdout[:3])

def test_replace_swaps_only_the_range_and_changes_length(tmp_path):
    a, p, o = tmp_path / "a.mp4", tmp_path / "p.mp4", tmp_path / "o.mp4"
    mk(a, "red", 6); mk(p, "blue", 1, w=640, h=360)
    video_patch.main(["replace", str(a), str(o), "2", "4", str(p)])
    assert abs(dur(o) - 5.0) < 0.3
    assert px(o, 1)[0] > 150 and px(o, 2.5)[2] > 150 and px(o, 4)[0] > 150

def test_overlay_covers_only_its_seconds(tmp_path):
    a, img, o = tmp_path / "a.mp4", tmp_path / "i.png", tmp_path / "o.mp4"
    mk(a, "red", 4)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "color=c=green:s=320x180", "-frames:v", "1", str(img)], check=True)
    video_patch.main(["overlay", str(a), str(o), "1", "2", str(img)])
    assert abs(dur(o) - 4.0) < 0.3
    assert px(o, 0.5)[0] > 150 and px(o, 1.5)[1] > 100 and px(o, 3)[0] > 150
