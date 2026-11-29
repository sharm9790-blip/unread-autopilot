"""One-off: animate the same picture with several fal video models, side by side (~$0.75 total).
Usage: python3 pipeline/model_compare.py <image_url>   -> cmp_<name>.mp4 files
"""
import sys
import threading
import time
import falgen

IMG = sys.argv[1]
MOTION = ("The woman slowly turns her head toward the half-open door; the door creaks open a few centimetres "
          "into darkness; the lamp light flickers once.")
STYLE = (" Keep the exact 2D hand-painted illustration style, colours and character of the first frame; "
         "animate it like a dark storybook animation. The camera moves slowly. Dark, quiet horror mood.")
MODELS = {
    "1_hailuo02fast_512p": ("fal-ai/minimax/hailuo-02-fast/image-to-video",
                            {"duration": "6", "prompt_optimizer": False}, 0.102),
    "2_seedance_profast_720p": ("fal-ai/bytedance/seedance/v1/pro/fast/image-to-video",
                                {"duration": "6", "resolution": "720p", "aspect_ratio": "9:16"}, 0.13),
    "3_hailuo23fast_768p": ("fal-ai/minimax/hailuo-2.3-fast/standard/image-to-video",
                            {"duration": "6", "prompt_optimizer": False}, 0.19),
    "4_kling25turbo_std": ("fal-ai/kling-video/v2.5-turbo/standard/image-to-video",
                           {"duration": "5"}, 0.21),
}


def go(name, model, extra, usd):
    t = time.time()
    try:
        r = falgen._run(model, {"prompt": MOTION + STYLE, "image_url": IMG, **extra})
        falgen._download(r["video"]["url"], f"cmp_{name}.mp4")
        print(f"OK   {name}  ~${usd}  {time.time() - t:.0f}s", flush=True)
    except Exception as e:  # noqa: BLE001
        print(f"FAIL {name}: {str(e)[:300]}", flush=True)


th = [threading.Thread(target=go, args=(n, *v)) for n, v in MODELS.items()]
[x.start() for x in th]
[x.join() for x in th]
