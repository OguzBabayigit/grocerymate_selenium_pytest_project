import os
from datetime import datetime

def timestamp():
    return datetime.now().strftime("%Y%m%d_%H%M%S")

def screenshot_path(root, name=None):
    name = name or "screenshot"
    fname = f"{name}_{timestamp()}.png"
    path = os.path.join(root, fname)
    return path
