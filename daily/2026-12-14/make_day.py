import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

LANGS = {
 "hi": ("शाम के बाद बेटी की यूनिफ़ॉर्म बाहर रह गई। उसने बेटी को हाथ हिलाया", "दादी कहती थीं: सूरज ढलने के बाद कपड़े बाहर मत छोड़ना।"),
 "ta": ("மகளின் சீருடை மாலைக்குப் பின் வெளியே இருந்தது. அது அவளைப் பார்த்து கை அசைத்தது", "பாட்டி சொன்னாள்: சூரியன் மறைந்தபின் துணிகளை வெளியே விடாதே."),
 "te": ("కూతురి యూనిఫాం సాయంత్రం బయటే ఉండిపోయింది. అది ఆమెకు చేయి ఊపింది", "నానమ్మ చెప్పేది: సూర్యాస్తమయం తర్వాత బట్టలు బయట ఉంచకు."),
 "bn": ("মেয়ের ইউনিফর্ম সন্ধ্যার পরও বাইরে ছিল। সেটা ওর দিকে হাত নাড়ল", "ঠাকুমা বলতেন: সন্ধ্যার পর কাপড় বাইরে রাখবে না।"),
 "mr": ("लेकीचा गणवेश संध्याकाळनंतर बाहेर राहिला. त्याने तिला हात हलवला", "आजी म्हणायची: सूर्यास्तानंतर कपडे बाहेर ठेवू नकोस."),
 "ur": ("بیٹی کی یونیفارم شام کے بعد باہر رہ گئی۔ اس نے بیٹی کو ہاتھ ہلایا", "دادی کہتی تھیں: غروب کے بعد کپڑے باہر مت چھوڑنا۔"),
 "fil": ("Naiwan sa Labas ang Uniporme ng Anak Ko Paglubog ng Araw. Kumaway Ito sa Kanya", "Sabi ni Lola: huwag mag-iwan ng damit sa labas pagkatapos lumubog ang araw."),
 "id": ("Seragam Putriku Tertinggal di Luar Saat Senja. Seragam Itu Melambai padanya", "Kata Nenek: jangan tinggalkan pakaian di luar setelah matahari terbenam."),
 "ms": ("Uniform Anakku Tertinggal di Luar Waktu Senja. Ia Melambai Kepadanya", "Kata Nenek: jangan tinggalkan pakaian di luar selepas matahari terbenam."),
 "my": ("သမီးရဲ့ကျောင်းဝတ်စုံ နေဝင်ချိန်မှာ အပြင်ကျန်ခဲ့တယ်။ သူ့ကို လက်ပြတယ်", "အဖွားပြောတယ်: နေဝင်ပြီးရင် အဝတ်တွေ အပြင်မထားနဲ့။"),
 "th": ("ลืมชุดนักเรียนลูกไว้นอกบ้านตอนค่ำ มันโบกมือให้ลูก", "คุณยายบอกว่า อย่าทิ้งเสื้อผ้าไว้นอกบ้านหลังพระอาทิตย์ตก"),
 "vi": ("Tôi Quên Đồng Phục Của Con Ngoài Trời Lúc Hoàng Hôn. Nó Vẫy Tay Với Con", "Bà dặn: đừng để quần áo bên ngoài sau khi mặt trời lặn."),
 "es": ("Olvidé el Uniforme de Mi Hija Afuera al Atardecer. Le Hizo Señas", "La abuela decía: nunca dejes ropa afuera después del atardecer."),
 "pt": ("Esqueci o Uniforme da Minha Filha Lá Fora ao Pôr do Sol. Ele Acenou Para Ela", "A avó dizia: nunca deixe roupas do lado de fora depois do pôr do sol."),
 "fr": ("J'ai Oublié l'Uniforme de Ma Fille Dehors au Coucher du Soleil. Il Lui a Fait Signe", "Grand-mère disait: ne laisse jamais de linge dehors après le coucher du soleil."),
 "de": ("Ich Ließ die Uniform Meiner Tochter nach Sonnenuntergang Draußen. Sie Winkte Ihr", "Oma sagte: Lass nach Sonnenuntergang niemals Wäsche draußen."),
 "it": ("Ho Dimenticato la Divisa di Mia Figlia Fuori al Tramonto. Le Ha Fatto Cenno", "La nonna diceva: non lasciare mai i vestiti fuori dopo il tramonto."),
 "nl": ("Ik Liet het Uniform van Mijn Dochter Buiten Hangen na Zonsondergang. Het Zwaaide", "Oma zei: laat na zonsondergang nooit kleren buiten hangen."),
 "sv": ("Jag Glömde Min Dotters Uniform Ute vid Solnedgången. Den Vinkade till Henne", "Farmor sa: lämna aldrig kläder ute efter solnedgången."),
 "pl": ("Zostawiłam Mundurek Córki na Dworze po Zachodzie Słońca. Pomachał do Niej", "Babcia mówiła: nigdy nie zostawiaj ubrań na dworze po zachodzie słońca."),
 "ru": ("Я Забыла Форму Дочери на Улице на Закате. Она Помахала Ей", "Бабушка говорила: никогда не оставляй одежду на улице после заката."),
 "tr": ("Kızımın Üniformasını Gün Batımında Dışarıda Unuttum. Ona El Salladı", "Babaanne derdi: gün battıktan sonra çamaşırı asla dışarıda bırakma."),
 "ar": ("نسيت زي ابنتي في الخارج عند الغروب. لوّح لها", "كانت الجدة تقول: لا تترك الملابس في الخارج بعد الغروب."),
 "ja": ("日没後に娘の制服を外に出しっぱなしにした。制服は娘に手を振った", "祖母は言った。日が沈んだら洗濯物を外に出してはいけない。"),
 "ko": ("해 질 녘 딸의 교복을 밖에 두었다. 교복이 딸에게 손을 흔들었다", "할머니는 말했다. 해가 진 뒤엔 빨래를 밖에 두지 말라고."),
 "zh-CN": ("日落后我把女儿的校服忘在外面。它向她招手", "奶奶说过：日落后永远不要把衣服留在外面。")
}

day.ep("uniform", "rules",
   "[whispering] Dadi's rule: never leave clothes outside after sunset. [quietly] Meera forgot Pihu's uniform. Kaali hissed at the balcony. "
   "[long pause] The uniform was standing up, arms waving. [whispering] Half asleep, Pihu waved back. "
   "Subscribe... and never leave clothes outside after sunset.",
   [clip(),
    clip("meera-0.1", file="clip2.mp4"),
    clip("standing-0.2", file="clip3.mp4"),
    clip("pihu-0.2", file="clip4.mp4"),
    title3("pihu-0.3", "PIHU", "WAVED", "BACK.", "Would you wave back?", ("pihu", 0.4))],
   [("sting", "dadis", 0), ("heartbeat", "kaali", 0), ("sting", "standing", 0), ("sting", "waved", 0)],
   ["standing"], ["waved"],
   {"scene": 0, "lines": ["CLOTHES OUTSIDE", "AFTER SUNSET"], "sub": "dadi's one rule"},
   "I Forgot My Daughter's Uniform Outside at Sunset. It Waved at Her.",
   "Dadi's rule: never leave clothes outside after sunset. Meera forgot Pihu's uniform. Kaali hissed at the balcony.",
   "Would you wave back?",
   clips=[{"ai": "A small school uniform shirt hanging on a balcony clothesline at dusk, Kaali the black cat with amber eyes and red collar hissing at it from the doorway, teal and amber light", "key": True,
           "motion": "the uniform sleeves sway though there is no wind and Kaali's fur rises", "move": "dolly-in", "fallback": "clothesline balcony dusk"},
          {"ai": "Meera in blue scrubs and grey cardigan standing in a dark living room, looking toward a balcony door, warm lamp behind her", "motion": "Meera slowly turns toward the balcony door", "move": "pan-right", "fallback": "dark living room night"},
          {"ai": "The shape of a small school uniform standing upright on a dark balcony, hollow and shadowy, no face, moonlight", "motion": "the uniform's arms rise and wave slowly", "move": "rise", "fallback": "dark balcony night"},
          {"ai": "Pihu in a yellow star nightdress half asleep in bed holding her pink rabbit, raising one small hand toward a dark window, cool blue light", "key": True,
           "motion": "Pihu's small hand lifts and waves slowly toward the window", "move": "dolly-in", "fallback": "child bedroom night"}],
   look="2d", kind="rules", share="the friend who still hangs clothes out at night",
   langs={k: {"title": t, "hook": h} for k, (t, h) in LANGS.items()})

day.save()
