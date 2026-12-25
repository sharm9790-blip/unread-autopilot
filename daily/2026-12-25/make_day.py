import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

LANGS = {
 "hi": ("आया ने बेटी की सोते हुए फोटो भेजी। वह तो 8 बजे चली गई थी", "रात 3 बजे आया ने मीरा को फोटो भेजी।"),
 "ta": ("ஆயா மகள் தூங்கும் படத்தை அனுப்பினார். அவர் 8 மணிக்கே போய்விட்டார்", "அதிகாலை 3 மணிக்கு ஆயா மீராவுக்கு ஒரு படம் அனுப்பினார்."),
 "te": ("ఆయా కూతురు నిద్రపోతున్న ఫోటో పంపింది. ఆమె 8కే వెళ్ళిపోయింది", "తెల్లవారుజామున 3 గంటలకు ఆయా మీరాకు ఫోటో పంపింది."),
 "bn": ("আয়া মেয়ের ঘুমন্ত ছবি পাঠাল। সে তো ৮টায় চলে গেছে", "রাত ৩টায় আয়া মীরাকে একটা ছবি পাঠাল।"),
 "mr": ("आयाने मुलीचा झोपलेला फोटो पाठवला. ती तर ८ वाजताच गेली होती", "रात्री ३ वाजता आयाने मीराला फोटो पाठवला."),
 "ur": ("آیا نے بیٹی کی سوتی ہوئی تصویر بھیجی۔ وہ تو آٹھ بجے چلی گئی تھی", "رات 3 بجے آیا نے میرا کو تصویر بھیجی۔"),
 "fil": ("Nagpadala ng Larawan ang Yaya ng Anak Kong Tulog. Umalis Siya ng 8", "Alas-3 ng madaling araw, nagpadala ang yaya ng larawan kay Meera."),
 "id": ("Pengasuh Mengirim Foto Putriku yang Tidur. Dia Pulang Jam 8", "Pukul 3 pagi, pengasuh mengirim foto kepada Meera."),
 "ms": ("Pengasuh Hantar Gambar Anak Saya Tidur. Dia Balik Pukul 8", "Pukul 3 pagi, pengasuh menghantar gambar kepada Meera."),
 "my": ("ကလေးထိန်းက သမီးအိပ်နေတဲ့ ဓာတ်ပုံပို့တယ်။ သူ ၈ နာရီကပဲ ပြန်သွားပြီ", "မနက် ၃ နာရီမှာ ကလေးထိန်းက မီရာကို ဓာတ်ပုံပို့ခဲ့တယ်။"),
 "th": ("พี่เลี้ยงส่งรูปลูกสาวหลับมา แต่เธอกลับไปตั้งแต่ 8 โมง", "ตี 3 พี่เลี้ยงส่งรูปให้มีราดู"),
 "vi": ("Cô Trông Trẻ Gửi Ảnh Con Gái Đang Ngủ. Cô Về Từ 8 Giờ", "3 giờ sáng, cô trông trẻ gửi cho Meera một bức ảnh."),
 "es": ("La Niñera Envió una Foto de Mi Hija Dormida. Se Fue a las 8", "A las 3 de la madrugada, la niñera le envió una foto a Meera."),
 "pt": ("A Babá Mandou Foto da Minha Filha Dormindo. Ela Saiu às 8", "Às 3 da manhã, a babá mandou uma foto para a Meera."),
 "fr": ("La Baby-sitter a Envoyé une Photo de Ma Fille Endormie. Elle Était Partie à 8h", "À 3 h du matin, la baby-sitter a envoyé une photo à Meera."),
 "de": ("Die Babysitterin Schickte ein Foto Meiner Schlafenden Tochter. Sie Ging um 8", "Um 3 Uhr nachts schickte die Babysitterin Meera ein Foto."),
 "it": ("La Babysitter Ha Mandato una Foto di Mia Figlia che Dorme. Era Uscita alle 8", "Alle 3 di notte la babysitter ha mandato una foto a Meera."),
 "nl": ("De Oppas Stuurde een Foto van Mijn Slapende Dochter. Ze Ging om 8 Uur", "Om 3 uur 's nachts stuurde de oppas Meera een foto."),
 "sv": ("Barnvakten Skickade en Bild på Min Sovande Dotter. Hon Gick Klockan 8", "Klockan 3 på natten skickade barnvakten en bild till Meera."),
 "pl": ("Niania Przysłała Zdjęcie Śpiącej Córki. Wyszła o 8", "O 3 w nocy niania wysłała Meerze zdjęcie."),
 "ru": ("Няня Прислала Фото Спящей Дочери. Она Ушла в 8", "В 3 часа ночи няня прислала Мире фото."),
 "tr": ("Bakıcı Uyuyan Kızımın Fotoğrafını Gönderdi. Saat 8'de Gitmişti", "Gece 3'te bakıcı Meera'ya bir fotoğraf gönderdi."),
 "ar": ("أرسلت المربية صورة لابنتي نائمة. غادرت الساعة 8", "في الثالثة فجرًا أرسلت المربية صورة إلى ميرا."),
 "ja": ("ベビーシッターが娘の寝顔の写真を送ってきた。彼女は8時に帰ったはず", "午前3時、シッターがミーラに写真を送った。"),
 "ko": ("보모가 잠든 딸의 사진을 보냈다. 그녀는 8시에 퇴근했다", "새벽 3시, 보모가 미라에게 사진을 보냈다."),
 "zh-CN": ("保姆发来女儿熟睡的照片。她八点就走了", "凌晨3点，保姆给米拉发来一张照片。"),
}

day.ep("sitter-photo", "found-message",
   "[whispering] At 3 AM, the sitter sent Meera a photo. [quietly] Pihu, asleep. The sitter left at eight. "
   "[long pause] A pale hand tucked the blanket. [whispering] The next photo: the hand reached for the camera. "
   "Subscribe... and never open a photo at 3 AM.",
   [clip(),
    clip("asleep-0.1", file="clip2.mp4"),
    clip("pale-0.1", file="clip3.mp4"),
    clip("reached-0.2", file="clip4.mp4"),
    title3("subscribe-0.5", "THE HAND", "WAS INSIDE", "THE ROOM.", "Call home or run?", ("subscribe", 0.4))],
   [("sting", "3", 0), ("heartbeat", "asleep", 0), ("sting", "pale", 0), ("sting", "reached", 0)],
   ["pale"], ["reached"],
   {"scene": 0, "lines": ["3 AM PHOTO", "SHE LEFT AT 8"], "sub": "who tucked her in?"},
   "The Sitter Sent a Photo of My Daughter Asleep. She Left at 8.",
   "At 3 AM, the sitter sent Meera a photo of Pihu asleep. The sitter had left at eight.",
   "Call home or run?",
   clips=[{"ai": "Meera in blue scrubs and grey cardigan under a dim hospital corridor light, staring at a phone screen glowing in her hand, wide-eyed, teal shadows, close-up", "key": True,
           "motion": "Meera's eyes widen as the phone light flickers on her face", "move": "dolly-in", "fallback": "hospital corridor night"},
          {"ai": "Pihu in her yellow star nightdress asleep in bed hugging her pink rabbit, Kaali the black cat sitting rigid on the blanket staring at the corner, dim blue night light", "motion": "Kaali's ears turn slowly toward the dark corner of the room", "move": "pan-left", "fallback": "child bedroom night"},
          {"ai": "A pale thin hand with long fingers tucking a blanket under sleeping Pihu's chin, the arm coming out of darkness beside the bed, teal and amber light", "motion": "the pale hand slowly smooths the blanket and withdraws into the dark", "move": "dolly-in", "fallback": "dark bedroom hand"},
          {"ai": "A pale thin hand reaching straight toward the camera lens from darkness above a child's bed, Pihu's pink rabbit in foreground, extreme close-up, teal darkness", "key": True,
           "motion": "the pale fingers slowly stretch toward the lens until they fill the frame", "move": "rise", "fallback": "dark hand reaching"}],
   look="2d", kind="found-message", share="the friend who checks the nanny cam at 3 AM",
   langs={k: {"title": t, "hook": h} for k, (t, h) in LANGS.items()})

day.save()
