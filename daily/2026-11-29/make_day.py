import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM
import langs as L

day = Day(__file__)
SR = lambda p, e: series("Parrot Warning", p, 2, e)

day.ep("husband-train", "text-story",
   "[whispering] My husband's train hasn't arrived. [quietly] Yet our son giggles: \"Papa, do the blanket again!\" "
   "I froze at his door. [long pause] My phone buzzed: \"Stuck at the station, go to sleep.\" "
   "Inside, a deep voice whispered: \"Shh. Mummy is listening.\" [whispering] Subscribe... before your husband's train arrives.",
   [clip(),
    clip("giggles-0.2", file="clip2.mp4"), clip("froze-0.2", file="clip3.mp4"),
    clip("buzzed-0.2", file="clip4.mp4"), clip("inside-0.2", file="clip5.mp4"),
    clip("listening-0.3", file="clip6.mp4"),
    title3("listening-0.1", "THE VOICE", "KNEW SHE", "WAS THERE.", "Would you open the door?", ("subscribe", 0.4))],
   [("sting", "my", 0), ("heartbeat", "giggles", 0), ("sting", "buzzed", 0), ("sting", "shh", 0)],
   ["inside"], ["buzzed", "listening"],
   {"scene": 0, "lines": ["HIS TRAIN", "ISN'T HERE"], "sub": "but someone is tucking in our son"},
   "My Husband's Train Hasn't Arrived. He's Tucking in Our Son.",
   "My husband's train hasn't arrived, but someone is tucking in our son. Then a deep voice whispered: Mummy is listening.",
   "Would you open the door?",
   clips=[{"ai": "A dark railway platform at night, an empty bench and a lit train timetable board, a phone glowing on the bench", "key": True, "move": "dolly-in", "fallback": "empty railway platform night"},
          {"ai": "A small boy under a blanket in a dim bedroom, laughing, a tall shadow of a hand tucking the blanket on the wall", "move": "pan-left", "fallback": "child bedroom night"},
          {"ai": "Mum standing frozen at a half-open bedroom door in a dark hallway, back to camera, night lamp glow", "move": "rise", "fallback": "dark hallway door"},
          {"ai": "A phone screen glowing in a dark hand, a message bubble visible but unreadable, hallway behind", "move": "dolly-out", "fallback": "phone dark screen"},
          {"ai": "A doorway to a child's bedroom seen through a small gap, a tall dark figure bent over the bed, blue night light", "move": "orbit", "fallback": "dark figure bedroom"},
          {"ai": "A tall man silhouette standing at the foot of a child's bed with his head turned toward the doorway, face in shadow, smile faintly visible", "key": True, "move": "fall", "fallback": "dark figure doorway"}],
   look="2d", characters="Mum: Indian woman, 33, long black braid, green cotton saree, face in shadow. Son: boy, 5, short hair, blue pyjamas. Papa: tall Indian man, black coat, face in shadow.",
   share="the friend whose husband travels for work",
   langs=L.build(0))

day.ep("parrot-p1", "series",
   "[whispering] Our parrot screams \"Not Mama!\" at my wife. [quietly] Tonight it screamed it as she walked in, smiling. "
   "Then my phone buzzed: \"Stuck at the clinic. Don't let her near the baby.\" [long pause] She's already humming beside the cradle. "
   "[whispering] Part two is on my channel. Subscribe... before your parrot screams.",
   [clip(grade={"dim": 0.9, "tint": COOL}),
    clip("walked-0.2", file="clip2.mp4"),
    card("clinic-0.3", "!", "Message · Wife", ["Stuck at the clinic.", "Don't let her near the baby."]),
    clip("humming-0.2", file="clip3.mp4"),
    title3("part-0.1", "PART 2", "ON THE", "CHANNEL.", "Parrot Warning continues", ("channel", 0.3))],
   [("sting", "our", 0), ("heartbeat", "walked", 0), ("buzz", "buzzed", 0), ("sting", "humming", 0)],
   ["humming"], ["clinic", "humming"],
   {"scene": 0, "lines": ["PARROT SCREAMS", "NOT MAMA"], "sub": "at my wife. every night"},
   "Parrot Warning · Pt 1: Our Parrot Screams 'Not Mama' at My Wife",
   "Our parrot screams Not Mama at my wife. Tonight my real wife texted me from the clinic. The one in our house was humming by the cradle.",
   "Would you grab the baby?",
   clips=["parrot cage night",
          {"ai": "A green parrot in a cage in a dark living room, feathers puffed, beak open mid-scream, a woman's silhouette in the doorway behind", "move": "dolly-in", "fallback": "green parrot cage"},
          {"ai": "A cradle in a dim bedroom with a woman silhouette leaning over it, her face hidden, a small lamp glow", "motion": "the woman slowly turns her head toward camera", "fallback": "baby cradle dark room"}],
   series=SR(1, "Our Parrot Screams 'Not Mama' at My Wife"), share="the friend who keeps a pet bird",
   langs=L.build(1))

day.ep("parrot-p2", "series",
   "[whispering] Never open the door when the parrot goes quiet. [quietly] My real wife rang the bell. "
   "The parrot cooed: \"Mama, Mama.\" [long pause] Behind me, the humming stopped. The thing by the cradle whispered: "
   "\"Finally. Now she's here too.\" [whispering] Subscribe... and never trust a quiet parrot.",
   [clip(grade={"dim": 0.8, "desat": 0.3, "tint": COOL}),
    clip("rang-0.2", file="clip2.mp4"),
    clip("whispered-0.2", file="clip3.mp4"),
    title3("here-0.1", "SHE WANTED", "BOTH OF", "THEM HOME.", "Part 1 is on the channel", ("subscribe", 0.4))],
   [("sting", "never", 0), ("heartbeat", "rang", 0), ("sting", "humming", 0), ("sting", "finally", 0)],
   ["rang"], ["whispered", "finally"],
   {"scene": 0, "lines": ["THE PARROT", "WENT QUIET"], "sub": "then the bell rang"},
   "Parrot Warning · Pt 2: The Parrot Went Quiet. My Wife Rang the Bell",
   "The parrot went quiet when my real wife rang the bell. Behind me, the thing by the cradle whispered: now she's here too.",
   "Would you open the door?",
   clips=["front door night",
          {"ai": "A front door with a doorbell glowing at night, a woman's shadow under the door, a green parrot cage in the foreground silent and still", "move": "dolly-in", "fallback": "photo: front door night"},
          {"ai": "A dark bedroom with a cradle and a pale woman figure beside it smiling directly at the camera, lamp light flickering", "motion": "the figure slowly smiles wider and tilts her head", "fallback": "dark figure bedroom"}],
   series=SR(2, "The Parrot Went Quiet. My Wife Rang the Bell"), share="the friend who is home alone with a baby",
   langs=L.build(1 + 1))

day.save()
