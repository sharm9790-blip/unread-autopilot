"""One-off: generate candidate cast sheets for the recurring characters (FLUX.2, 2D storybook style).
Usage: python3 pipeline/make_cast.py  -> cast_1.jpg ... cast_3.jpg"""
import falgen

CAST = ("Character reference sheet on a plain dark-teal background, three characters standing side by side, full body, "
        "facing the viewer, even soft light, nothing else in the picture. "
        "LEFT: Meera, an Indian woman, 32, slim, warm brown skin, long thick black hair in a single side braid, small red "
        "bindi, kind tired eyes, wearing a light-blue nurse's tunic and trousers with a grey cardigan, a thin gold chain, "
        "a lanyard ID card. MIDDLE: Pihu, her daughter, 6, round face, short black bob haircut with a fringe, big curious "
        "eyes, yellow cotton nightdress with small white stars, holding a worn pink rabbit toy. RIGHT: Kaali, a sleek black "
        "cat with bright amber eyes and a thin red collar with a tiny brass bell, sitting upright.")
for i, seed in enumerate((11, 22, 33), 1):
    print(i, falgen.image(CAST + " Seed variation " + str(seed), f"cast_{i}.jpg", w=1920, h=1088, look="2d"))
