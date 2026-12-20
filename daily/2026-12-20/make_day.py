import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

LANGS = {
 "hi": ("मेरी बेटी नींद में बोली: मम्मी अभी भी काम पर हैं", "नींद में पिहू के जवाब मत देना।"),
 "ta": ("மகள் தூக்கத்தில் சொன்னாள்: அம்மா இன்னும் வேலையில்", "தூக்கத்தில் பிஹுவுக்கு பதில் சொல்லாதே."),
 "te": ("నా కూతురు నిద్రలో అంది: అమ్మ ఇంకా పనిలోనే ఉంది", "నిద్రలో పిహుకు సమాధానం చెప్పకు."),
 "bn": ("মেয়ে ঘুমের মধ্যে বলল: মা এখনও কাজে আছে", "ঘুমের মধ্যে পিহুকে উত্তর দিও না।"),
 "mr": ("मुलगी झोपेत म्हणाली: आई अजून कामावरच आहे", "झोपेत पिहूला उत्तर देऊ नकोस."),
 "ur": ("بیٹی نیند میں بولی: ماما ابھی کام پر ہیں", "نیند میں پیہو کو جواب مت دینا۔"),
 "fil": ("Nagsalita ang Anak Ko sa Tulog: Nasa Trabaho Pa Raw Ako", "Huwag sagutin si Pihu kapag nagsasalita siya sa tulog."),
 "id": ("Putriku Mengigau: Mama Masih di Tempat Kerja", "Jangan jawab Pihu saat dia mengigau."),
 "ms": ("Anak Saya Mengigau: Mama Masih di Tempat Kerja", "Jangan jawab Pihu ketika dia mengigau."),
 "my": ("သမီး အိပ်မက်ထဲပြောတယ်: မေမေ အလုပ်မှာပဲ", "အိပ်ပျော်နေတဲ့ ပီဟူကို မဖြေပါနဲ့။"),
 "th": ("ลูกสาวละเมอว่า แม่ยังอยู่ที่ทำงาน", "อย่าตอบพิหูตอนที่เธอละเมอ"),
 "vi": ("Con Gái Nói Mớ: Mẹ Vẫn Đang Ở Chỗ Làm", "Đừng trả lời Pihu khi con nói mớ."),
 "es": ("Mi Hija Habló Dormida: Mamá Sigue en el Trabajo", "Nunca respondas a Pihu cuando habla dormida."),
 "pt": ("Minha Filha Falou Dormindo: A Mamãe Ainda Está no Trabalho", "Nunca responda a Pihu quando ela fala dormindo."),
 "fr": ("Ma Fille a Dit en Dormant: Maman Est Encore au Travail", "Ne réponds jamais à Pihu quand elle parle en dormant."),
 "de": ("Meine Tochter Sagte im Schlaf: Mama Ist Noch bei der Arbeit", "Antworte Pihu nie, wenn sie im Schlaf spricht."),
 "it": ("Mia Figlia Ha Detto nel Sonno: La Mamma È Ancora al Lavoro", "Non rispondere mai a Pihu quando parla nel sonno."),
 "nl": ("Mijn Dochter Zei in Haar Slaap: Mama Is Nog op Werk", "Antwoord Pihu nooit als ze in haar slaap praat."),
 "sv": ("Min Dotter Sa i Sömnen: Mamma Är Fortfarande på Jobbet", "Svara aldrig Pihu när hon pratar i sömnen."),
 "pl": ("Córka Powiedziała przez Sen: Mama Wciąż Jest w Pracy", "Nigdy nie odpowiadaj Pihu, gdy mówi przez sen."),
 "ru": ("Дочь Сказала Во Сне: Мама Всё Ещё на Работе", "Никогда не отвечай Пихе, когда она говорит во сне."),
 "tr": ("Kızım Uykusunda Dedi ki: Annem Hâlâ İşte", "Pihu uykusunda konuşurken ona asla cevap verme."),
 "ar": ("قالت ابنتي في نومها: ماما ما زالت في العمل", "لا تجيبي بيهو أبدًا عندما تتكلم وهي نائمة."),
 "ja": ("娘が寝言で言った。ママはまだ仕事中", "ピフが寝言を言っても答えてはいけない。"),
 "ko": ("딸이 잠꼬대로 말했다. 엄마는 아직 일하는 중이야", "피후가 잠꼬대할 때는 절대 대답하지 마."),
 "zh-CN": ("女儿说梦话：妈妈还在上班", "皮胡说梦话时，千万别回答。"),
}

day.ep("sleep-talk", "rules",
   "[whispering] Never answer Pihu when she talks in her sleep. [quietly] Meera's shift ended early, and she answered anyway. "
   "[long pause] Pihu's eyes stayed shut. She whispered, Mama's still at the hospital. "
   "[whispering] Subscribe... and never answer her in her sleep.",
   [clip(),
    clip("meera-0.1", file="clip2.mp4"),
    clip("eyes-0.1", file="clip3.mp4"),
    clip("mamas-0.1", file="clip4.mp4"),
    title3("subscribe-0.5", "MAMA'S STILL", "AT WORK.", "", "Answer her or run?", ("subscribe", 0.4))],
   [("sting", "never", 0), ("heartbeat", "answered", 0), ("sting", "eyes", 0), ("sting", "mamas", 0)],
   ["answered"], ["hospital"],
   {"scene": 0, "lines": ["DON'T ANSWER", "HER SLEEP-TALK"], "sub": "Pihu says Mama's still at work"},
   "My Daughter Talks in Her Sleep. She Said I'm Still at Work.",
   "Never answer Pihu when she talks in her sleep. Meera did. Pihu whispered, Mama's still at the hospital.",
   "Answer her or run?",
   clips=[{"ai": "Pihu in her yellow star nightdress asleep in bed hugging her pink rabbit, eyes shut, lips moving, Kaali the black cat sitting rigid at the foot of the bed staring at the doorway, dim amber night-light", "key": True,
           "motion": "Pihu's lips move softly in her sleep while Kaali's ears turn toward the door", "move": "dolly-in", "fallback": "child sleeping dark room"},
          {"ai": "Meera in blue scrubs and grey cardigan standing in the dark bedroom doorway, hand on the frame, leaning in to listen, hallway light behind her", "motion": "Meera slowly leans closer toward the sleeping child", "move": "pan-left", "fallback": "dark doorway bedroom"},
          {"ai": "Close-up of Pihu's sleeping face, eyes firmly shut, lips parted in a whisper, pink rabbit under her chin, soft teal moonlight", "motion": "Pihu's lips move in a slow whisper while her eyes stay shut", "move": "dolly-in", "fallback": "sleeping child night"},
          {"ai": "Meera's hospital ID lanyard lying on the bedside table beside the sleeping Pihu, and behind the bed a tall dark figure in a grey cardigan standing in shadow with a faint smile, cold teal light", "key": True,
           "motion": "the shadowy figure in the cardigan slowly tilts its head as the lanyard glints", "move": "rise", "fallback": "dark figure bedroom"}],
   look="2d", kind="rules", share="the friend whose kid talks in their sleep",
   langs={k: {"title": t, "hook": h} for k, (t, h) in LANGS.items()})

day.save()
