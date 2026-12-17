import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

LANGS = {
 "hi": ("बेड 7 की बुढ़िया ने पिहू का नाम लिया। मैंने बताया नहीं था", "बेड 7 की बुढ़िया ने पिहू को पुकारा।"),
 "ta": ("படுக்கை 7 பாட்டி பிஹுவின் பெயரைச் சொன்னாள். நான் சொல்லவே இல்லை", "படுக்கை 7 பாட்டி பிஹுவைக் கேட்டாள்."),
 "te": ("బెడ్ 7 ముసలావిడ పిహు పేరు చెప్పింది. నేను చెప్పలేదు", "బెడ్ 7 ముసలావిడ పిహును అడిగింది."),
 "bn": ("বেড ৭-এর বুড়ি পিহুর নাম বলল। আমি বলিনি", "বেড ৭-এর বুড়ি পিহুকে ডাকল।"),
 "mr": ("बेड ७ वरच्या आजीने पिहूचे नाव घेतले. मी सांगितले नव्हते", "बेड ७ वरच्या आजीने पिहूला हाक मारली."),
 "ur": ("بیڈ 7 کی بڑھیا نے پیہو کا نام لیا۔ میں نے بتایا نہیں تھا", "بیڈ 7 کی بڑھیا نے پیہو کو پکارا۔"),
 "fil": ("Binanggit ng Matanda sa Bed 7 ang Pangalan ni Pihu. Hindi Ko Sinabi", "Hinanap ng matanda sa Bed 7 si Pihu."),
 "id": ("Nenek di Bed 7 Menyebut Nama Pihu. Aku Tak Pernah Bilang", "Nenek di Bed 7 menanyakan Pihu."),
 "ms": ("Nenek di Bed 7 Sebut Nama Pihu. Saya Tak Pernah Beritahu", "Nenek di Bed 7 bertanya tentang Pihu."),
 "my": ("ကုတင် ၇ က အဘွားကြီး ပီဟူ့နာမည်ခေါ်တယ်။ ကျွန်မမပြောခဲ့ဘူး", "ကုတင် ၇ က အဘွားကြီးက ပီဟူကိုမေးတယ်။"),
 "th": ("ยายเตียง 7 เรียกชื่อพิหู ฉันไม่เคยบอก", "ยายเตียง 7 ถามหาพิหู"),
 "vi": ("Bà Cụ Giường 7 Gọi Tên Pihu. Tôi Chưa Từng Nói", "Bà cụ giường 7 hỏi về Pihu."),
 "es": ("La Anciana de la Cama 7 Dijo el Nombre de Pihu. Nunca Se Lo Dije", "La anciana de la cama 7 preguntó por Pihu."),
 "pt": ("A Idosa do Leito 7 Disse o Nome de Pihu. Eu Nunca Contei", "A idosa do leito 7 perguntou por Pihu."),
 "fr": ("La Vieille du Lit 7 a Dit le Nom de Pihu. Je ne l'ai Jamais Dit", "La vieille du lit 7 a demandé Pihu."),
 "de": ("Die Alte in Bett 7 Nannte Pihus Namen. Ich Habe Ihn Nie Gesagt", "Die Alte in Bett 7 fragte nach Pihu."),
 "it": ("La Vecchia del Letto 7 Ha Detto il Nome di Pihu. Non Gliel'Ho Detto", "La vecchia del letto 7 ha chiesto di Pihu."),
 "nl": ("De Oude Vrouw in Bed 7 Noemde Pihu. Ik Zei Het Nooit", "De oude vrouw in bed 7 vroeg naar Pihu."),
 "sv": ("Gumman i Säng 7 Sa Pihus Namn. Jag Har Aldrig Sagt Det", "Gumman i säng 7 frågade efter Pihu."),
 "pl": ("Staruszka z Łóżka 7 Znała Imię Pihu. Nigdy Jej Nie Mówiłam", "Staruszka z łóżka 7 pytała o Pihu."),
 "ru": ("Старуха с Койки 7 Назвала Имя Пиху. Я Не Говорила", "Старуха с койки 7 спросила про Пиху."),
 "tr": ("7. Yataktaki Yaşlı Kadın Pihu'nun Adını Söyledi. Ben Söylemedim", "7. yataktaki yaşlı kadın Pihu'yu sordu."),
 "ar": ("العجوز في السرير 7 نطقت اسم بيهو. لم أخبرها", "العجوز في السرير 7 سألت عن بيهو."),
 "ja": ("7番ベッドの老女が、ピフの名前を呼んだ。教えていない", "7番ベッドの老女がピフを呼んだ。"),
 "ko": ("7번 침대 할머니가 피후의 이름을 불렀다. 말한 적 없다", "7번 침대 할머니가 피후를 찾았다."),
 "zh-CN": ("7号床的老太太叫出了皮胡的名字。我从没说过", "7号床的老太太问起了皮胡。")
}

day.ep("bed-seven", "local-legend",
   "[whispering] The old woman in Bed 7 asked for Pihu. [quietly] Meera never told her that name. "
   "[long pause] She smiled: In my village, we know night mothers' children. "
   "[whispering] Then she hummed Pihu's lullaby. Subscribe... and never tell a woman Pihu's name.",
   [clip(),
    clip("never-0.2", file="clip2.mp4"),
    clip("smiled-0.2", file="clip3.mp4"),
    clip("hummed-0.2", file="clip4.mp4"),
    title3("lullaby-0.2", "SHE KNEW", "PIHU'S", "SONG.", "Would you stay on shift?", ("lullaby", 0.4))],
   [("sting", "old", 0), ("heartbeat", "never", 0), ("sting", "smiled", 0), ("sting", "hummed", 0)],
   ["smiled"], ["hummed"],
   {"scene": 0, "lines": ["BED 7 ASKED", "FOR PIHU"], "sub": "Meera never said her name"},
   "The Old Woman in Bed 7 Said My Daughter's Name. I Never Told Her.",
   "The old woman in Bed 7 asked for Pihu. Meera never told her that name. Then she hummed Pihu's bedtime song.",
   "Stay on shift or run home?",
   clips=[{"ai": "An old frail woman in a hospital bed in a dim ward, face half in shadow, eyes open and staring at the camera, bed number 7 on the rail, cold teal light", "key": True,
           "motion": "the old woman slowly turns her head toward the camera and her eyes open wider", "move": "dolly-in", "fallback": "hospital ward night"},
          {"ai": "Meera in blue scrubs and grey cardigan standing frozen beside Bed 7 in a dim ward, clipboard in hand, staring at the old woman", "motion": "Meera slowly lowers her clipboard", "move": "pan-left", "fallback": "hospital corridor night"},
          {"ai": "The old woman in Bed 7 smiling gently, a faint amber glow on her face, a small village hut and palm trees drawn faintly in the shadows behind her", "motion": "the old woman's smile slowly widens", "move": "pan-right", "fallback": "old woman hospital"},
          {"ai": "Meera's phone on the nurses' desk showing a baby monitor view of Pihu asleep with her pink rabbit, the old woman's bed blurred behind it, both lit amber", "key": True,
           "motion": "on the monitor screen Pihu's lips slowly start to move in time with a hum", "move": "rise", "fallback": "phone screen dark"}],
   look="2d", kind="local-legend", share="the friend who works night shifts",
   langs={k: {"title": t, "hook": h} for k, (t, h) in LANGS.items()})

day.save()
