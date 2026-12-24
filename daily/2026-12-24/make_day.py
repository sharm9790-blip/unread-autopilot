import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

LANGS = {
 "hi": ("मैंने बेटी के जूते उसके बिस्तर की ओर रखे। किसी ने पहन लिए", "दादी ने कहा था: सोते बच्चे के बिस्तर की ओर जूते मत रखना।"),
 "ta": ("மகளின் செருப்பை படுக்கை பக்கம் வைத்தேன். யாரோ அணிந்தார்கள்", "பாட்டி சொன்னார்: தூங்கும் குழந்தையின் படுக்கையை நோக்கி செருப்பை வைக்காதே."),
 "te": ("కూతురి చెప్పులు మంచం వైపు పెట్టాను. ఎవరో వేసుకున్నారు", "అమ్మమ్మ చెప్పింది: నిద్రపోయే పిల్ల మంచం వైపు చెప్పులు పెట్టకు."),
 "bn": ("মেয়ের জুতো বিছানার দিকে রাখলাম। কেউ পরে নিল", "ঠাকুমা বলতেন: ঘুমন্ত শিশুর বিছানার দিকে জুতো রেখো না।"),
 "mr": ("मुलीचे बूट तिच्या अंथरुणाकडे ठेवले. कोणीतरी घातले", "आजी म्हणाली होती: झोपलेल्या मुलाच्या अंथरुणाकडे बूट ठेवू नकोस."),
 "ur": ("میں نے بیٹی کے جوتے اس کے بستر کی طرف رکھے۔ کسی نے پہن لیے", "دادی نے کہا تھا: سوتے بچے کے بستر کی طرف جوتے مت رکھنا۔"),
 "fil": ("Itinapat Ko ang Sapatos ng Anak Ko sa Kama Niya. May Nagsuot", "Babala ni Lola: huwag itapat ang sapatos sa kama ng natutulog na bata."),
 "id": ("Kuhadapkan Sepatu Putriku ke Ranjangnya. Ada yang Memakainya", "Kata nenek: jangan hadapkan sepatu ke ranjang anak yang tidur."),
 "ms": ("Saya Hadapkan Kasut Anak ke Katilnya. Ada yang Memakainya", "Nenek pesan: jangan hadapkan kasut ke katil anak yang tidur."),
 "my": ("သမီးရဲ့ဖိနပ်ကို အိပ်ရာဘက်လှည့်ထားမိတယ်။ တစ်ယောက်ယောက်စီးသွားတယ်", "အဘွားသတိပေးခဲ့တယ်: အိပ်နေတဲ့ကလေးအိပ်ရာဘက် ဖိနပ်မလှည့်ထားနဲ့။"),
 "th": ("ฉันวางรองเท้าลูกสาวหันไปทางเตียง มีใครบางคนใส่มัน", "คุณยายเตือน: อย่าวางรองเท้าหันไปทางเตียงเด็กที่หลับอยู่"),
 "vi": ("Tôi Quay Giày Con Gái Về Phía Giường. Có Ai Đó Đã Mang Nó", "Bà dặn: đừng quay giày về phía giường đứa trẻ đang ngủ."),
 "es": ("Apunté los Zapatos de Mi Hija a Su Cama. Alguien Se los Puso", "La abuela advirtió: nunca apuntes zapatos hacia la cama de un niño dormido."),
 "pt": ("Virei os Sapatos da Minha Filha para a Cama. Alguém os Calçou", "A avó avisou: nunca vire sapatos para a cama de uma criança dormindo."),
 "fr": ("J'ai Tourné les Chaussures de Ma Fille Vers Son Lit. Quelqu'un les a Portées", "Grand-mère avait prévenu: jamais de chaussures vers le lit d'un enfant endormi."),
 "de": ("Ich Stellte die Schuhe Meiner Tochter Zum Bett. Jemand Trug Sie", "Oma warnte: Stell nie Schuhe in Richtung des Betts eines schlafenden Kindes."),
 "it": ("Ho Girato le Scarpe di Mia Figlia Verso il Letto. Qualcuno le Ha Indossate", "La nonna avvertiva: mai scarpe verso il letto di un bambino che dorme."),
 "nl": ("Ik Richtte de Schoenen van Mijn Dochter op Haar Bed. Iemand Droeg Ze", "Oma waarschuwde: richt nooit schoenen op het bed van een slapend kind."),
 "sv": ("Jag Vände Min Dotters Skor Mot Sängen. Någon Hade Dem På Sig", "Mormor varnade: rikta aldrig skor mot ett sovande barns säng."),
 "pl": ("Ustawiłem Buty Córki W Stronę Łóżka. Ktoś Je Założył", "Babcia ostrzegała: nigdy nie kieruj butów w stronę łóżka śpiącego dziecka."),
 "ru": ("Я Повернула Туфли Дочери К Кровати. Кто-то Их Надел", "Бабушка предупреждала: никогда не ставь обувь носками к кровати спящего ребёнка."),
 "tr": ("Kızımın Ayakkabılarını Yatağına Çevirdim. Birisi Giymiş", "Babaanne uyarmıştı: uyuyan çocuğun yatağına ayakkabı çevirme."),
 "ar": ("وجّهت حذاء ابنتي نحو سريرها. شخص ما لبسه", "حذّرت الجدة: لا توجّهي الحذاء نحو سرير طفل نائم."),
 "ja": ("娘の靴をベッドに向けて置いた。誰かが履いていた", "祖母は言った。寝ている子のベッドに靴を向けてはいけない。"),
 "ko": ("딸의 신발을 침대 쪽으로 놓았다. 누군가 신었다", "할머니는 경고했다. 잠든 아이의 침대 쪽으로 신발을 놓지 마."),
 "zh-CN": ("我把女儿的鞋朝向她的床。有人穿过了", "奶奶警告过：千万别把鞋朝着熟睡孩子的床。"),
}

day.ep("shoes-bed", "local-legend",
   "[whispering] Never point shoes at a sleeping child's bed, Dadi warned. [quietly] Meera forgot. At dawn, Pihu's shoes were warm. "
   "[long pause] Pihu whispered, she wore them to the window. [whispering] Muddy footprints ended at Meera's pillow. "
   "Subscribe... and never point shoes at the bed.",
   [clip(),
    clip("meera-0.1", file="clip2.mp4"),
    clip("whispered-0.1", file="clip3.mp4"),
    clip("muddy-0.1", file="clip4.mp4"),
    title3("subscribe-0.5", "SHE WALKED", "BACK TO", "HER BED.", "Move the shoes or run?", ("subscribe", 0.4))],
   [("sting", "never", 0), ("heartbeat", "meera", 0), ("sting", "whispered", 0), ("sting", "muddy", 0)],
   ["warm"], ["muddy"],
   {"scene": 0, "lines": ["SHOES AT HER", "BED? NEVER."], "sub": "the shoes were warm"},
   "I Turned My Daughter's Shoes Toward Her Bed. Something Wore Them.",
   "Dadi warned Meera never to point shoes at a sleeping child's bed. Meera forgot. At dawn, Pihu's shoes were warm.",
   "Move the shoes or run?",
   clips=[{"ai": "Pihu's small red school shoes on a dark bedroom floor pointing toward her bed, a faint warm breath of mist rising from them, teal shadows, close-up", "key": True,
           "motion": "faint mist slowly curls out of the small shoes as the laces twitch", "move": "dolly-in", "fallback": "shoes dark floor"},
          {"ai": "Meera in blue scrubs and grey cardigan in a dim bedroom doorway at dawn, kneeling to touch Pihu's shoes, worried face, grey light", "motion": "Meera slowly pulls her hand back from the shoes", "move": "pan-left", "fallback": "woman bedroom dawn"},
          {"ai": "Pihu in her yellow star nightdress sitting up in bed hugging her pink rabbit, pointing at a window, Kaali the black cat with fur on end on the blanket, dim blue light", "motion": "Pihu slowly points toward the window while Kaali's fur rises", "move": "dolly-in", "fallback": "child bedroom night"},
          {"ai": "Muddy small footprints crossing a dark bedroom floor and ending at the edge of a pillow where Meera sleeps, a tall thin shadow of a woman at the window behind, teal darkness", "key": True,
           "motion": "the tall shadow at the window slowly turns its head toward the pillow", "move": "rise", "fallback": "muddy footprints floor"}],
   look="2d", kind="local-legend", share="the friend who leaves shoes by the kid's bed",
   langs={k: {"title": t, "hook": h} for k, (t, h) in LANGS.items()})

day.save()
