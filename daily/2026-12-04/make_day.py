import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM
import langs as L

day = Day(__file__)
SR = lambda p, e: series("Wall Knocks", p, 2, e)

day.ep("window-wave", "second-person",
   "[whispering] My daughter waved at me from the window. [quietly] She was buckled in the car beside me. "
   "We looked up together. The window waved again, slower. [long pause] My daughter whispered: \"Papa, don't wave back. "
   "She counts the ones who do.\" [whispering] Subscribe... before you wave at the window.",
   [clip(),
    clip("buckled-0.2", file="clip2.mp4"), clip("looked-0.2", file="clip3.mp4"),
    clip("again-0.1", file="clip4.mp4"), clip("dont-0.2", file="clip5.mp4"),
    clip("counts-0.3", file="clip6.mp4"),
    title3("subscribe-0.5", "SHE COUNTS", "THE ONES", "WHO WAVE.", "Would you wave back?", ("subscribe", 0.4))],
   [("sting", "my", 0), ("heartbeat", "buckled", 0), ("sting", "waved#2", 0), ("sting", "counts", 0)],
   ["slower"], ["waved#2", "counts"],
   {"scene": 0, "lines": ["SHE WAVED", "FROM THE WINDOW"], "sub": "she was in the car with me"},
   "My Daughter Waved From Our Window. She Was in the Car.",
   "My daughter waved from the window, but she was buckled in beside me. Then the window waved again.",
   "Wave back or drive?",
   clips=[{"ai": "A small girl's silhouette waving from a lit upstairs window of a dark house at night, seen from a parked car, rain on the glass", "key": True, "motion": "the small figure in the window slowly raises its hand and waves", "move": "dolly-in", "fallback": "house window night"},
          {"ai": "Riya buckled in the back seat of a car at night, looking up at the house, street light on her face from the side", "motion": "Riya slowly turns her head toward the window", "move": "pan-left", "fallback": "child car night"},
          {"ai": "Papa in the driver seat of a parked car looking up through the windshield at a dark house, face in shadow, from behind", "motion": "Papa leans forward over the steering wheel", "move": "rise", "fallback": "man car night"},
          {"ai": "The lit upstairs window of the house with a thin pale hand pressed on the glass, curtain moving", "motion": "the pale hand slowly slides across the glass", "move": "dolly-out", "fallback": "window curtain dark"},
          {"ai": "Riya whispering to Papa in the dark car, her small hand raised in a stop gesture, back partly to camera", "motion": "Riya lifts her small hand toward Papa to stop him", "move": "orbit", "fallback": "child whispering dark"},
          {"ai": "The house window now with many small hands waving behind the glass, a tall thin silhouette in the middle, teal glow", "key": True, "motion": "all the pale hands wave slowly together", "move": "fall", "fallback": "dark window figures"}],
   look="2d", characters="Riya: girl, 7, two short braids, yellow nightdress. Papa: Indian man, 36, short black hair, grey t-shirt, face in shadow.",
   share="the friend who drives with their kid at night",
   langs=L.build(0))

day.ep("wall-p1", "series",
   "[whispering] Dadi's rule: never answer when the wall knocks. [quietly] Tonight it knocked three times, from inside my son's room. "
   "My son knocked back. [long pause] The wall answered in his voice: \"Papa, let me out.\" My son was in my arms. "
   "[whispering] Part two is on my channel. Subscribe... before the wall knocks.",
   [clip(grade={"dim": 0.9, "tint": COOL}),
    clip("knocked-0.2", file="clip2.mp4"),
    card("answered-0.2", "!", "The Wall · Knock", ["Papa, let me out.", "(in your son's voice)"]),
    clip("arms-0.2", file="clip3.mp4"),
    title3("part-0.1", "PART 2", "ON THE", "CHANNEL.", "Wall Knocks continues", ("channel", 0.3))],
   [("sting", "dadis", 0), ("heartbeat", "knocked", 0), ("buzz", "answered", 0), ("sting", "arms", 0)],
   ["knocked"], ["answered", "arms"],
   {"scene": 0, "lines": ["DON'T ANSWER", "THE WALL"], "sub": "it knocks in your son's voice"},
   "Wall Knocks · Pt 1: Dadi Said Never Answer the Wall",
   "Dadi said never answer when the wall knocks. Tonight it knocked in my son's voice, while he was in my arms.",
   "Would you knock back?",
   clips=["dark wall bedroom",
          {"ai": "A child's bedroom wall in the dark with a faint hand-shaped bulge pushing out from inside the plaster, teal night light", "move": "dolly-in", "fallback": "wall plaster dark"},
          {"ai": "A father holding his small son in a dark hallway, both facing a bare wall, seen from behind, pale light", "motion": "the father slowly tightens his arms around the boy", "fallback": "father child dark"}],
   series=SR(1, "Dadi Said Never Answer the Wall"), share="the friend whose kid talks to the walls",
   langs=L.build(1))

day.ep("wall-p2", "series",
   "[whispering] Never knock back at a wall. [quietly] I broke the plaster open. Inside lay a small bed, still warm. "
   "[long pause] My son smiled: \"That's my bed, Papa. You carried the wrong one.\" He knocked on my chest. Three times. Softly. "
   "[whispering] Subscribe... and never answer when the wall knocks.",
   [clip(grade={"dim": 0.8, "desat": 0.3, "tint": COOL}),
    clip("inside-0.2", file="clip2.mp4"),
    clip("smiled-0.2", file="clip3.mp4"),
    title3("three-0.1", "HE KNOCKED", "FROM INSIDE", "MY CHEST.", "Part 1 is on the channel", ("subscribe", 0.4))],
   [("sting", "never", 0), ("heartbeat", "inside", 0), ("sting", "wrong", 0), ("sting", "three", 0)],
   ["plaster"], ["wrong", "three"],
   {"scene": 0, "lines": ["NEVER KNOCK", "BACK"], "sub": "the wall was only the door"},
   "Wall Knocks · Pt 2: My Son Knocked on My Chest. Three Times.",
   "I broke the wall open and found a small warm bed. My son said I carried the wrong one. Then he knocked on my chest.",
   "Would you put him down?",
   clips=["wall crack dark",
          {"ai": "A broken plaster wall in a dark room with a small child's bed inside the hollow, blanket rumpled and faintly glowing, teal light", "move": "dolly-in", "fallback": "old bed dark room"},
          {"ai": "A small boy smiling in his father's arms in a dark room, his small hand raised to knock on the father's chest, face half in shadow", "motion": "the boy's small hand slowly knocks on the chest", "fallback": "child smiling dark"}],
   series=SR(2, "My Son Knocked on My Chest. Three Times"), share="the friend who carries their kid to bed",
   langs=L.build(2))

day.save()
