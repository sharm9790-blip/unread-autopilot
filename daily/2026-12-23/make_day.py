import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

LANGS = {
 "hi": ("मैंने बेटी की नाइट-लाइट निकाली। कमरा फिर भी रोशन रहा", "दादी ने कहा था: पिहू की नाइट-लाइट कभी मत बंद करना।"),
 "ta": ("மகளின் நைட்-லைட்டை பிடுங்கினேன். அறை இன்னும் ஒளிர்ந்தது", "பாட்டி சொன்னார்: பிஹுவின் இரவு விளக்கை அணைக்காதே."),
 "te": ("కూతురి నైట్-లైట్ తీసేశాను. గది ఇంకా వెలుగుతూనే ఉంది", "అమ్మమ్మ చెప్పింది: పిహు నైట్-లైట్ ఎప్పుడూ ఆపకు."),
 "bn": ("মেয়ের নাইট-লাইট খুলে দিলাম। ঘর তবু আলোয় ভরা", "ঠাকুমা বলতেন: পিহুর নাইট-লাইট কখনও বন্ধ কোরো না।"),
 "mr": ("मुलीचा नाईट-लाईट काढला. खोली तरीही उजळलेली", "आजी म्हणाली होती: पिहूचा नाईट-लाईट कधी बंद करू नकोस."),
 "ur": ("میں نے بیٹی کی نائٹ لائٹ نکالی۔ کمرہ پھر بھی روشن رہا", "دادی نے کہا تھا: پیہو کی نائٹ لائٹ کبھی بند مت کرنا۔"),
 "fil": ("Hinugot Ko ang Night-Light ng Anak Ko. Maliwanag Pa Rin ang Kuwarto", "Babala ni Lola: huwag kailanman hugutin ang night-light ni Pihu."),
 "id": ("Kucabut Lampu Tidur Putriku. Kamarnya Tetap Terang", "Kata nenek: jangan pernah cabut lampu tidur Pihu."),
 "ms": ("Saya Cabut Lampu Tidur Anak Saya. Bilik Masih Terang", "Nenek pesan: jangan sekali-kali cabut lampu tidur Pihu."),
 "my": ("သမီးရဲ့ညမီးကို ဖြုတ်လိုက်တယ်။ အခန်းက ဆက်လင်းနေတယ်", "အဘွားသတိပေးခဲ့တယ်: ပီဟူ့ညမီးကို ဘယ်တော့မှ မဖြုတ်ပါနဲ့။"),
 "th": ("ฉันถอดปลั๊กไฟกลางคืนของลูกสาว ห้องยังสว่างอยู่", "คุณยายเตือน: อย่าถอดปลั๊กไฟกลางคืนของปีหู"),
 "vi": ("Tôi Rút Đèn Ngủ Của Con Gái. Căn Phòng Vẫn Sáng", "Bà dặn: đừng bao giờ rút đèn ngủ của Pihu."),
 "es": ("Desenchufé la Luz Nocturna de Mi Hija. El Cuarto Siguió Iluminado", "La abuela advirtió: nunca desenchufes la luz de Pihu."),
 "pt": ("Desliguei a Luz de Presença da Minha Filha. O Quarto Continuou Aceso", "A avó avisou: nunca desligue a luz de Pihu."),
 "fr": ("J'ai Débranché la Veilleuse de Ma Fille. La Chambre Est Restée Éclairée", "Grand-mère avait prévenu: ne débranche jamais la veilleuse de Pihu."),
 "de": ("Ich Zog das Nachtlicht Meiner Tochter. Das Zimmer Blieb Hell", "Oma warnte: Zieh nie Pihus Nachtlicht aus der Steckdose."),
 "it": ("Ho Staccato la Luce Notturna di Mia Figlia. La Stanza È Rimasta Accesa", "La nonna avvertiva: non staccare mai la luce di Pihu."),
 "nl": ("Ik Trok het Nachtlampje van Mijn Dochter Eruit. De Kamer Bleef Verlicht", "Oma waarschuwde: trek nooit Pihu's nachtlampje eruit."),
 "sv": ("Jag Drog Ur Min Dotters Nattlampa. Rummet Förblev Upplyst", "Mormor varnade: dra aldrig ur Pihus nattlampa."),
 "pl": ("Wyciągnąłem Lampkę Nocną Córki. Pokój Nadal Był Jasny", "Babcia ostrzegała: nigdy nie wyłączaj lampki Pihu."),
 "ru": ("Я Выдернула Ночник Дочери. Комната Осталась Освещённой", "Бабушка предупреждала: никогда не выключай ночник Пиху."),
 "tr": ("Kızımın Gece Lambasını Çektim. Oda Aydınlık Kaldı", "Babaanne uyarmıştı: Pihu'nun gece lambasını asla çıkarma."),
 "ar": ("سحبت مصباح ابنتي الليلي. بقيت الغرفة مضيئة", "حذّرت الجدة: لا تفصلي مصباح بيهو الليلي أبداً."),
 "ja": ("娘の常夜灯を抜いた。部屋は明るいままだった", "祖母は言った。ピフの常夜灯は絶対に抜くな。"),
 "ko": ("딸의 수면등을 뽑았다. 방은 여전히 환했다", "할머니는 경고했다. 피후의 수면등은 절대 뽑지 마."),
 "zh-CN": ("我拔掉了女儿的小夜灯。房间依然亮着", "奶奶警告过：千万别拔掉皮乎的小夜灯。"),
}

day.ep("night-light", "rules",
   "[whispering] Never unplug Pihu's night-light, Dadi warned. [quietly] Meera did. The room stayed lit. "
   "[long pause] Pihu whispered, Mama, she's keeping it on for me. [whispering] On the wall, a tall shadow bent over "
   "the bed. Subscribe... and never unplug the night-light.",
   [clip(),
    clip("meera-0.1", file="clip2.mp4"),
    clip("whispered-0.1", file="clip3.mp4"),
    clip("wall-0.5", file="clip4.mp4"),
    title3("subscribe-0.5", "NO ONE WAS", "STANDING THERE.", "", "Plug it back in or run?", ("subscribe", 0.4))],
   [("sting", "never", 0), ("heartbeat", "meera", 0), ("sting", "whispered", 0), ("sting", "wall", 0)],
   ["unplug"], ["wall"],
   {"scene": 0, "lines": ["NEVER UNPLUG", "HER NIGHT-LIGHT"], "sub": "the room stayed lit"},
   "I Unplugged My Daughter's Night-Light. The Room Stayed Lit.",
   "Dadi warned Meera never to unplug Pihu's night-light. Meera did. The room stayed lit, and something was bending over the bed.",
   "Plug it back in or run?",
   clips=[{"ai": "A child's night-light lying unplugged on a dark bedroom floor beside a wall socket, yet the small bedroom still glows with soft amber light, close-up, teal shadows", "key": True,
           "motion": "the unplugged night-light's cord drifts slightly as the amber glow pulses once", "move": "dolly-in", "fallback": "night light dark room"},
          {"ai": "Meera in blue scrubs and grey cardigan standing in a dark bedroom doorway holding an unplugged night-light, looking confused at the glowing room, amber light on her face", "motion": "Meera slowly lowers the night-light, her eyes widening", "move": "pan-left", "fallback": "woman doorway night"},
          {"ai": "Pihu in her yellow star nightdress sitting up in bed hugging her pink rabbit, whispering with eyes half closed, Kaali the black cat with fur on end at the foot of the bed, amber glow", "motion": "Pihu slowly turns her head toward the wall while Kaali's fur rises", "move": "dolly-in", "fallback": "child bedroom night"},
          {"ai": "A tall thin black shadow on a bedroom wall bending over a small child's bed, no person casting it, amber glow, teal darkness, Pihu's rabbit on the pillow", "key": True,
           "motion": "the tall shadow on the wall slowly bends lower over the bed", "move": "rise", "fallback": "dark shadow wall"}],
   look="2d", kind="rules", share="the friend who sleeps with a night-light on",
   langs={k: {"title": t, "hook": h} for k, (t, h) in LANGS.items()})

day.save()
