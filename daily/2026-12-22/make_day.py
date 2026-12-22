import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

LANGS = {
 "hi": ("आधी रात चूड़ी वाला आया। बेटी के हाथ में नई चूड़ी थी", "दादी ने कहा था: आधी रात की दस्तक पर दरवाज़ा मत खोलना।"),
 "ta": ("நள்ளிரவில் வளையல் வியாபாரி வந்தான். மகள் கையில் புதிய வளையல்", "பாட்டி சொன்னார்: நள்ளிரவு தட்டலுக்கு கதவைத் திறக்காதே."),
 "te": ("అర్ధరాత్రి గాజుల వ్యాపారి వచ్చాడు. కూతురి చేతిలో కొత్త గాజు", "అమ్మమ్మ చెప్పింది: అర్ధరాత్రి తలుపు తట్టితే తెరవకు."),
 "bn": ("মাঝরাতে চুড়িওয়ালা এল। মেয়ের হাতে নতুন চুড়ি", "ঠাকুমা বলতেন: মাঝরাতের কড়া নাড়ায় সাড়া দিও না।"),
 "mr": ("मध्यरात्री बांगडीवाला आला. मुलीच्या हातात नवी बांगडी", "आजी म्हणायची: मध्यरात्रीच्या ठकठकीला दार उघडू नकोस."),
 "ur": ("آدھی رات چوڑی والا آیا۔ بیٹی کے ہاتھ میں نئی چوڑی تھی", "دادی کہتی تھیں: آدھی رات کی دستک پر دروازہ مت کھولنا۔"),
 "fil": ("May Kumatok na Tindero ng Bangle sa Hatinggabi. May Bago Nang Bangle ang Anak Ko", "Sabi ni Lola: huwag buksan ang pinto sa katok ng hatinggabi."),
 "id": ("Penjual Gelang Mengetuk Tengah Malam. Putriku Sudah Memakai Satu", "Kata nenek: jangan buka pintu saat ada ketukan tengah malam."),
 "ms": ("Penjual Gelang Mengetuk Tengah Malam. Anak Saya Sudah Pakai Satu", "Nenek pesan: jangan buka pintu bila ada ketukan tengah malam."),
 "my": ("သန်းခေါင်မှာ လက်ကောက်သည် ခေါက်တယ်။ သမီးလက်မှာ အသစ်ပါပြီ", "အဘွားပြောခဲ့တယ်: သန်းခေါင်ခေါက်သံကို မဖွင့်ပါနဲ့။"),
 "th": ("พ่อค้ากำไลเคาะประตูตอนเที่ยงคืน ลูกสาวใส่กำไลใหม่แล้ว", "คุณยายเตือน: อย่าเปิดประตูเมื่อมีเสียงเคาะตอนเที่ยงคืน"),
 "vi": ("Người Bán Vòng Gõ Cửa Nửa Đêm. Con Gái Tôi Đã Đeo Một Chiếc", "Bà dặn: đừng mở cửa khi có tiếng gõ nửa đêm."),
 "es": ("Un Vendedor de Pulseras Llamó a Medianoche. Mi Hija Ya Tenía Una", "La abuela decía: no abras ante un golpe de medianoche."),
 "pt": ("Um Vendedor de Pulseiras Bateu à Meia-Noite. Minha Filha Já Usava Uma", "A avó avisava: não abra para batidas à meia-noite."),
 "fr": ("Un Vendeur de Bracelets a Frappé à Minuit. Ma Fille en Portait Déjà Un", "Grand-mère disait: n'ouvre jamais à un coup de minuit."),
 "de": ("Ein Armreifverkäufer Klopfte um Mitternacht. Meine Tochter Trug Schon Einen", "Oma warnte: Öffne nie bei einem Klopfen um Mitternacht."),
 "it": ("Un Venditore di Bracciali Bussò a Mezzanotte. Mia Figlia Ne Portava Già Uno", "La nonna avvertiva: non aprire a un bussare di mezzanotte."),
 "nl": ("Een Armbandverkoper Klopte om Middernacht. Mijn Dochter Droeg Er Al Een", "Oma waarschuwde: open nooit voor middernachtelijk geklop."),
 "sv": ("En Armbandsförsäljare Knackade vid Midnatt. Min Dotter Bar Redan Ett", "Mormor varnade: öppna aldrig för knackningar vid midnatt."),
 "pl": ("Sprzedawca Bransoletek Zapukał o Północy. Moja Córka Już Jedną Miała", "Babcia ostrzegała: nie otwieraj na pukanie o północy."),
 "ru": ("Продавец Браслетов Постучал в Полночь. На Дочери Уже Был Браслет", "Бабушка предупреждала: не открывай на полуночный стук."),
 "tr": ("Bileklik Satıcısı Gece Yarısı Kapıyı Çaldı. Kızımda Zaten Biri Vardı", "Babaanne uyarırdı: gece yarısı vuran kapıyı açma."),
 "ar": ("بائع أساور طرق الباب منتصف الليل. ابنتي كانت ترتدي واحدة", "حذّرت الجدة: لا تفتحي لطرقة منتصف الليل."),
 "ja": ("真夜中に腕輪売りがノックした。娘はもう腕輪をしていた", "祖母は言った。真夜中のノックには出てはいけない。"),
 "ko": ("한밤중 팔찌 장수가 문을 두드렸다. 딸은 이미 팔찌를 끼고 있었다", "할머니는 말했다. 한밤의 노크엔 문을 열지 마."),
 "zh-CN": ("午夜手镯小贩敲门。女儿手上已经戴着一只", "奶奶警告过：午夜敲门千万别开。"),
}

day.ep("bangle-seller", "local-legend",
   "[whispering] A bangle seller knocked at midnight. [quietly] Meera remembered Dadi's warning and stayed silent. "
   "[long pause] Behind her, Pihu held a new bangle. She whispered, Dadi bought it. [whispering] Dadi died in March. "
   "Subscribe... and never answer a midnight knock.",
   [clip(),
    clip("meera-0.1", file="clip2.mp4"),
    clip("behind-0.1", file="clip3.mp4"),
    clip("march-0.8", file="clip4.mp4"),
    title3("subscribe-0.5", "DADI DIED", "IN MARCH.", "", "Open the door or run?", ("subscribe", 0.4))],
   [("sting", "bangle", 0), ("heartbeat", "meera", 0), ("sting", "pihu", 0), ("sting", "march", 0)],
   ["midnight"], ["march"],
   {"scene": 0, "lines": ["BANGLE SELLER", "AT MIDNIGHT"], "sub": "Dadi said never answer"},
   "A Bangle Seller Knocked at Midnight. My Daughter Already Wore One.",
   "A bangle seller knocked at midnight. Dadi had warned Meera never to answer. Pihu was already wearing a new bangle.",
   "Open the door or run?",
   clips=[{"ai": "A front door in a dark Indian apartment hallway, a thin shadow of a man with a cloth bundle of glass bangles visible through the frosted glass panel, teal night light, door chain on", "key": True,
           "motion": "the shadow slowly lifts a hand and knocks, the bangles jingling faintly", "move": "dolly-in", "fallback": "dark door night"},
          {"ai": "Meera in blue scrubs and grey cardigan standing frozen in a dark hallway, hand over her mouth, glancing at the door, an old framed photo of her late Dadi on the wall, amber lamp light", "motion": "Meera slowly steps back, holding her breath", "move": "pan-left", "fallback": "woman hallway night"},
          {"ai": "Pihu in her yellow star nightdress holding her pink rabbit and a single red glass bangle on her wrist, standing in a dark bedroom doorway, Kaali the black cat hissing beside her, teal moonlight", "motion": "Pihu slowly raises her wrist to show the bangle while Kaali's fur rises", "move": "dolly-in", "fallback": "child bedroom dark"},
          {"ai": "An old Indian grandmother in a white sari standing in the shadows of a dark hallway behind Pihu, face hidden in shadow, one arm full of red glass bangles, faint teal light", "key": True,
           "motion": "the grandmother's silhouette slowly steps forward and raises her bangled hand toward Pihu's shoulder", "move": "rise", "fallback": "dark figure hallway"}],
   look="2d", kind="local-legend", share="the friend who never answers a late-night knock",
   langs={k: {"title": t, "hook": h} for k, (t, h) in LANGS.items()})

day.save()
