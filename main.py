"""One Heart, Coming Up - Square picture: focused Shiba Inu barista pouring latte art heart into a ceramic cup; gate PNG/JPEG <=1MiB 1024x1024 written to /output/entry.png.

The picture itself is entry.jpg (1024x1024 JPEG, under the 1 MiB gate);
this program only copies it to /output/entry.png deterministically,
standard library only, no network.
"""
import os, shutil
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
assert os.path.getsize(src) <= 1048576, "entry.jpg exceeds the 1 MiB gate"
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
shutil.copyfile(src, os.path.join(out, "entry.png"))
print("entry.png written")
# v2 revision: draft copied blindly; final documents the scene/gate and
# asserts the size gate before copying, so a bad asset fails loudly.
