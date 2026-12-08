import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM
import langs as L

day = Day(__file__)
SR = lambda p, e: series("Anklet Bells", p, 2, e)

day.ep("fever-cloth", "second-person",
   "[whispering] Someone wiped my daughter's forehead at 3 AM. [quietly] She had a fever. I was holding both her hands. "
   "The cool cloth touched her again. Slowly. [long pause] My daughter whispered, \"Thanks, Aunty.\" The cloth moved to my forehead. "
   "[whispering] Subscribe... before someone wipes your forehead.",
   [clip(),
    clip("fever-0.2", file="clip2.mp4"), clip("cloth-0.2", file="clip3.mp4"),
    clip("thanks-0.2", file="clip4.mp4"), clip("moved-0.2", file="clip5.mp4"),
    title3("subscribe-0.5", "SHE WIPED", "MY FACE", "TOO.", "Would you look up?", ("subscribe", 0.4))],
   [("sting", "someone", 0), ("heartbeat", "fever", 0), ("sting", "thanks", 0), ("sting", "moved", 0)],
   ["thanks"], ["thanks", "moved"],
   {"scene": 0, "lines": ["SOMEONE WIPED", "HER FOREHEAD"], "sub": "i was holding both her hands"},
   "Someone Wiped My Feverish Daughter's Face. I Was Holding Her.",
   "Someone wiped my daughter's forehead at 3 AM. I was holding both her hands. Then she thanked her.",
   "Look up or stay still?",
   clips=[{"ai": "Raj sitting on a child's bed in a dim room holding a small girl's hands, a damp cloth on a bowl on the bedside table, amber lamp light", "key": True, "motion": "a damp cloth on the girl's forehead lifts off by itself and moves slowly across", "move": "dolly-in", "fallback": "child bed night lamp"},
          {"ai": "Riya, a small girl asleep with flushed cheeks and damp hair on a pillow, a thermometer on the bedside table, teal night light", "motion": "Riya's chest rises with shallow breaths and her eyes flutter", "move": "pan-left", "fallback": "sick child bed night"},
          {"ai": "A wet white cloth hovering over a girl's forehead with no hand holding it, dim bedroom, amber lamp glow", "motion": "the cloth slowly moves down across the girl's forehead", "move": "dolly-in", "fallback": "wet cloth dark room"},
          {"ai": "Riya half awake in bed looking toward a dark corner beside the bed, smiling faintly, her father holding her hands in the foreground", "motion": "Riya turns her head and her lips move to whisper", "move": "dolly-out", "fallback": "dark corner bedroom"},
          {"ai": "Raj's face in shadow close to the camera, a pale cloth hovering near his forehead held by a tall shadowy figure behind him, teal and amber light", "key": True, "motion": "the pale cloth slowly lowers toward Raj's forehead as he freezes", "move": "rise", "fallback": "dark figure behind man"}],
   look="2d", characters="Raj: Indian man, 34, short black hair, grey t-shirt. Riya: girl, 6, two short braids, yellow nightdress.",
   share="the friend who stays up with their sick kid",
   langs=L.build(0))

day.ep("bells-p1", "series",
   "[whispering] Never count anklet bells after midnight. [quietly] Our baby's cradle rocks every night. Chhan... chhan... "
   "Anklet bells. My wife wears none. Last night I counted. Seven. Eight. [long pause] The ninth rang from inside the cradle. "
   "[whispering] Part two is on my channel. Subscribe... before you count the bells.",
   [clip(grade={"dim": 0.9, "tint": COOL}),
    clip("rocks-0.2", file="clip2.mp4"),
    clip("ninth-0.2", file="clip3.mp4"),
    title3("part-0.1", "PART 2", "ON THE", "CHANNEL.", "Anklet Bells continues", ("channel", 0.3))],
   [("sting", "never", 0), ("heartbeat", "rocks", 0), ("buzz", "counted", 0), ("sting", "ninth", 0)],
   ["ninth"], ["ninth", "inside"],
   {"scene": 0, "lines": ["NEVER COUNT", "ANKLET BELLS"], "sub": "the ninth rang inside the cradle"},
   "Anklet Bells · Pt 1: Our Baby's Cradle Rocks. Nobody's There",
   "Never count anklet bells after midnight. Our baby's cradle rocks every night. My wife wears none.",
   "Would you count the bells?",
   clips=["dark nursery night",
          {"ai": "A wooden baby cradle in a dark bedroom rocking gently, a thin ribbon of amber light from the doorway, nobody beside it", "move": "dolly-in", "fallback": "baby cradle dark"},
          {"ai": "A small silver anklet with tiny bells lying inside a baby cradle on a white blanket, one bell glinting, dim teal light", "motion": "the tiny bells tremble and the cradle sways slowly", "fallback": "dark nursery cradle"}],
   series=SR(1, "Our Baby's Cradle Rocks. Nobody's There"), share="the friend with a newborn at home",
   langs=L.build(1))

day.ep("bells-p2", "series",
   "[whispering] Never take an anklet off a sleeping baby. [quietly] I filmed the cradle. A tiny silver anklet was on our baby's ankle. "
   "We never bought one. I unclasped it. The bells stopped. [long pause] Then they rang again, softly, from my wife's ankle. "
   "She smiled: \"Thank you.\" [whispering] Subscribe... and never touch the anklet.",
   [clip(grade={"dim": 0.8, "desat": 0.3, "tint": COOL}),
    clip("unclasped-0.2", file="clip2.mp4"),
    clip("rang-0.2", file="clip3.mp4"),
    title3("thank-0.1", "SHE WAS", "WAITING FOR", "AN ANKLE.", "Part 1 is on the channel", ("subscribe", 0.4))],
   [("sting", "never", 0), ("heartbeat", "filmed", 0), ("sting", "rang", 0), ("sting", "thank", 0)],
   ["unclasped"], ["rang", "thank"],
   {"scene": 0, "lines": ["NEVER TAKE OFF", "BABY'S ANKLET"], "sub": "then the bells rang on my wife"},
   "Anklet Bells · Pt 2: I Took It Off Our Baby. It Was on My Wife",
   "I took the anklet off our baby. The bells stopped. Then they rang again from my wife's ankle.",
   "Would you unclasp it?",
   clips=["phone camera night room",
          {"ai": "A man's hands unclasping a tiny silver anklet from a sleeping baby's ankle in a dark nursery, close-up, cold teal light", "move": "dolly-in", "fallback": "baby feet blanket night"},
          {"ai": "A woman standing in a dark bedroom doorway barefoot, a silver anklet with bells glinting on her ankle, face in shadow, smiling, amber hallway light behind", "motion": "the woman slowly tilts her head and her smile widens", "fallback": "dark figure doorway"}],
   series=SR(2, "I Took It Off Our Baby. It Was on My Wife"), share="the friend who never takes off their baby's anklet",
   langs=L.build(2))

day.save()
