import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM
import langs as L

day = Day(__file__)
SR = lambda p, e: series("Bedtime Story", p, 2, e)

day.ep("cat-block", "second-person",
   "[whispering] My cat blocked our bedroom door tonight. [quietly] She hissed at the hallway. My husband was asleep beside me. "
   "[long pause] Then, from the hallway, his voice whispered: \"Let me in, I'm cold.\" My cat looked at me... and stepped aside. "
   "[whispering] Subscribe... before your cat blocks the door.",
   [clip(),
    clip("hissed-0.2", file="clip2.mp4"), clip("asleep-0.2", file="clip3.mp4"),
    clip("whispered-0.2", file="clip4.mp4"), clip("cold-0.2", file="clip5.mp4"),
    clip("looked-0.2", file="clip6.mp4"),
    title3("subscribe-0.5", "HE WAS", "BESIDE ME.", "WHO WAS OUTSIDE?", "Would you let it in?", ("subscribe", 0.4))],
   [("sting", "my", 0), ("heartbeat", "hissed", 0), ("sting", "whispered", 0), ("sting", "aside", 0)],
   ["whispered"], ["cold", "aside"],
   {"scene": 0, "lines": ["MY CAT BLOCKED", "THE DOOR"], "sub": "my husband was asleep beside me"},
   "My Cat Blocked the Bedroom Door. My Husband Was Already Inside.",
   "My cat hissed at the hallway. My husband was asleep beside me. Then his voice asked to be let in.",
   "Let it in, or not?",
   clips=[{"ai": "A black cat crouched in front of a closed bedroom door, back arched, fur on end, hissing at the dark gap under the door, cold teal light", "key": True, "motion": "the cat's fur rises and it slowly backs against the door", "move": "dolly-in", "fallback": "black cat dark"},
          {"ai": "Dark hallway seen from the bedroom doorway, a faint warm light at the far end, the cat's silhouette in the foreground", "motion": "the cat's tail puffs up and its head lowers toward the hallway", "move": "pan-left", "fallback": "dark hallway"},
          {"ai": "Priya's husband Arun asleep on his side in bed under a blanket, calm face half in shadow, night light", "motion": "his chest slowly rises and falls under the blanket", "move": "rise", "fallback": "man sleeping dark"},
          {"ai": "The bedroom door closed, a thin strip of hallway light under it, the shadow of two feet standing there", "motion": "the shadow of the feet shifts slowly from side to side", "move": "dolly-out", "fallback": "door shadow dark"},
          {"ai": "Priya sitting up in bed gripping the blanket, frightened, looking at the door, the sleeping husband beside her", "motion": "Priya slowly pulls the blanket up to her chin", "move": "orbit", "fallback": "woman bed night"},
          {"ai": "The black cat sitting beside the now slightly open bedroom door, looking back at the camera, a tall dark shape in the dark gap behind it", "key": True, "motion": "the cat slowly steps aside as the door opens a little wider", "move": "fall", "fallback": "dark doorway cat"}],
   look="2d", characters="Priya: Indian woman, 32, shoulder-length black hair, grey nightshirt. Arun: Indian man, 35, short hair, white t-shirt, face in shadow. Cat: black cat with green eyes.",
   share="the friend whose cat stares at the door at night",
   langs=L.build(0))

day.ep("story-p1", "series",
   "[whispering] My daughter's bedtime story came true tonight. [quietly] She said: \"A mother hears a knock.\" Someone knocked. "
   "\"She doesn't open.\" I didn't. [long pause] \"But the father does.\" Downstairs, the lock turned. My husband was in the shower. "
   "[whispering] Part two is on my channel. Subscribe... before the story ends.",
   [clip(grade={"dim": 0.9, "tint": COOL}),
    clip("knocked-0.2", file="clip2.mp4"),
    clip("lock-0.2", file="clip3.mp4"),
    title3("part-0.1", "PART 2", "ON THE", "CHANNEL.", "Bedtime Story continues", ("channel", 0.3))],
   [("sting", "my", 0), ("heartbeat", "knocked", 0), ("sting", "father", 0), ("sting", "lock", 0)],
   ["lock"], ["father", "shower"],
   {"scene": 0, "lines": ["HER STORY", "CAME TRUE"], "sub": "then someone knocked"},
   "Bedtime Story · Pt 1: She Said: The Father Opens the Door",
   "My daughter told me a bedtime story. Then someone knocked, just like in the story. Downstairs, the lock turned.",
   "Would you open the door?",
   clips=["child bedroom night",
          {"ai": "A closed wooden front door in a dark hallway at night, a faint shadow under it, teal light, seen from the stairs", "move": "dolly-in", "fallback": "front door night"},
          {"ai": "A door lock turning by itself on a dark front door, the brass latch lit by a thin hallway light", "motion": "the latch slowly turns and the door opens a crack", "fallback": "door lock dark"}],
   series=SR(1, "She Said: The Father Opens the Door"), share="the friend whose kid tells scary bedtime stories",
   langs=L.build(1))

day.ep("story-p2", "series",
   "[whispering] Never let a child finish the story. [quietly] I ran down. The door stood open. My husband, dripping, whispered: "
   "\"Who opened it?\" [long pause] Upstairs, my daughter said softly: \"The mother says yes.\" Then, from the doorway, my own voice said: \"Yes.\" "
   "[whispering] Subscribe... and never finish the story.",
   [clip(grade={"dim": 0.8, "desat": 0.3, "tint": COOL}),
    clip("dripping-0.2", file="clip2.mp4"),
    clip("doorway-0.2", file="clip3.mp4"),
    title3("yes-0.4", "MY VOICE", "SAID YES.", "I NEVER DID.", "Part 1 is on the channel", ("subscribe", 0.4))],
   [("sting", "never", 0), ("heartbeat", "dripping", 0), ("sting", "mother", 0), ("sting", "doorway", 0)],
   ["open"], ["mother", "doorway"],
   {"scene": 0, "lines": ["NEVER LET HER", "FINISH IT"], "sub": "the mother says yes"},
   "Bedtime Story · Pt 2: My Own Voice Said Yes From the Doorway",
   "I ran downstairs. The door stood open. My daughter said: the mother says yes. Then my own voice answered from the doorway.",
   "Would you say yes?",
   clips=["dark house door open",
          {"ai": "A wet man in a towel at the bottom of a dark staircase looking at an open front door, seen from above, cold teal light", "move": "dolly-in", "fallback": "open door night"},
          {"ai": "An open front door at night with a dark silhouette of a woman standing in the doorway, face in shadow, fog outside", "motion": "the silhouette slowly tilts its head toward camera", "fallback": "dark figure doorway"}],
   series=SR(2, "My Own Voice Said Yes From the Doorway"), share="the friend who never opens the door at night",
   langs=L.build(2))

day.save()
