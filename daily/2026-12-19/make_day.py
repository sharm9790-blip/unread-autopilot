import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

LANGS = {
 "hi": ("बिल्ली ने मुझे बेटी को गले लगाने नहीं दिया", "काली ने मीरा को पिहू को गले लगाने से रोका।"),
 "ta": ("பூனை மகளை அணைக்க விடவில்லை. அவள் சொன்னாள்: ஏற்கனவே அணைத்தாய்", "காளி மீராவை பிஹுவை அணைக்க விடவில்லை."),
 "te": ("పిల్లి నన్ను కూతుర్ని హత్తుకోనివ్వలేదు. ఆమె: ఇప్పటికే హత్తుకున్నావు", "కాళి మీరాను పిహును హత్తుకోనివ్వలేదు."),
 "bn": ("বিড়াল মেয়েকে জড়িয়ে ধরতে দিল না। সে বলল: ধরেছ তো", "কালী মীরাকে পিহুকে জড়াতে দিল না।"),
 "mr": ("मांजराने मुलीला मिठी मारू दिली नाही. ती म्हणाली: मारलीस की", "काळीने मीराला पिहूला मिठी मारू दिली नाही."),
 "ur": ("بلی نے مجھے بیٹی کو گلے نہ لگانے دیا۔ وہ بولی: لگا چکی ہو", "کالی نے میرا کو پیہو کو گلے لگانے سے روکا۔"),
 "fil": ("Hinarang ng Pusa Kong Yakapin ang Anak Ko. Yakap Mo Na Raw Ako", "Hinarang ni Kaali si Meera sa pagyakap kay Pihu."),
 "id": ("Kucing Menghalangiku Memeluk Putriku. Katanya Aku Sudah Memeluknya", "Kaali menghalangi Meera memeluk Pihu."),
 "ms": ("Kucing Halang Saya Peluk Anak. Dia Kata Saya Dah Peluk", "Kaali menghalang Meera memeluk Pihu."),
 "my": ("ကြောင်က သမီးကို မဖက်ခိုင်း။ သူက ဖက်ပြီးပြီတဲ့", "ကာလီက မီရာကို ပီဟူကို မဖက်ခိုင်းပါ။"),
 "th": ("แมวขวางไม่ให้กอดลูก ลูกบอกว่ากอดไปแล้ว", "กาลีขวางมีราไม่ให้กอดพิหู"),
 "vi": ("Mèo Chặn Tôi Ôm Con Gái. Con Nói Mẹ Ôm Rồi", "Kaali chặn Meera ôm Pihu."),
 "es": ("Mi Gata Me Impidió Abrazar a Mi Hija. Dijo: Ya Me Abrazaste", "Kaali impidió que Meera abrazara a Pihu."),
 "pt": ("Minha Gata Me Impediu de Abraçar Minha Filha. Ela Disse: Já Abraçou", "Kaali impediu Meera de abraçar Pihu."),
 "fr": ("Ma Chatte M'a Empêchée d'Embrasser Ma Fille. Elle Dit: Déjà Fait", "Kaali a empêché Meera de serrer Pihu."),
 "de": ("Meine Katze Ließ Mich Meine Tochter Nicht Umarmen. Sie Sagte: Schon Passiert", "Kaali hinderte Meera daran, Pihu zu umarmen."),
 "it": ("La Gatta Non Mi Ha Fatto Abbracciare Mia Figlia. Disse: Già Fatto", "Kaali ha impedito a Meera di abbracciare Pihu."),
 "nl": ("Mijn Kat Liet Me Mijn Dochter Niet Knuffelen. Ze Zei: Al Gedaan", "Kaali hield Meera tegen Pihu te knuffelen."),
 "sv": ("Katten Hindrade Mig Från Att Krama Min Dotter. Hon Sa: Redan Gjort", "Kaali hindrade Meera från att krama Pihu."),
 "pl": ("Kot Nie Pozwolił Mi Przytulić Córki. Powiedziała: Już To Zrobiłaś", "Kaali nie pozwoliła Meerze przytulić Pihu."),
 "ru": ("Кошка Не Дала Обнять Дочь. Она Сказала: Ты Уже Обняла", "Кали не дала Мире обнять Пиху."),
 "tr": ("Kedim Kızıma Sarılmama İzin Vermedi. Dedi ki: Zaten Sarıldın", "Kaali Meera'nın Pihu'ya sarılmasını engelledi."),
 "ar": ("منعتني قطتي من احتضان ابنتي. قالت: احتضنتني بالفعل", "منعت كالي ميرا من احتضان بيهو."),
 "ja": ("猫が娘を抱きしめさせない。娘は「もう抱いたよ」と言った", "カーリはミーラがピフを抱くのを止めた。"),
 "ko": ("고양이가 딸을 안지 못하게 막았다. 딸은 이미 안았다고 했다", "칼리가 미라가 피후를 안는 걸 막았다."),
 "zh-CN": ("猫不让我抱女儿。她说：你已经抱过了", "卡莉拦住米拉，不让她抱皮胡。"),
}

day.ep("blocked-hug", "pet-warning",
   "[whispering] Kaali blocked Meera from hugging Pihu. [quietly] Her bell was silent, claws out. Pihu smiled: "
   "Mama, you hugged me already. [long pause] Wet footprints, Meera's size, led to Pihu's bed. "
   "[whispering] Subscribe... and never hug anyone Kaali blocked.",
   [clip(),
    clip("bell-0.1", file="clip2.mp4"),
    clip("mama-0.2", file="clip3.mp4"),
    clip("wet-0.1", file="clip4.mp4"),
    title3("subscribe-0.5", "SHE ALREADY", "HUGGED", "HER.", "Hug her or run?", ("subscribe", 0.4))],
   [("sting", "kaali", 0), ("heartbeat", "bell", 0), ("sting", "mama", 0), ("sting", "wet", 0)],
   ["wet"], ["footprints"],
   {"scene": 0, "lines": ["CAT BLOCKED", "THE HUG"], "sub": "Pihu says Mama already hugged her"},
   "My Cat Blocked Me From My Daughter. She Said I Hugged Her Already.",
   "Kaali blocked Meera from hugging Pihu. Pihu smiled: Mama, you hugged me already. Wet footprints, Meera's size, led to her bed.",
   "Hug her or run?",
   clips=[{"ai": "Kaali the black cat with red collar standing stiff in front of Pihu's bedroom doorway, claws out, fur on end, Meera in blue scrubs and grey cardigan reaching toward Pihu behind her, dim amber hallway light", "key": True,
           "motion": "Kaali arches her back and slowly spreads her claws as Meera's hand stops in mid-air", "move": "dolly-in", "fallback": "black cat dark"},
          {"ai": "Close-up of Kaali's red collar with its tiny bell, perfectly still and silent, her amber eyes glaring up at the camera in a dark hallway", "motion": "Kaali's amber eyes narrow and the bell trembles without a sound", "move": "pan-left", "fallback": "cat eyes dark"},
          {"ai": "Pihu in her yellow star nightdress sitting up in bed hugging her pink rabbit, smiling sweetly at Meera standing in the doorway, warm lamp light", "motion": "Pihu tilts her head and smiles while squeezing her rabbit", "move": "pan-right", "fallback": "child bedroom night"},
          {"ai": "Wet footprints on a dark wooden floor leading from the hallway to Pihu's bed, a shadowy shape in a grey cardigan crouched over the sleeping child, cold teal light", "key": True,
           "motion": "a new wet footprint slowly appears on the floor and the shadowy shape lifts its head", "move": "rise", "fallback": "dark figure hallway"}],
   look="2d", kind="pet-warning", share="the friend who sleeps with the door open",
   langs={k: {"title": t, "hook": h} for k, (t, h) in LANGS.items()})

day.save()
