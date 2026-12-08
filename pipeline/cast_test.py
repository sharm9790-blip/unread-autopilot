"""One-off: 3 scenes drawn from the cast reference sheet + the first one animated with Kling (consistency check)."""
import os
import falgen
import sys
sys.path.insert(0, os.path.dirname(__file__))
from batchlib import CAST_PARTS
REF = os.path.join(os.path.dirname(__file__), "..", "state", "character", "cast_ref.jpg")
SCENES = ["Meera in her blue scrubs walking down an empty hospital corridor at 3 AM, flickering tube light, looking back over her shoulder",
          "Pihu sitting up in bed hugging her pink rabbit, staring at the half-open bedroom door, Kaali on the blanket with fur raised",
          "Meera at the front door of a small Indian flat at night, keys in hand, Kaali blocking the doorway and hissing"]
for i, sc in enumerate(SCENES, 1):
    named = [k for k in CAST_PARTS if k.lower() in sc.lower()]
    others = [k for k in CAST_PARTS if k not in named]
    pr = (f"{sc}. ONLY {' and '.join(named)} from the reference appear in this picture"
          + (f"; {', '.join(others)} must NOT appear" if others else "") + ". " + " ".join(CAST_PARTS[k] for k in named))
    im = falgen.image(pr, f"scene_{i}.jpg", look="2d", ref=REF)
    print(i, im)
    if i == 9:
        print(falgen.video(im["url"], "Meera slowly turns her head to look back down the corridor; the light flickers",
                           "scene_1.mp4", 5, look="2d"))
