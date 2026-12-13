import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

LANGS = {
 "hi": ("बेटी मेरे पास थी। उसके कमरे से लोरी गूंज रही थी", "दादी कहती थीं: लोरी के साथ कभी गुनगुनाना मत।"),
 "ta": ("மகள் என் அருகில் இருந்தாள். அவள் அறையிலிருந்து தாலாட்டு கேட்டது", "பாட்டி சொன்னாள்: தாலாட்டுடன் சேர்ந்து முணுமுணுக்காதே."),
 "te": ("కూతురు నా పక్కనే ఉంది. ఆమె గది నుంచి జోల పాట వినిపించింది", "నానమ్మ చెప్పేది: జోల పాటతో కలిసి హమ్ చేయకు."),
 "bn": ("মেয়ে আমার পাশেই ছিল। ওর ঘর থেকে ঘুমপাড়ানি গান ভেসে এল", "ঠাকুমা বলতেন: ঘুমপাড়ানি গানের সঙ্গে কখনো গুনগুন করবে না।"),
 "mr": ("लेक माझ्या शेजारीच होती. तिच्या खोलीतून अंगाईचा आवाज आला", "आजी म्हणायची: अंगाईसोबत कधीच गुणगुणू नकोस."),
 "ur": ("بیٹی میرے پاس تھی۔ اس کے کمرے سے لوری گونجی", "دادی کہتی تھیں: لوری کے ساتھ کبھی گنگنانا مت۔"),
 "fil": ("Katabi Ko ang Anak Ko. May Humuni ng Oyayi sa Kuwarto Niya", "Sabi ni Lola: huwag kang sasabay sa oyayi."),
 "id": ("Putriku di Sampingku. Lagu Pengantar Tidur Terdengar dari Kamarnya", "Kata Nenek: jangan pernah ikut bersenandung pada lagu nina bobo."),
 "ms": ("Anakku di Sebelahku. Lagu Dodoi Berbunyi dari Biliknya", "Kata Nenek: jangan sekali-kali menyanyi bersama lagu dodoi."),
 "my": ("သမီးက ကျွန်မဘေးမှာ။ သူ့အခန်းထဲက သီချင်းသံ ထွက်လာတယ်", "အဖွားပြောတယ်: ကလေးအိပ်ရာသီချင်းနဲ့ အတူ မညည်းနဲ့။"),
 "th": ("ลูกสาวอยู่ข้างฉัน แต่เพลงกล่อมนอนดังจากห้องเธอ", "คุณยายบอกว่า อย่าฮัมตามเพลงกล่อมนอนเด็ดขาด"),
 "vi": ("Con Gái Ở Ngay Cạnh Tôi. Tiếng Ru Vang Lên Từ Phòng Con", "Bà dặn: đừng bao giờ ngân nga theo bài ru."),
 "es": ("Mi Hija Estaba a Mi Lado. Una Nana Sonó en Su Cuarto", "La abuela decía: nunca tararees con una nana."),
 "pt": ("Minha Filha Estava Ao Meu Lado. Uma Canção de Ninar Tocou no Quarto Dela", "A avó dizia: nunca cantarole junto com uma canção de ninar."),
 "fr": ("Ma Fille Était à Côté de Moi. Une Berceuse Venait de Sa Chambre", "Grand-mère disait: ne fredonne jamais avec une berceuse."),
 "de": ("Meine Tochter Saß Neben Mir. Aus Ihrem Zimmer Kam ein Schlaflied", "Oma sagte: Summe niemals bei einem Schlaflied mit."),
 "it": ("Mia Figlia Era Accanto a Me. Una Ninna Nanna Veniva dalla Sua Stanza", "La nonna diceva: non canticchiare mai con una ninna nanna."),
 "nl": ("Mijn Dochter Zat Naast Me. Uit Haar Kamer Klonk een Slaapliedje", "Oma zei: zoem nooit mee met een slaapliedje."),
 "sv": ("Min Dotter Satt Bredvid Mig. En Vaggvisa Hördes från Hennes Rum", "Farmor sa: nynna aldrig med i en vaggvisa."),
 "pl": ("Córka Była Obok Mnie. Z Jej Pokoju Dobiegała Kołysanka", "Babcia mówiła: nigdy nie nuć razem z kołysanką."),
 "ru": ("Дочь Была Рядом со Мной. Из Её Комнаты Звучала Колыбельная", "Бабушка говорила: никогда не подпевай колыбельной."),
 "tr": ("Kızım Yanımdaydı. Odasından Bir Ninni Geldi", "Babaanne derdi: ninniye asla eşlik etme."),
 "ar": ("ابنتي كانت بجانبي. وهدهدة تصدح من غرفتها", "كانت الجدة تقول: لا تدندن أبدًا مع الهدهدة."),
 "ja": ("娘は隣にいた。なのに娘の部屋から子守唄が聞こえた", "祖母は言った。子守唄に合わせて決してハミングしてはいけない。"),
 "ko": ("딸은 내 옆에 있었다. 딸의 방에서 자장가가 들렸다", "할머니는 말했다. 자장가를 절대 따라 흥얼거리지 말라고."),
 "zh-CN": ("女儿就在我身边。她的房间里却传来摇篮曲", "奶奶说过：永远不要跟着摇篮曲哼唱。"),
}

day.ep("lullaby", "local-legend",
   "[whispering] Dadi's rule: never hum back to a lullaby. [quietly] Meera heard one inside Pihu's room. Pihu was beside her. "
   "[long pause] Meera realised she was humming along. The lullaby stopped. [whispering] The door whispered: \"Louder, Mama.\" "
   "Subscribe... and never hum back.",
   [clip(),
    clip("meera-0.1", file="clip2.mp4"),
    clip("realised-0.2", file="clip3.mp4"),
    clip("stopped-0.2", file="clip4.mp4"),
    title3("louder-0.3", "\"LOUDER,", "MAMA.\"", "", "Would you hum along?", ("louder", 0.4))],
   [("sting", "dadis", 0), ("heartbeat", "pihus", 0), ("sting", "humming", 0), ("sting", "louder", 0)],
   ["stopped"], ["louder"],
   {"scene": 0, "lines": ["NEVER HUM BACK", "TO A LULLABY"], "sub": "dadi's one rule"},
   "My Daughter Was Beside Me. A Lullaby Hummed From Her Room.",
   "Dadi's rule: never hum back to a lullaby. Meera heard one inside Pihu's room. Pihu was beside her.",
   "Would you hum along?",
   clips=[{"ai": "Kaali the black cat with amber eyes and red collar frozen in a dark hallway, staring at a child's bedroom door with a faint amber glow under it, teal shadows", "key": True,
           "motion": "Kaali's ears turn toward the door and her fur slowly rises, her bell trembling", "move": "dolly-in", "fallback": "dark hallway door"},
          {"ai": "Meera in blue scrubs and grey cardigan sitting on the sofa at night beside Pihu in a yellow star nightdress holding a pink rabbit, both listening, warm lamp light", "motion": "Meera and Pihu slowly turn their heads toward the hallway", "move": "pan-right", "fallback": "dark living room night"},
          {"ai": "Close-up of Meera's face in blue light, eyes wide, lips slightly parted as if humming, Pihu small beside her looking up", "motion": "Meera's lips keep moving and her eyes slowly fill with fear", "move": "dolly-in", "fallback": "woman face dark"},
          {"ai": "A child's bedroom door ajar in a dark hallway, a pink music box glowing on the floor inside, a tall thin shadow behind the door, Meera from behind in the corridor, teal and amber light", "key": True,
           "motion": "the door opens a few centimetres and the tall shadow behind it leans toward the gap", "move": "rise", "fallback": "dark door shadow"}],
   look="2d", kind="local-legend", share="the friend who hums when they're scared",
   langs={k: {"title": t, "hook": h} for k, (t, h) in LANGS.items()})

day.save()
