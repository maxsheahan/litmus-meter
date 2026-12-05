#!/usr/bin/env python3
"""Print 10 ms RMS levels (dBFS) of the hearing source around a time. Usage: levels.py <src> <start_s> <dur_s>"""
import sys, subprocess, struct, math
src, st, du = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(st), "-t", str(du), "-i", src, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                   capture_output=True, check=True).stdout
n = len(b) // 2; x = struct.unpack("<%dh" % n, b); w = 160
out = []
for i in range(0, n - w, w):
    r = math.sqrt(sum(v * v for v in x[i:i + w]) / w) or 1e-9
    out.append("%.2f:%.0f" % (st + i / 16000, 20 * math.log10(r / 32768)))
print("  ".join(out))
