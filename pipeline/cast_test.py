"""One-off: 3 scenes drawn from the cast reference sheet + the first one animated with Kling (consistency check)."""
import os
import falgen
import sys
sys.path.insert(0, os.path.dirname(__file__))
from batchlib import CAST
REF = os.path.join(os.path.dirname(__file__), "..", "state", "character", "cast_ref.jpg")
SCENES = ["Meera in her blue scrubs walking down an empty hospital corridor at 3 AM, flickering tube light, looking back over her shoulder",
          "Pihu sitting up in bed hugging her pink rabbit, staring at the half-open bedroom door, Kaali on the blanket with fur raised",
          "Meera at the front door of a small Indian flat at night, keys in hand, Kaali blocking the doorway and hissing"]
for i, sc in enumerate(SCENES, 1):
    im = falgen.image(f"{sc}. Characters (draw them exactly like this): {CAST}", f"scene_{i}.jpg", look="2d", ref=REF)
    print(i, im)
    if i == 1:
        print(falgen.video(im["url"], "Meera slowly turns her head to look back down the corridor; the light flickers",
                           "scene_1.mp4", 5, look="2d"))
