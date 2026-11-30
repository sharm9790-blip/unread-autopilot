import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM
import langs as L

day = Day(__file__)
SR = lambda p, e: series("Above the Bed", p, 2, e)

day.ep("mom-hand", "second-person",
   "[whispering] My daughter held Mom's hand all day. [quietly] Mom was at work. \"Her hand was cold,\" she said. "
   "\"She hums when you're gone.\" [long pause] Then my wife called: \"Leaving the office now.\" "
   "Riya smiled at the empty doorway: \"Mom, he knows.\" [whispering] Subscribe... before you hold her hand.",
   [clip(),
    clip("cold-0.2", file="clip2.mp4"), clip("hums-0.2", file="clip3.mp4"),
    clip("then-0.1", file="clip4.mp4"), clip("riya-0.1", file="clip5.mp4"),
    clip("knows-0.3", file="clip6.mp4"),
    title3("subscribe-0.5", "SHE HELD", "HER HAND", "ALL DAY.", "Would you ask who?", ("subscribe", 0.4))],
   [("sting", "my", 0), ("heartbeat", "cold", 0), ("sting", "called", 0), ("sting", "knows", 0)],
   ["empty"], ["called", "knows"],
   {"scene": 0, "lines": ["MOM HELD HER", "HAND ALL DAY"], "sub": "mom was at work"},
   "My Daughter Held Mom's Hand All Day. Mom Was at Work.",
   "My daughter held Mom's hand all day, but Mom was at work. Then she smiled at the empty doorway.",
   "Ask who, or run?",
   clips=[{"ai": "A small girl's hand held up in a dark hallway, fingers curled around nothing, a pale cold light on her palm", "key": True, "motion": "the girl's fingers slowly close around empty air", "move": "dolly-in", "fallback": "child hand dark"},
          {"ai": "Riya sitting at a dining table swinging her legs, one hand stretched to the side as if held, warm lamp light", "motion": "Riya swings her legs and looks up at someone unseen", "move": "pan-left", "fallback": "child dining table night"},
          {"ai": "Riya whispering in her dad's ear in a dim living room, Papa listening with wide eyes, from the side", "motion": "Riya leans closer and whispers", "move": "rise", "fallback": "child whispering dark"},
          {"ai": "A phone ringing on a table showing Mom's photo, dark living room, teal glow", "motion": "the phone vibrates and lights the table", "move": "dolly-out", "fallback": "phone ringing dark"},
          {"ai": "Riya standing in the hallway facing an empty doorway, smiling, her small hand lifted, back partly to camera", "motion": "Riya tilts her head and smiles at the doorway", "move": "orbit", "fallback": "empty doorway night"},
          {"ai": "A tall pale woman shape in the dark doorway holding Riya's hand, face hidden in shadow, head slowly turned toward Papa", "key": True, "motion": "the pale figure slowly turns its head toward the camera", "move": "fall", "fallback": "dark figure doorway"}],
   look="2d", characters="Riya: girl, 7, two short braids, yellow nightdress. Papa: Indian man, 36, short black hair, grey t-shirt, face in shadow. Mom: tall pale woman in a green saree, face always hidden in shadow.",
   share="the friend whose kid talks to someone unseen",
   langs=L.build(0))

day.ep("above-p1", "series",
   "[whispering] My son says someone sleeps above his bed. [quietly] He sleeps alone. Tonight his blanket rose toward the ceiling. "
   "[long pause] He whispered: \"Papa, she's cold. Give her your hand.\" I looked down. My hand was already lifted. "
   "[whispering] Part two is on my channel. Subscribe... before someone sleeps above you.",
   [clip(grade={"dim": 0.9, "tint": COOL}),
    clip("blanket-0.2", file="clip2.mp4"),
    card("whispered-0.2", "!", "Son · Whisper", ["Papa, she's cold.", "Give her your hand."]),
    clip("looked-0.2", file="clip3.mp4"),
    title3("part-0.1", "PART 2", "ON THE", "CHANNEL.", "Above the Bed continues", ("channel", 0.3))],
   [("sting", "my", 0), ("heartbeat", "blanket", 0), ("buzz", "whispered", 0), ("sting", "lifted", 0)],
   ["lifted"], ["whispered", "lifted"],
   {"scene": 0, "lines": ["SOMEONE SLEEPS", "ABOVE HIS BED"], "sub": "he sleeps alone"},
   "Above the Bed · Pt 1: My Son Says Someone Sleeps Above Him",
   "My son sleeps alone but says someone sleeps above his bed. Tonight his blanket rose. Then he asked me to give her my hand.",
   "Would you take her hand?",
   clips=["child bedroom night",
          {"ai": "A small child's bed in a dark room, the blanket lifted in the air by something unseen above it, ceiling fan still, blue night light", "move": "dolly-in", "fallback": "bedroom ceiling dark"},
          {"ai": "A father's hand lifted toward a dark ceiling above a child's bed, pale cold light on his fingers, from behind", "motion": "the father's open hand slowly rises higher", "fallback": "hand reaching dark"}],
   series=SR(1, "My Son Says Someone Sleeps Above Him"), share="the friend whose kid sleeps alone",
   langs=L.build(1))

day.ep("above-p2", "series",
   "[whispering] Never give your hand to the ceiling. [quietly] I pulled back. Cold fingers gripped mine, lifting. "
   "My son giggled: \"She likes you, Papa.\" [long pause] My wife gasped in the doorway: \"Why are you up there?\" "
   "[whispering] Below, my body slept beside our son. Subscribe... and never trust a quiet ceiling.",
   [clip(grade={"dim": 0.8, "desat": 0.3, "tint": COOL}),
    clip("cold-0.2", file="clip2.mp4"),
    clip("gasped-0.2", file="clip3.mp4"),
    title3("below-0.1", "I WAS UP", "THERE. HE", "WAS BELOW.", "Part 1 is on the channel", ("subscribe", 0.4))],
   [("sting", "never", 0), ("heartbeat", "cold", 0), ("sting", "gasped", 0), ("sting", "below", 0)],
   ["gripped"], ["gasped", "below"],
   {"scene": 0, "lines": ["NEVER GIVE", "YOUR HAND UP"], "sub": "the ceiling was waiting"},
   "Above the Bed · Pt 2: Cold Fingers Lifted Me. I Was Below.",
   "Cold fingers gripped my hand from the ceiling. My wife asked why I was up there. Below, my body slept beside our son.",
   "Would you look down?",
   clips=["bedroom ceiling night",
          {"ai": "A dark bedroom ceiling seen from below with long pale fingers reaching down from the shadows toward a child's bed", "move": "dolly-in", "fallback": "dark ceiling room"},
          {"ai": "A woman in a doorway looking up in horror at the ceiling of a dark bedroom, father and son asleep in the bed below, teal night light", "motion": "the woman slowly raises her hand to her mouth", "fallback": "woman doorway dark"}],
   series=SR(2, "Cold Fingers Lifted Me. I Was Below"), share="the friend who sleeps beside their kid",
   langs=L.build(2))

day.save()
