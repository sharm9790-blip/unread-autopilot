import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

LANGS = {
 "hi": ("पिहू ने उस लैंडलाइन से फ़ोन किया जो जून में कट गया था", "पिहू ने मरे हुए लैंडलाइन से मीरा को फ़ोन किया।"),
 "ta": ("ஜூனில் துண்டித்த லேண்ட்லைனில் இருந்து மகள் அழைத்தாள்", "பிஹு செயலிழந்த லேண்ட்லைனில் அழைத்தாள்."),
 "te": ("జూన్‌లో కట్ చేసిన ల్యాండ్‌లైన్ నుండి కూతురు ఫోన్ చేసింది", "పిహు చనిపోయిన ల్యాండ్‌లైన్ నుండి ఫోన్ చేసింది."),
 "bn": ("জুনে কাটা ল্যান্ডলাইন থেকে মেয়ে ফোন করল", "পিহু মরা ল্যান্ডলাইন থেকে ফোন করল।"),
 "mr": ("जूनमध्ये कापलेल्या लँडलाइनवरून मुलीने फोन केला", "पिहूने बंद लँडलाइनवरून फोन केला."),
 "ur": ("بیٹی نے جون میں کٹی لینڈ لائن سے فون کیا", "پیہو نے مردہ لینڈ لائن سے فون کیا۔"),
 "fil": ("Tumawag ang Anak Ko sa Landline na Pinutol Noong Hunyo", "Tumawag si Pihu mula sa patay na landline."),
 "id": ("Putriku Menelepon dari Telepon Rumah yang Diputus Juni", "Pihu menelepon dari telepon rumah mati."),
 "ms": ("Anak Saya Telefon dari Talian Tetap yang Diputus Jun", "Pihu telefon dari talian tetap yang mati."),
 "my": ("ဇွန်လမှာ ဖြတ်ထားတဲ့ လိုင်းကနေ သမီးဖုန်းခေါ်တယ်", "ပီဟူက သေနေတဲ့ ဖုန်းလိုင်းကနေ ခေါ်တယ်။"),
 "th": ("ลูกสาวโทรมาจากโทรศัพท์บ้านที่ถูกตัดสายเมื่อมิถุนายน", "พิหูโทรจากโทรศัพท์บ้านที่ตายแล้ว"),
 "vi": ("Con Gái Gọi Từ Điện Thoại Bàn Đã Cắt Từ Tháng 6", "Pihu gọi từ chiếc điện thoại bàn đã chết."),
 "es": ("Mi Hija Llamó Desde un Teléfono Fijo Cortado en Junio", "Pihu llamó desde el fijo muerto."),
 "pt": ("Minha Filha Ligou do Telefone Fixo Cortado em Junho", "Pihu ligou do telefone fixo morto."),
 "fr": ("Ma Fille a Appelé du Fixe Coupé en Juin", "Pihu a appelé depuis le fixe mort."),
 "de": ("Meine Tochter Rief vom Festnetz an, das Seit Juni Tot Ist", "Pihu rief vom toten Festnetz an."),
 "it": ("Mia Figlia Ha Chiamato dal Fisso Staccato a Giugno", "Pihu ha chiamato dal telefono fisso morto."),
 "nl": ("Mijn Dochter Belde Vanaf een Vaste Lijn die in Juni Werd Afgesloten", "Pihu belde vanaf de dode vaste lijn."),
 "sv": ("Min Dotter Ringde från Fastnätet Vi Stängde i Juni", "Pihu ringde från den döda fasta telefonen."),
 "pl": ("Córka Zadzwoniła z Telefonu Stacjonarnego Odciętego w Czerwcu", "Pihu zadzwoniła z martwego telefonu."),
 "ru": ("Дочь Позвонила с Городского Телефона, Отключённого в Июне", "Пиху позвонила с мёртвого телефона."),
 "tr": ("Kızım Haziranda Kesilen Ev Telefonundan Aradı", "Pihu ölü ev telefonundan aradı."),
 "ar": ("ابنتي اتصلت من هاتف أرضي قُطع في يونيو", "بيهو اتصلت من الهاتف الأرضي الميت."),
 "ja": ("娘が6月に解約した固定電話から電話してきた", "ピフが死んだ固定電話からかけてきた。"),
 "ko": ("딸이 6월에 끊은 집 전화로 전화했다", "피후가 끊긴 집 전화로 전화했다."),
 "zh-CN": ("女儿用六月就停机的座机给我打了电话", "皮胡用已停机的座机打来了电话。")
}

day.ep("landline", "found-message",
   "[whispering] Pihu called Meera from the dead landline. [quietly] It was cut in June. Pihu whispered, "
   "Mama, don't come home yet. [long pause] Dadi's here. [whispering] Dadi died in March. "
   "Subscribe... and never answer a dead landline.",
   [clip(),
    clip("cut-0.1", file="clip2.mp4"),
    clip("dont-0.2", file="clip3.mp4"),
    clip("died-0.4", file="clip4.mp4"),
    title3("subscribe-0.5", "DADI DIED", "IN", "MARCH.", "Go home or stay?", ("subscribe", 0.4))],
   [("sting", "pihu", 0), ("heartbeat", "cut", 0), ("sting", "dadis", 0), ("sting", "died", 0)],
   ["died"], ["died"],
   {"scene": 0, "lines": ["DEAD LANDLINE", "PIHU CALLED"], "sub": "the line was cut in June"},
   "My Daughter Called Me From a Landline We Cut Off in June",
   "Pihu called Meera from the dead landline. Don't come home yet, she whispered. Dadi's here. Dadi died in March.",
   "Go home or stay?",
   clips=[{"ai": "Meera in blue scrubs and grey cardigan at a dim nurses' desk at night, staring at her buzzing phone showing a home landline call, cold teal light", "key": True,
           "motion": "Meera's phone screen flashes and her hand trembles as she lifts it to her ear", "move": "dolly-in", "fallback": "phone ringing night"},
          {"ai": "An old cream landline telephone on a hallway table in a dark house, its cord cut and hanging loose to the floor, amber light from a doorway", "motion": "the receiver slowly lifts a few centimetres off the cradle", "move": "pan-left", "fallback": "old telephone dark"},
          {"ai": "Pihu in her yellow star nightdress holding her pink rabbit and whispering into a landline receiver in a dark hallway, Kaali the black cat staring at her from the floor", "motion": "Pihu whispers into the receiver and Kaali's fur rises", "move": "pan-right", "fallback": "child hallway night"},
          {"ai": "A tall old woman in a white sari standing in the dark hallway behind Pihu, face in shadow, one pale hand resting on Pihu's shoulder, amber glow", "key": True,
           "motion": "the old woman's pale hand slowly tightens on Pihu's shoulder as her head tilts", "move": "rise", "fallback": "dark figure hallway"}],
   look="2d", kind="found-message", share="the friend who works night shifts",
   langs={k: {"title": t, "hook": h} for k, (t, h) in LANGS.items()})

day.save()
