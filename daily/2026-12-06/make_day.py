import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM
import langs as L

day = Day(__file__)
SR = lambda p, e: series("Night Visit", p, 2, e)

day.ep("papa-birthday", "second-person",
   "[whispering] Papa wished me happy birthday at midnight. [quietly] He died last June. I heard his slippers outside my door, "
   "then a knife on a plate. [long pause] A candle lit itself. Papa whispered: \"Don't blow it out, beta. That isn't me holding the knife.\" "
   "[whispering] Subscribe... before Papa wishes you happy birthday.",
   [clip(),
    clip("slippers-0.2", file="clip2.mp4"), clip("knife-0.2", file="clip3.mp4"),
    clip("candle-0.2", file="clip4.mp4"), clip("whispered-0.2", file="clip5.mp4"),
    clip("holding-0.3", file="clip6.mp4"),
    title3("subscribe-0.5", "IT WASN'T", "PAPA", "HOLDING IT.", "Would you blow it out?", ("subscribe", 0.4))],
   [("sting", "papa", 0), ("heartbeat", "slippers", 0), ("sting", "dont", 0), ("sting", "holding", 0)],
   ["whispered"], ["dont", "holding"],
   {"scene": 0, "lines": ["PAPA WISHED ME", "HAPPY BIRTHDAY"], "sub": "papa died last june"},
   "Papa Wished Me Happy Birthday at Midnight. He Died in June",
   "Papa wished me happy birthday at midnight. He died last June. Then a candle lit itself.",
   "Blow it out or not?",
   clips=[{"ai": "Aarav sitting up in bed in a dark bedroom, staring at the bedroom door with a faint warm glow beneath it, wall clock showing midnight", "key": True, "motion": "the glow under the door flickers as Aarav slowly pulls the blanket up", "move": "dolly-in", "fallback": "dark bedroom door night"},
          {"ai": "A pair of old brown rubber slippers on a dark hallway floor outside a bedroom door, warm light under the door, low angle", "motion": "the slippers slowly shuffle one step closer to the door", "move": "pan-left", "fallback": "dark hallway door"},
          {"ai": "A steel knife resting on a white plate beside a small chocolate cake on a dark wooden table, amber light", "motion": "the knife trembles slightly on the plate", "move": "rise", "fallback": "birthday cake dark"},
          {"ai": "A single birthday candle on a small cake in a dark room, close-up, teal shadows", "motion": "the candle ignites by itself and the flame grows", "move": "dolly-in", "fallback": "candle flame dark"},
          {"ai": "Papa, a thin old man in a white kurta, standing in the dark bedroom doorway seen from behind, Aarav in bed in the foreground", "motion": "Papa slowly leans toward the bed", "move": "dolly-out", "fallback": "dark figure doorway"},
          {"ai": "On a dark wall, the shadow of Papa holding a long knife while Papa stands still beside the cake, faces hidden, teal and amber light", "key": True, "motion": "the shadow's arm slowly rises with the knife while Papa stays still", "move": "fall", "fallback": "shadow wall dark"}],
   look="2d", characters="Aarav: Indian man, 28, short black hair, grey t-shirt. Papa: Indian man, 60, grey moustache, white kurta, face in shadow.",
   share="the friend who always celebrates their birthday alone",
   langs=L.build(0))

day.ep("visit-p1", "series",
   "[whispering] My son says Dad tucks him in every night. [quietly] I work nights. I came home early. "
   "Through the window, a man in my shirt kissed his forehead. [long pause] He whispered in my voice: \"Sleep, beta. He's late.\" "
   "[whispering] Part two is on my channel. Subscribe... before Dad tucks you in.",
   [clip(grade={"dim": 0.9, "tint": COOL}),
    clip("through-0.2", file="clip2.mp4"),
    clip("kissed-0.2", file="clip3.mp4"),
    card("whispered-0.2", "!", "Son's room · 2:07 AM", ["Sleep, beta.", "He's late."]),
    title3("part-0.1", "PART 2", "ON THE", "CHANNEL.", "Night Visit continues", ("channel", 0.3))],
   [("sting", "my", 0), ("heartbeat", "through", 0), ("buzz", "whispered", 0), ("sting", "kissed", 0)],
   ["kissed"], ["whispered", "late"],
   {"scene": 0, "lines": ["DAD TUCKS HIM", "IN EVERY NIGHT"], "sub": "i work nights"},
   "Night Visit · Pt 1: My Son Says Dad Tucks Him In. I Work Nights",
   "My son says Dad tucks him in every night. I work nights. Tonight a man in my shirt kissed his forehead.",
   "Would you burst in?",
   clips=["dark window night house",
          {"ai": "A lit child's bedroom window seen from the dark garden outside, a man's silhouette bending over a small bed inside, warm amber glow", "move": "dolly-in", "fallback": "house window night"},
          {"ai": "Inside a child's dark bedroom, a man in a grey shirt bending over a small boy asleep in bed, face hidden in shadow, warm lamp light", "motion": "the man slowly bends lower and the boy's blanket shifts", "fallback": "child bedroom dark"}],
   series=SR(1, "My Son Says Dad Tucks Him In. I Work Nights"), share="the friend whose partner works night shifts",
   langs=L.build(1))

day.ep("visit-p2", "series",
   "[whispering] Never thank the man who tucks your child in. [quietly] I broke the door. My son sat up: \"Papa, you're here twice.\" "
   "[long pause] The man smiled with my face: \"He's the one who's late.\" My son pointed at me. "
   "[whispering] Subscribe... and never thank the man who tucks your child in.",
   [clip(grade={"dim": 0.8, "desat": 0.3, "tint": COOL}),
    clip("sat-0.2", file="clip2.mp4"),
    clip("smiled-0.2", file="clip3.mp4"),
    title3("pointed-0.1", "MY SON", "POINTED", "AT ME.", "Part 1 is on the channel", ("subscribe", 0.4))],
   [("sting", "never", 0), ("heartbeat", "broke", 0), ("sting", "smiled", 0), ("sting", "pointed", 0)],
   ["broke"], ["smiled", "pointed"],
   {"scene": 0, "lines": ["TWO DADS IN", "THE DOORWAY"], "sub": "my son pointed at me"},
   "Night Visit · Pt 2: Two Dads in the Doorway. My Son Pointed at Me",
   "I broke into my son's room. Two dads stood in the doorway. My son pointed at me.",
   "Which dad would you trust?",
   clips=["dark door breaking",
          {"ai": "A small boy sitting up in a dark bed, wide eyes looking at a doorway, blanket clutched, warm lamp glow", "move": "dolly-in", "fallback": "child bed dark"},
          {"ai": "A man in a grey shirt standing in a bedroom doorway smiling, his identical double standing beside the child's bed, both faces half in shadow", "motion": "the smiling man slowly tilts his head toward the other man", "fallback": "dark figure doorway"}],
   series=SR(2, "Two Dads in the Doorway. My Son Pointed at Me"), share="the friend who checks on their kids at night",
   langs=L.build(2))

day.save()
