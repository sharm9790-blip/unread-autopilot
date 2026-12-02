import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM
import langs as L

day = Day(__file__)
SR = lambda p, e: series("School Bag", p, 2, e)

day.ep("dad-carry", "second-person",
   "[whispering] Dad carried me to bed at midnight. [quietly] Dad hasn't walked in three years. "
   "I felt his arms. I smelled his shirt. He tucked me in and whispered: \"Don't open your eyes.\" "
   "[long pause] Then Dad shouted from downstairs: \"Beta, who is holding you?\" "
   "[whispering] Subscribe... before Dad carried you to bed at midnight.",
   [clip(),
    clip("arms-0.2", file="clip2.mp4"), clip("tucked-0.2", file="clip3.mp4"),
    clip("dont-0.2", file="clip4.mp4"), clip("downstairs-0.2", file="clip5.mp4"),
    clip("holding-0.4", file="clip6.mp4"),
    title3("subscribe-0.5", "DAD WAS", "DOWNSTAIRS.", "WHO CARRIED ME?", "Would you open your eyes?", ("subscribe", 0.4))],
   [("sting", "dad", 0), ("heartbeat", "arms", 0), ("sting", "downstairs", 0), ("sting", "holding", 0)],
   ["downstairs"], ["dont", "holding"],
   {"scene": 0, "lines": ["DAD CARRIED ME", "HE CAN'T WALK"], "sub": "then Dad shouted from downstairs"},
   "Dad Carried Me to Bed at Midnight. Dad Hasn't Walked in Years.",
   "Dad carried me to bed at midnight. Dad hasn't walked in three years. Then he shouted from downstairs.",
   "Open your eyes, or not?",
   clips=[{"ai": "A man's strong dark arms carrying a small girl in a yellow nightdress up a dark staircase, seen from below, face hidden in shadow, cold teal light", "key": True, "motion": "the carrying figure slowly climbs one step upward", "move": "dolly-in", "fallback": "dark staircase night"},
          {"ai": "Close view of a man's shirt sleeve and big hand holding a small girl against his shoulder in a dark hallway", "motion": "the hand gently pats the girl's back", "move": "pan-left", "fallback": "dark hallway"},
          {"ai": "Meera lying in bed under a blanket, a tall dark shape leaning over her tucking the blanket in, bedroom night light", "motion": "the dark shape slowly tucks the blanket under her chin", "move": "rise", "fallback": "child bed dark"},
          {"ai": "Meera in bed with her eyes squeezed shut, a large shadow of a head on the wall above her", "motion": "the shadow on the wall leans slowly closer to her", "move": "dolly-out", "fallback": "shadow wall dark"},
          {"ai": "An empty wheelchair at the bottom of a dark staircase with a man sitting in it looking up, lit by a hallway lamp, seen from the top of the stairs", "motion": "the man in the wheelchair slowly looks up toward the camera", "move": "orbit", "fallback": "wheelchair dark house"},
          {"ai": "A tall figure with no face standing beside Meera's bed in the dark holding her small hand, head tilted, her eyes still shut", "key": True, "motion": "the faceless figure slowly tilts its head toward the camera", "move": "fall", "fallback": "dark figure bedroom"}],
   look="2d", characters="Meera: girl, 7, two short braids, yellow nightdress. Dad: Indian man, 40, short black hair, grey kurta, face always in shadow.",
   share="the friend whose dad still checks on them at night",
   langs=L.build(0))

day.ep("bag-p1", "series",
   "[whispering] My son's school bag grows heavier daily. [quietly] He says: \"It's my brother.\" He's an only child. "
   "[long pause] Last night the zip opened from inside. A whisper said: \"Mama, shh.\" "
   "[whispering] Part two is on my channel. Subscribe... before the school bag grows heavier.",
   [clip(grade={"dim": 0.9, "tint": COOL}),
    clip("brother-0.2", file="clip2.mp4"),
    clip("zip-0.2", file="clip3.mp4"),
    title3("part-0.1", "PART 2", "ON THE", "CHANNEL.", "School Bag continues", ("channel", 0.3))],
   [("sting", "sons", 0), ("heartbeat", "brother", 0), ("sting", "zip", 0), ("sting", "shh", 0)],
   ["zip"], ["zip", "shh"],
   {"scene": 0, "lines": ["HIS BAG GROWS", "HEAVIER DAILY"], "sub": "he says it's his brother"},
   "School Bag · Pt 1: My Son Carries His Brother. He's an Only Child.",
   "My son's school bag grows heavier every day. He says it's his brother. He's an only child. Last night the zip opened from inside.",
   "Would you open the bag?",
   clips=["boy school bag walking",
          {"ai": "A small boy dragging a heavy red school bag across a dim hallway floor, from behind, the bag slightly bulging, teal light", "move": "dolly-in", "fallback": "school bag dark"},
          {"ai": "A red school bag on a dark bedroom floor, its zip open a few centimetres, a pale small hand visible in the gap", "motion": "the zip slowly slides open another centimetre", "fallback": "bag dark room"}],
   series=SR(1, "My Son Carries His Brother. He's an Only Child"), share="the friend with a child who talks to nobody",
   langs=L.build(1))

day.ep("bag-p2", "series",
   "[whispering] Never unzip your child's bag at night. [quietly] I did. My real son slept inside, curled up small. "
   "Behind me, a whisper: \"I carry him so he can't wake.\" "
   "[long pause] My son stood smiling, his feet an inch above the floor. "
   "[whispering] Subscribe... and never unzip the bag.",
   [clip(grade={"dim": 0.8, "desat": 0.3, "tint": COOL}),
    clip("inside-0.2", file="clip2.mp4"),
    clip("stood-0.2", file="clip3.mp4"),
    title3("floor-0.4", "HE WAS", "FLOATING.", "WHO'S ASLEEP?", "Part 1 is on the channel", ("subscribe", 0.4))],
   [("sting", "never", 0), ("heartbeat", "inside", 0), ("sting", "behind", 0), ("sting", "floor", 0)],
   ["did"], ["behind", "feet"],
   {"scene": 0, "lines": ["DON'T UNZIP", "THE BAG"], "sub": "my real son was inside"},
   "School Bag · Pt 2: I Unzipped the Bag. My Real Son Was Inside.",
   "I unzipped my son's school bag at night. My real son was asleep inside. The one in the doorway was smiling.",
   "Which son would you trust?",
   clips=["dark bedroom floor night",
          {"ai": "Inside an open red school bag on a dark floor, a small sleeping boy curled up, seen from above, faint teal glow", "move": "dolly-in", "fallback": "sleeping child dark"},
          {"ai": "A small boy standing in a dark bedroom doorway smiling, his feet hovering above the floor, backlit by hallway light, face in shadow", "motion": "the boy slowly tilts his head as his smile widens", "fallback": "child doorway dark"}],
   series=SR(2, "I Unzipped the Bag. My Real Son Was Inside"), share="the friend who checks on their kids twice a night",
   langs=L.build(2))

day.save()
