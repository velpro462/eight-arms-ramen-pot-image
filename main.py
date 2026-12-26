"""Copy the finished octopus ramen-chef illustration to the entry output."""

import os
import shutil

src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry-image.png")
os.makedirs("/output", exist_ok=True)
shutil.copyfile(src, "/output/entry.png")
