import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM
import langs as L

day = Day(__file__)
SR = lambda p, e: series("Fifth Stair", p, 2, e)

day.ep("forehead-hand", "second-person",
   "[whispering] A hand rested on my forehead all night. [quietly] It stroked my hair, humming Mom's lullaby. "
   "Mom lives three hundred miles away. [long pause] My phone lit up: Mom. She whispered: \"Beta, don't open your eyes. "
   "I'm not there.\" The humming stopped. [whispering] Subscribe... before a hand rests on your forehead.",
   [clip(),
    clip("stroked-0.2", file="clip2.mp4"), clip("miles-0.2", file="clip3.mp4"),
    clip("lit-0.2", file="clip4.mp4"), clip("dont-0.2", file="clip5.mp4"),
    clip("humming-0.3", file="clip6.mp4"),
    title3("subscribe-0.5", "MOM WAS", "NEVER", "THERE.", "Would you open your eyes?", ("subscribe", 0.4))],
   [("sting", "a", 0), ("heartbeat", "stroked", 0), ("sting", "dont", 0), ("sting", "humming", 0)],
   ["whispered"], ["dont", "humming"],
   {"scene": 0, "lines": ["A HAND ON MY", "FOREHEAD"], "sub": "mom lives 300 miles away"},
   "A Hand Stroked My Hair All Night. Mom Lives 300 Miles Away.",
   "A cool hand stroked my hair all night, humming Mom's lullaby. Mom lives three hundred miles away. Then she called.",
   "Open your eyes or not?",
   clips=[{"ai": "A cool pale hand resting on the forehead of a young woman asleep in a dark bedroom, close-up, teal moonlight through curtains", "key": True, "motion": "the pale fingers slowly stroke the sleeping woman's hair", "move": "dolly-in", "fallback": "bedroom night sleeping"},
          {"ai": "Meera lying in bed with eyes squeezed shut, a dark shape of an arm reaching from the edge of the frame, warm lamp glow", "motion": "Meera's eyelids tighten as the shadow arm moves over her", "move": "pan-left", "fallback": "woman bed dark"},
          {"ai": "Meera's phone glowing on the nightstand showing an incoming call from Mom, dark room, amber light", "motion": "the phone screen flickers and brightens", "move": "rise", "fallback": "phone ringing night"},
          {"ai": "Mom's tired face on a video call screen on a phone, in a small kitchen far away, looking worried", "motion": "Mom slowly leans toward the camera and whispers", "move": "dolly-out", "fallback": "phone call dark room"},
          {"ai": "Meera lying very still, eyes shut, her shoulder shadowed by a tall dark figure bending over the bed, face hidden", "motion": "the tall figure slowly bends lower over the bed", "move": "orbit", "fallback": "dark figure bedroom"},
          {"ai": "A dark bedroom seen from the doorway, a long pale arm reaching down from the ceiling above Meera in bed, teal glow", "key": True, "motion": "the long arm slowly withdraws upward into the dark", "move": "fall", "fallback": "dark ceiling bedroom"}],
   look="2d", characters="Meera: Indian woman, 28, long black hair, grey sleep shirt. Mom: Indian woman, 55, grey-streaked bun, blue cotton saree, face tired.",
   share="the friend who lives alone far from their mom",
   langs=L.build(0))

day.ep("stair-p1", "series",
   "[whispering] Dadi's rule: never step on the fifth stair. [quietly] My wife came down smiling and stepped on it. "
   "It didn't creak. [long pause] Our son shook his head from the landing. She whispered: \"Come down. "
   "It's your turn.\" [whispering] Part two is on my channel. Subscribe... before you step on the fifth stair.",
   [clip(grade={"dim": 0.9, "tint": COOL}),
    clip("smiling-0.2", file="clip2.mp4"),
    clip("shook-0.2", file="clip3.mp4"),
    card("whispered-0.2", "!", "Wife · On the stairs", ["Come down.", "It's your turn."]),
    title3("part-0.1", "PART 2", "ON THE", "CHANNEL.", "Fifth Stair continues", ("channel", 0.3))],
   [("sting", "dadis", 0), ("heartbeat", "smiling", 0), ("buzz", "whispered", 0), ("sting", "shook", 0)],
   ["creak"], ["shook", "whispered"],
   {"scene": 0, "lines": ["NEVER STEP ON", "THE FIFTH STAIR"], "sub": "my wife just did"},
   "Fifth Stair · Pt 1: Dadi Said Skip It. My Wife Didn't.",
   "Dadi said never step on the fifth stair. Tonight my wife stepped on it, smiling, and it didn't creak.",
   "Would you go down?",
   clips=["dark staircase night",
          {"ai": "A dark wooden staircase in an old house with a woman's bare foot on the fifth step, seen from below, teal night light", "move": "dolly-in", "fallback": "staircase dark old house"},
          {"ai": "A small boy on the upstairs landing shaking his head, gripping the banister, a smiling woman in a saree standing on the stairs below, in shadow", "motion": "the boy slowly shakes his head as the woman tilts hers", "fallback": "child staircase dark"}],
   series=SR(1, "Dadi Said Skip It. My Wife Didn't."), share="the friend whose stairs creak at night",
   langs=L.build(1))

day.ep("stair-p2", "series",
   "[whispering] Never answer a smile on the stairs. [quietly] I shone a torch under the fifth stair. My real wife lay folded there, "
   "whispering sorry. [long pause] The smiling wife stood behind me: \"She stepped on it first.\" "
   "Under my foot, the fifth stair creaked. [whispering] Subscribe... and never answer a smile on the stairs.",
   [clip(grade={"dim": 0.8, "desat": 0.3, "tint": COOL}),
    clip("folded-0.2", file="clip2.mp4"),
    clip("smiling-0.2", file="clip3.mp4"),
    title3("creaked-0.1", "THE STAIR", "CREAKED", "UNDER ME.", "Part 1 is on the channel", ("subscribe", 0.4))],
   [("sting", "never", 0), ("heartbeat", "folded", 0), ("sting", "first", 0), ("sting", "creaked", 0)],
   ["torch"], ["first", "creaked"],
   {"scene": 0, "lines": ["SKIP THE", "FIFTH STAIR"], "sub": "someone is already under it"},
   "Fifth Stair · Pt 2: My Real Wife Was Under the Stair",
   "I looked under the fifth stair and found my real wife, whispering sorry. Then the smiling one spoke behind me.",
   "Would you look under it?",
   clips=["dark stairs flashlight",
          {"ai": "A hollow space under a wooden stair lit by a torch beam, a woman folded inside with wide open eyes, saree, teal shadows", "move": "dolly-in", "fallback": "under stairs dark"},
          {"ai": "A man on the staircase from behind, a smiling woman in a saree standing close behind him in the dark, her face half lit", "motion": "the smiling woman slowly leans toward the man's shoulder", "fallback": "dark figure staircase"}],
   series=SR(2, "My Real Wife Was Under the Stair"), share="the friend who never looks under the stairs",
   langs=L.build(2))

day.save()
