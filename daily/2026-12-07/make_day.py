import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM
import langs as L

day = Day(__file__)
SR = lambda p, e: series("Class Photo", p, 2, e)

day.ep("wife-text", "text-story",
   "[whispering] My wife texted: Lock the door. I'm outside. [quietly] She was upstairs, asleep. I could hear her snoring. "
   "I locked it. A key turned anyway. [long pause] A voice said, \"Honey, open up.\" Upstairs, the snoring stopped. "
   "[whispering] Subscribe... and always lock the door.",
   [clip(),
    clip("upstairs-0.2", file="clip2.mp4"), clip("key-0.2", file="clip3.mp4"),
    clip("honey-0.2", file="clip4.mp4"), clip("snoring-0.3", file="clip5.mp4"),
    title3("subscribe-0.5", "WHO WAS", "AT THE", "DOOR?", "Would you open it?", ("subscribe", 0.4))],
   [("sting", "my", 0), ("heartbeat", "upstairs", 0), ("knock", "key", 0), ("sting", "stopped", 0)],
   ["key"], ["honey", "stopped"],
   {"scene": 0, "lines": ["WIFE TEXTED:", "LOCK THE DOOR"], "sub": "she was asleep upstairs"},
   "My Wife Texted: Lock the Door. She Was Asleep Upstairs.",
   "My wife texted: lock the door, I'm outside. She was upstairs asleep. Then a key turned.",
   "Open the door or not?",
   clips=[{"ai": "Raj on a sofa in a dark living room staring at his glowing phone, the front door in the background, a staircase leading up", "key": True, "motion": "the phone screen glows brighter as Raj slowly looks toward the front door", "move": "dolly-in", "fallback": "phone screen dark room"},
          {"ai": "Meera asleep in a bed upstairs seen from the dark bedroom doorway, her back to the camera, moonlight on the blanket", "motion": "the blanket rises and falls with slow breathing", "move": "pan-left", "fallback": "dark bedroom sleeping"},
          {"ai": "A brass front door lock close-up, a key slowly turning from the outside, hallway lit amber from behind", "motion": "the lock handle turns slowly by itself", "move": "dolly-in", "fallback": "door lock dark"},
          {"ai": "Raj standing frozen at the closed front door in a dark hallway, a woman's silhouette visible behind the frosted glass, amber porch light", "motion": "the silhouette behind the glass slowly leans closer to the door", "move": "dolly-out", "fallback": "dark door silhouette"},
          {"ai": "Meera sitting bolt upright in bed upstairs, eyes open, facing the doorway, her face in shadow, teal moonlight", "key": True, "motion": "Meera's head slowly turns toward the stairs", "move": "rise", "fallback": "dark figure bedroom"}],
   look="2d", characters="Raj: Indian man, 32, short black hair, blue shirt. Meera: Indian woman, 30, long black hair, white nightdress.",
   share="the friend who always forgets to lock the door",
   langs=L.build(0))

day.ep("photo-p1", "series",
   "[whispering] Check your child's old class photos. [quietly] Behind my daughter stands a woman in green. Grade one. "
   "Grade two. Every year, closer. This year, her hand rests on my daughter's shoulder. [long pause] My daughter says: "
   "\"Aunty walks me home.\" [whispering] Part two is on my channel. Subscribe... before you check.",
   [clip(grade={"dim": 0.9, "tint": COOL}),
    clip("behind-0.2", file="clip2.mp4"),
    card("grade-0.2", "!", "Class photo · Grade 4", ["Same woman.", "Closer."]),
    clip("walks-0.2", file="clip3.mp4"),
    title3("part-0.1", "PART 2", "ON THE", "CHANNEL.", "Class Photo continues", ("channel", 0.3))],
   [("sting", "check", 0), ("heartbeat", "behind", 0), ("buzz", "grade", 0), ("sting", "walks", 0)],
   ["walks"], ["hand", "walks"],
   {"scene": 0, "lines": ["CHECK YOUR KID'S", "CLASS PHOTOS"], "sub": "a woman in green, every year"},
   "Class Photo · Pt 1: A Woman Stands Behind My Daughter. Every Year.",
   "Check your child's old class photos. A woman in green stands behind my daughter. Every year, closer.",
   "Would you check your photos?",
   clips=["old photo album pages",
          {"ai": "An old school class photo of children in rows, a tall woman in a green saree standing behind one small girl, slightly blurred, aged paper", "move": "dolly-in", "fallback": "old school photograph"},
          {"ai": "A small girl in school uniform walking home along a dusty lane at dusk with a tall woman in a green saree walking silently a step behind her, seen from afar", "motion": "the woman in green slowly places her hand on the girl's shoulder", "fallback": "child walking lane dusk"}],
   series=SR(1, "A Woman Stands Behind My Daughter. Every Year."), share="the friend whose kid has a school photo on the fridge",
   langs=L.build(1))

day.ep("photo-p2", "series",
   "[whispering] Never wave back at the aunty in your child's photo. [quietly] School said no such woman exists. "
   "At pickup, my daughter ran past me, into green saree arms. [long pause] The woman smiled over her shoulder: "
   "\"Thank you for keeping her warm.\" [whispering] Subscribe... and never wave back.",
   [clip(grade={"dim": 0.8, "desat": 0.3, "tint": COOL}),
    clip("pickup-0.2", file="clip2.mp4"),
    clip("smiled-0.2", file="clip3.mp4"),
    title3("warm-0.1", "I KEPT HER", "WARM FOR", "SOMEONE ELSE.", "Part 1 is on the channel", ("subscribe", 0.4))],
   [("sting", "never", 0), ("heartbeat", "pickup", 0), ("sting", "smiled", 0), ("sting", "warm", 0)],
   ["ran"], ["smiled", "warm"],
   {"scene": 0, "lines": ["NEVER WAVE BACK", "AT THE AUNTY"], "sub": "thank you for keeping her warm"},
   "Class Photo · Pt 2: She Said: Thank You for Keeping Her Warm",
   "At school pickup my daughter ran past me into the arms of the woman in green. She thanked me.",
   "Whose child is she?",
   clips=["school gate afternoon",
          {"ai": "Outside a school gate at pickup time, a small girl in uniform running with open arms toward a tall woman in a green saree, a mother standing frozen behind in the foreground", "move": "dolly-in", "fallback": "school gate children"},
          {"ai": "A tall woman in a green saree holding a small girl, looking back over her shoulder toward the camera, face half in shadow, dusk light", "motion": "the woman slowly turns her head and her smile widens", "fallback": "dark figure dusk"}],
   series=SR(2, "She Said: Thank You for Keeping Her Warm"), share="the friend who picks their kids up from school",
   langs=L.build(2))

day.save()
