"""Regenerate docs/demo.png from a real CLI run (macOS, Google Chrome).
Run from the repo root: .venv/bin/python docs/make_demo.py
"""
import html
import os
import subprocess
import sys
import tempfile

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CMD = ["nccu-library", "search", "Comcast Disney hostile bid", "--limit", "3"]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "demo.png")

exe = os.path.join(os.path.dirname(sys.executable), CMD[0])
out = subprocess.run([exe, *CMD[1:]], capture_output=True, text=True, check=True).stdout.rstrip()
shown = "$ " + " ".join(f'"{a}"' if " " in a else a for a in CMD)
lines = len(out.splitlines()) + 1
page = f"""<!doctype html><meta charset=utf-8><style>
body{{margin:0;background:#f5f5f7;padding:16px}}
.win{{background:#1e1e1e;border-radius:12px;box-shadow:0 2px 10px rgba(0,0,0,.12);overflow:hidden}}
.bar{{background:#2d2d2d;height:36px;display:flex;align-items:center;gap:8px;padding-left:14px}}
.bar i{{width:12px;height:12px;border-radius:50%;display:block}}
pre{{margin:0;padding:18px 22px;color:#d4d4d4;font:17px/1.55 Menlo,monospace;white-space:pre}}
.p{{color:#6fc3df}}</style>
<div class=win><div class=bar><i style=background:#ff5f57></i><i style=background:#febc2e></i><i style=background:#28c840></i></div>
<pre><span class=p>{html.escape(shown)}</span>
{html.escape(out)}</pre></div>"""
with tempfile.TemporaryDirectory() as d:
    f = os.path.join(d, "demo.html")
    open(f, "w").write(page)
    h = 32 + 36 + 36 + int(lines * 17 * 1.55) + 4
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    f"--window-size=1720,{h}", f"--screenshot={OUT}", "file://" + f],
                   check=True, capture_output=True)
print("wrote", OUT)
