import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

LANGS = {
 "hi": ("बिल्ली मेरी गोद में थी। उसकी घंटी बेटी के दरवाज़े पर बजी", "दादी कहती थीं: रात में घंटी के पीछे मत जाना।"),
 "ta": ("பூனை என் மடியில் இருந்தது. அதன் மணி மகள் கதவருகே ஒலித்தது", "பாட்டி சொன்னாள்: இரவில் மணியைப் பின்தொடராதே."),
 "te": ("పిల్లి నా చేతుల్లో ఉంది. దాని గంట కూతురి తలుపు దగ్గర మోగింది", "నాన్నమ్మ చెప్పింది: రాత్రి గంట వెంట వెళ్లకు."),
 "bn": ("বিড়াল আমার কোলে ছিল। তার ঘণ্টা মেয়ের দরজায় বাজল", "ঠাকুমা বলতেন: রাতে ঘণ্টার পিছু নিও না।"),
 "mr": ("मांजर माझ्या मिठीत होती. तिची घंटा मुलीच्या दारापाशी वाजली", "आजी म्हणायची: रात्री घंटेमागे जाऊ नको."),
 "ur": ("بلی میری گود میں تھی۔ اس کی گھنٹی بیٹی کے دروازے پر بجی", "دادی کہتی تھیں: رات کو گھنٹی کے پیچھے مت جانا۔"),
 "fil": ("Nasa Bisig Ko ang Pusa. Tumunog ang Kuliling Niya sa Pinto ng Anak Ko", "Sabi ni Lola: huwag susundan ang kuliling sa gabi."),
 "id": ("Kucingku di Pelukanku. Lonceng Itu Berbunyi di Pintu Putriku", "Kata Nenek: jangan ikuti bunyi lonceng di malam hari."),
 "ms": ("Kucingku Dalam Pelukan. Loncengnya Berbunyi di Pintu Anakku", "Kata Nenek: jangan ikut bunyi loceng pada waktu malam."),
 "my": ("ကြောင်က ကျွန်မလက်ထဲမှာ။ သူ့ခေါင်းလောင်းက သမီးတံခါးနားမှာ မြည်တယ်", "အဖွားပြောတယ်၊ ညမှာ ခေါင်းလောင်းသံနောက် မလိုက်ရ။"),
 "th": ("แมวอยู่ในอ้อมแขนฉัน แต่กระดิ่งของมันดังที่ประตูลูกสาว", "คุณยายบอกว่า อย่าตามเสียงกระดิ่งตอนกลางคืน"),
 "vi": ("Mèo Nằm Trong Tay Tôi. Chuông Của Nó Reo Ở Cửa Phòng Con Gái", "Bà dặn: ban đêm đừng đi theo tiếng chuông."),
 "es": ("Mi Gata Estaba en Mis Brazos. Su Cascabel Sonó en la Puerta de Mi Hija", "La abuela decía: nunca sigas un cascabel de noche."),
 "pt": ("Minha Gata Estava no Meu Colo. O Guizo Dela Tocou na Porta da Minha Filha", "A vovó dizia: nunca siga um guizo à noite."),
 "fr": ("Ma Chatte Était dans Mes Bras. Son Grelot a Sonné à la Porte de Ma Fille", "Grand-mère disait : ne suis jamais une clochette la nuit."),
 "de": ("Meine Katze Lag in Meinen Armen. Ihr Glöckchen Läutete an der Tür Meiner Tochter", "Oma sagte: Folge nachts nie einem Glöckchen."),
 "it": ("La Mia Gatta Era tra le Mie Braccia. Il Suo Campanello Suonò alla Porta di Mia Figlia", "La nonna diceva: di notte non seguire mai un campanello."),
 "nl": ("Mijn Kat Lag in Mijn Armen. Haar Belletje Rinkelde bij de Deur van Mijn Dochter", "Oma zei: volg 's nachts nooit een belletje."),
 "sv": ("Min Katt Låg i Mina Armar. Hennes Bjällra Ringde vid Min Dotters Dörr", "Mormor sa: följ aldrig en klocka på natten."),
 "pl": ("Kotka Była w Moich Ramionach. Jej Dzwonek Zadzwonił Pod Drzwiami Córki", "Babcia mówiła: nigdy nie idź za dzwonkiem w nocy."),
 "ru": ("Кошка была у меня на руках. Её колокольчик звякнул у двери дочери", "Бабушка говорила: ночью не иди на звон колокольчика."),
 "tr": ("Kedim Kucağımdaydı. Çanı Kızımın Kapısında Çaldı", "Babaanne derdi ki: geceleri asla bir çan sesini takip etme."),
 "ar": ("كانت قطتي بين ذراعي. رنّ جرسها عند باب ابنتي", "قالت جدتي: لا تتبع صوت الجرس ليلاً."),
 "ja": ("猫は私の腕の中にいた。その鈴は娘の部屋の前で鳴った", "祖母は言った。夜に鈴の音を追ってはいけない、と。"),
 "ko": ("고양이는 내 품에 있었다. 그 방울이 딸의 방문 앞에서 울렸다", "할머니는 말했다. 밤에 방울 소리를 따라가지 마라."),
 "zh-CN": ("猫在我怀里，它的铃铛却在女儿门口响了", "奶奶说过：夜里千万别跟着铃声走。"),
}

day.ep("follow-bell", "rules",
   "[whispering] Dadi's rule: never follow a bell at night. [quietly] Meera held Kaali, purring in her arms. "
   "Then Kaali's bell rang outside Pihu's door. [long pause] Kaali dug her claws in. "
   "Pihu whispered: \"Mama, she's here again.\" [whispering] Subscribe... before you follow the bell.",
   [clip(),
    clip("purring-0.2", file="clip2.mp4"),
    clip("rang-0.2", file="clip3.mp4"),
    clip("whispered-0.3", file="clip4.mp4"),
    title3("again-0.1", "SHE'S HERE", "AGAIN.", "", "Would you open the door?", ("again", 0.5))],
   [("sting", "dadis", 0), ("heartbeat", "purring", 0), ("sting", "rang", 0), ("sting", "whispered", 0)],
   ["rang"], ["rang", "whispered"],
   {"scene": 0, "lines": ["NEVER FOLLOW", "A BELL AT NIGHT"], "sub": "Kaali is in my arms"},
   "My Cat Was in My Arms. Her Bell Rang at My Daughter's Door.",
   "Dadi's rule: never follow a bell at night. Meera held Kaali in her arms. Then Kaali's bell rang outside Pihu's door.",
   "Would you open the door?",
   clips=[{"ai": "A dark hallway at night with Pihu's bedroom door slightly ajar, a thin line of amber light under it, a small brass cat bell lying on the floor, teal shadows", "key": True,
           "motion": "the small bell on the floor trembles and the door opens a few centimetres", "move": "dolly-in", "fallback": "dark hallway door"},
          {"ai": "Meera in blue scrubs and grey cardigan sitting on a sofa in a dim living room, holding Kaali the black cat who purrs in her arms, warm amber lamp", "motion": "Meera strokes Kaali slowly, Kaali's amber eyes slowly turn toward the hallway", "move": "pan-left", "fallback": "woman cat sofa night"},
          {"ai": "Close-up of Kaali the black cat with a red collar and tiny bell, claws digging into Meera's grey cardigan sleeve, ears flat, teal light", "motion": "Kaali's claws dig in and her ears flatten as she stares at the dark hallway", "move": "dolly-out", "fallback": "black cat eyes dark"},
          {"ai": "Pihu in her yellow star nightdress sitting up in bed hugging her pink rabbit, a tall thin shadowy woman silhouette standing just inside the doorway behind the door, a bell ringing near her hand, teal and amber light", "key": True,
           "motion": "Pihu slowly turns her face toward the doorway as the tall shadow leans in from behind the door", "move": "rise", "fallback": "dark figure bedroom door"}],
   look="2d", kind="rules", share="the friend who sleeps with a bell on the door",
   langs={k: {"title": t, "hook": h} for k, (t, h) in LANGS.items()})

day.save()
