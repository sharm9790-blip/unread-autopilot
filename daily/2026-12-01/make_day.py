import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM
import langs as L

day = Day(__file__)
SR = lambda p, e: series("Last Awake", p, 2, e)

day.ep("toy-phone", "second-person",
   "[whispering] My daughter's toy phone rang at 2 AM. [quietly] She answered: \"Mama says don't tuck me in.\" "
   "I'm Mama. I was standing beside her. [long pause] The toy whispered in my voice: \"Don't look at her.\" "
   "My daughter smiled. \"Mama's behind you.\" [whispering] Subscribe... before the toy phone rings.",
   [clip(),
    clip("answered-0.2", file="clip2.mp4"), clip("standing-0.2", file="clip3.mp4"),
    clip("whispered-0.2", file="clip4.mp4"), clip("smiled-0.2", file="clip5.mp4"),
    clip("behind-0.3", file="clip6.mp4"),
    title3("subscribe-0.5", "THE CALLER", "WAS ME.", "WHO'S BEHIND?", "Would you turn around?", ("subscribe", 0.4))],
   [("sting", "my", 0), ("buzz", "rang", 0), ("sting", "whispered", 0), ("sting", "behind", 0)],
   ["rang"], ["whispered", "behind"],
   {"scene": 0, "lines": ["HER TOY PHONE", "RANG AT 2 AM"], "sub": "the voice was mine"},
   "My Daughter's Toy Phone Rang. The Caller Was Me.",
   "My daughter's toy phone rang at 2 AM. She answered: Mama says don't tuck me in. I'm Mama, and I was standing beside her.",
   "Turn around, or run?",
   clips=[{"ai": "A pink plastic toy phone lit up glowing on a dark child's bedroom floor, a small bed behind it, night light", "key": True, "motion": "the toy phone shakes slightly and its light pulses", "move": "dolly-in", "fallback": "toy phone dark"},
          {"ai": "Riya sitting up in bed holding the toy phone to her ear, her mother Mama standing at the foot of the bed in shadow, from behind", "motion": "Riya presses the toy phone to her ear and nods slowly", "move": "pan-left", "fallback": "child bed night"},
          {"ai": "Mama in the dark bedroom doorway in a green saree, hand over her mouth, from behind, cold teal light", "motion": "Mama slowly lifts her hand to her mouth", "move": "rise", "fallback": "woman doorway dark"},
          {"ai": "Close view of the glowing toy phone in Riya's small hands, a tiny reflection of a woman in it", "motion": "the toy phone light flickers on and off", "move": "dolly-out", "fallback": "dark phone glow"},
          {"ai": "Riya smiling in bed looking past her mother toward the dark corner, small face lit by the phone glow", "motion": "Riya's smile widens and her eyes move past the camera", "move": "orbit", "fallback": "child smiling dark"},
          {"ai": "A second tall Mama in a green saree standing right behind the first Mama in the dark bedroom, face hidden in shadow, head tilted", "key": True, "motion": "the second figure slowly tilts her head over the first Mama's shoulder", "move": "fall", "fallback": "dark figure bedroom"}],
   look="2d", characters="Riya: girl, 6, two short braids, yellow nightdress. Mama: Indian woman, 34, long black braid, green cotton saree, face always in shadow.",
   share="the friend whose kid talks to a toy phone",
   langs=L.build(0))

day.ep("awake-p1", "series",
   "[whispering] Never be the last one awake at Dadi's house. [quietly] Six of us fell asleep at once. "
   "I counted seven breaths. [long pause] The seventh was behind my ear. "
   "Dadi, asleep, whispered: \"Don't turn around. It hasn't picked.\" "
   "[whispering] Part two is on my channel. Subscribe... before you're the last one awake.",
   [clip(grade={"dim": 0.9, "tint": COOL}),
    clip("counted-0.2", file="clip2.mp4"),
    clip("seventh-0.2", file="clip3.mp4"),
    title3("part-0.1", "PART 2", "ON THE", "CHANNEL.", "Last Awake continues", ("channel", 0.3))],
   [("sting", "never", 0), ("heartbeat", "counted", 0), ("sting", "seventh", 0), ("sting", "picked", 0)],
   ["seventh"], ["seventh", "picked"],
   {"scene": 0, "lines": ["NEVER BE LAST", "ONE AWAKE"], "sub": "I counted seven breaths"},
   "Last Awake · Pt 1: Everyone Slept at Once. I Counted Seven Breaths.",
   "Six of us fell asleep at once at Dadi's house. I counted seven breaths. The seventh was right behind my ear.",
   "Would you turn around?",
   clips=["family sleeping floor night",
          {"ai": "Six people asleep in a row on mattresses on the floor of a dark village house, one pair of eyes open in the dark corner, teal moonlight", "move": "dolly-in", "fallback": "sleeping room dark"},
          {"ai": "A young woman lying awake on a floor mattress, wide-eyed, a pale shape just visible behind her head in the dark", "motion": "the pale shape behind her slowly leans closer", "fallback": "dark bedroom shadow"}],
   series=SR(1, "Everyone Slept at Once. I Counted Seven Breaths"), share="the friend who stays awake at family sleepovers",
   langs=L.build(1))

day.ep("awake-p2", "series",
   "[whispering] Never breathe in the dark at Dadi's house. [quietly] I held my breath. Beside me, my brother sat up smiling. "
   "Then my cousins. Then Mom. [long pause] None of them were breathing. "
   "Dadi whispered: \"Good girl. Now it's lonely.\" "
   "[whispering] Subscribe... and never be the last one awake.",
   [clip(grade={"dim": 0.8, "desat": 0.3, "tint": COOL}),
    clip("brother-0.2", file="clip2.mp4"),
    clip("none-0.2", file="clip3.mp4"),
    title3("lonely-0.3", "NONE OF", "THEM WERE", "BREATHING.", "Part 1 is on the channel", ("subscribe", 0.4))],
   [("sting", "never", 0), ("heartbeat", "brother", 0), ("sting", "none", 0), ("sting", "lonely", 0)],
   ["held"], ["none", "lonely"],
   {"scene": 0, "lines": ["DON'T BREATHE", "IN THE DARK"], "sub": "they all sat up smiling"},
   "Last Awake · Pt 2: My Family Sat Up Smiling. None Were Breathing.",
   "I held my breath at Dadi's house. My brother, my cousins and Mom sat up smiling. None of them were breathing.",
   "Would you hold your breath?",
   clips=["dark room family night",
          {"ai": "A row of people sitting up in the dark on floor mattresses, all smiling, faces in shadow, facing one girl who lies still, teal light", "move": "dolly-in", "fallback": "people sitting dark room"},
          {"ai": "An old Indian grandmother in a white saree sitting in the dark beside a floor mattress, head turned toward camera, face half in shadow", "motion": "the grandmother slowly turns her head toward the camera", "fallback": "old woman dark room"}],
   series=SR(2, "My Family Sat Up Smiling. None Were Breathing"), share="the friend who holds their breath when scared",
   langs=L.build(2))

day.save()
