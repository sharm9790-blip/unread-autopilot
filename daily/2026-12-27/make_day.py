import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

LANGS = {
 "hi": ("पिहू ने दादी की खाली कुर्सी को शुभरात्रि कहा। कुर्सी ने जवाब दिया", "पिहू ने खाली कुर्सी को शुभरात्रि कहा, और कुर्सी से आवाज़ आई।"),
 "ta": ("பிஹு பாட்டியின் காலி நாற்காலிக்கு குட்நைட் சொன்னாள். அது பதில் சொன்னது", "பிஹு காலி நாற்காலிக்கு குட்நைட் சொன்னாள், நாற்காலி பதில் சொன்னது."),
 "te": ("పిహు నానమ్మ ఖాళీ కుర్చీకి గుడ్‌నైట్ చెప్పింది. అది బదులిచ్చింది", "పిహు ఖాళీ కుర్చీకి గుడ్‌నైట్ చెప్పింది, కుర్చీ బదులిచ్చింది."),
 "bn": ("পিহু দাদির খালি চেয়ারকে শুভরাত্রি বলল। চেয়ারটা উত্তর দিল", "পিহু খালি চেয়ারকে শুভরাত্রি বলল, আর চেয়ার উত্তর দিল।"),
 "mr": ("पिहूने आजीच्या रिकाम्या खुर्चीला शुभरात्री म्हटले. खुर्चीने उत्तर दिले", "पिहूने रिकाम्या खुर्चीला शुभरात्री म्हटले, आणि खुर्चीने उत्तर दिले."),
 "ur": ("پیہو نے دادی کی خالی کرسی کو شب بخیر کہا۔ کرسی نے جواب دیا", "پیہو نے خالی کرسی کو شب بخیر کہا، اور کرسی نے جواب دیا۔"),
 "fil": ("Nag-Goodnight si Pihu sa Walang Laman na Upuan ni Lola. Sumagot Ito", "Nag-goodnight si Pihu sa walang laman na upuan, at sumagot ang upuan."),
 "id": ("Pihu Mengucap Selamat Malam pada Kursi Kosong Nenek. Kursi Itu Menjawab", "Pihu mengucap selamat malam pada kursi kosong, dan kursi itu menjawab."),
 "ms": ("Pihu Ucap Selamat Malam pada Kerusi Kosong Nenek. Kerusi Itu Menjawab", "Pihu ucap selamat malam pada kerusi kosong, dan kerusi itu menjawab."),
 "my": ("ပီဟူက အဖွားရဲ့ ကုလားထိုင်လွတ်ကို ညအိပ်ပါလို့ပြောတယ်။ ပြန်ဖြေတယ်", "ပီဟူက ကုလားထိုင်လွတ်ကို ညအိပ်ပါလို့ပြောတော့ ကုလားထိုင်က ပြန်ဖြေတယ်။"),
 "th": ("ปีหูบอกฝันดีกับเก้าอี้ว่างของยาย เก้าอี้ตอบกลับมา", "ปีหูบอกฝันดีกับเก้าอี้ว่าง และเก้าอี้ก็ตอบกลับมา"),
 "vi": ("Pihu Chúc Ngủ Ngon Chiếc Ghế Trống của Bà. Chiếc Ghế Đáp Lại", "Pihu chúc ngủ ngon chiếc ghế trống, và chiếc ghế đáp lại."),
 "es": ("Pihu Dio las Buenas Noches a la Silla Vacía de la Abuela. Respondió", "Pihu dio las buenas noches a la silla vacía, y la silla respondió."),
 "pt": ("Pihu Deu Boa Noite à Cadeira Vazia da Vovó. Ela Respondeu", "Pihu deu boa noite à cadeira vazia, e a cadeira respondeu."),
 "fr": ("Pihu a Dit Bonne Nuit à la Chaise Vide de Mamie. Elle a Répondu", "Pihu a dit bonne nuit à la chaise vide, et la chaise a répondu."),
 "de": ("Pihu Sagte Gute Nacht zu Omas Leerem Stuhl. Er Antwortete", "Pihu sagte dem leeren Stuhl gute Nacht, und der Stuhl antwortete."),
 "it": ("Pihu Ha Dato la Buonanotte alla Sedia Vuota della Nonna. Ha Risposto", "Pihu ha dato la buonanotte alla sedia vuota, e la sedia ha risposto."),
 "nl": ("Pihu Zei Welterusten tegen Oma's Lege Stoel. Hij Antwoordde", "Pihu zei welterusten tegen de lege stoel, en de stoel antwoordde."),
 "sv": ("Pihu Sa God Natt till Mormors Tomma Stol. Den Svarade", "Pihu sa god natt till den tomma stolen, och stolen svarade."),
 "pl": ("Pihu Powiedziała Dobranoc Pustemu Krzesłu Babci. Krzesło Odpowiedziało", "Pihu powiedziała dobranoc pustemu krzesłu, a krzesło odpowiedziało."),
 "ru": ("Пиху Пожелала Спокойной Ночи Пустому Стулу Бабушки. Он Ответил", "Пиху пожелала спокойной ночи пустому стулу, и стул ответил."),
 "tr": ("Pihu Babaannenin Boş Sandalyesine İyi Geceler Dedi. Sandalye Cevap Verdi", "Pihu boş sandalyeye iyi geceler dedi ve sandalye cevap verdi."),
 "ar": ("قالت بيهو تصبحين على خير لكرسي جدتها الفارغ. فردّ الكرسي", "قالت بيهو تصبحين على خير للكرسي الفارغ، فردّ عليها الكرسي."),
 "ja": ("ピフはおばあちゃんの空の椅子におやすみと言った。椅子が返事をした", "ピフが空の椅子におやすみと言うと、椅子が返事をした。"),
 "ko": ("피후가 할머니의 빈 의자에게 잘 자라고 했다. 의자가 대답했다", "피후가 빈 의자에게 잘 자라고 하자 의자가 대답했다."),
 "zh-CN": ("皮胡对奶奶的空椅子说晚安。椅子回答了", "皮胡对空椅子说晚安，椅子回答了她。"),
}

day.ep("dadi-chair", "rules",
   "[whispering] Dadi's rule: never say goodnight to her empty chair. [quietly] Tonight, Pihu whispered, Goodnight, Dadi. "
   "[long pause] The chair creaked. A voice answered, Goodnight, beta. [whispering] Pihu looked past Meera. "
   "Dadi, why are you behind Mama? Subscribe... never say goodnight to that chair.",
   [clip(),
    clip("tonight-0.1", file="clip2.mp4"),
    clip("answered-0.2", file="clip3.mp4"),
    clip("looked-0.1", file="clip4.mp4"),
    title3("subscribe-0.5", "DADI WAS", "STANDING", "BEHIND MAMA.", "Would you turn around?", ("subscribe", 0.4))],
   [("sting", "dadis", 0), ("heartbeat", "creaked", 0), ("sting", "answered", 0), ("sting", "behind", 0)],
   ["creaked"], ["behind"],
   {"scene": 0, "lines": ["DON'T SAY", "GOODNIGHT"], "sub": "to Dadi's empty chair"},
   "Pihu Said Goodnight to Dadi's Empty Chair. It Said It Back.",
   "Dadi's rule: never say goodnight to her empty chair. Tonight Pihu did. The chair answered.",
   "Would you turn around?",
   clips=[{"ai": "Dadi's old wooden rocking chair empty in a dark living room, a folded shawl on its seat, moonlight through a window, Pihu's small slippers at the edge of the frame, teal shadows, amber lamp glow", "key": True,
           "motion": "the empty rocking chair slowly rocks forward once as the shawl shifts", "move": "dolly-in", "fallback": "empty rocking chair dark"},
          {"ai": "Pihu in her yellow star nightdress holding her pink rabbit, standing before the empty chair in a dark room, seen from behind, whispering", "motion": "Pihu tilts her head and waves a small hand at the chair",
           "move": "pan-right", "fallback": "child dark room night"},
          {"ai": "Close-up of the old wooden chair's armrest in dim lamplight, dust floating, a faint pressed dent in the shawl as if someone sits there", "motion": "the shawl slowly sinks as if someone is sitting down",
           "move": "dolly-in", "fallback": "old chair shadow"},
          {"ai": "Meera in grey cardigan standing in the dark living room, back to camera, a tall thin shadow of an old woman in a shawl looming right behind her head, Pihu staring up past her in the foreground, Kaali the black cat arched on a shelf", "key": True,
           "motion": "the tall old-woman shadow slowly leans down toward Meera's shoulder while Kaali's fur rises", "move": "rise", "fallback": "dark shadow figure room"}],
   look="2d", kind="rules", share="the friend whose grandma had one strict rule",
   langs={k: {"title": t, "hook": h} for k, (t, h) in LANGS.items()})

day.save()
