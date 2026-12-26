import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

LANGS = {
 "hi": ("कैमरे में बेटी घर पर सो रही थी। वह कमरा 9 से चीखी", "कमरा 9 से पिहू चीखी, पर मीरा के फोन में वह सो रही थी।"),
 "ta": ("கேமராவில் மகள் வீட்டில் தூங்கினாள். அறை 9-ல் இருந்து அலறினாள்", "அறை 9-ல் இருந்து பிஹு அலறினாள், ஆனால் போனில் அவள் தூங்கினாள்."),
 "te": ("కెమెరాలో కూతురు ఇంట్లో నిద్రపోతోంది. గది 9 నుంచి అరిచింది", "గది 9 నుంచి పిహు అరిచింది, కానీ ఫోన్‌లో ఆమె నిద్రపోతోంది."),
 "bn": ("ক্যামেরায় মেয়ে বাড়িতে ঘুমাচ্ছিল। ৯ নম্বর ঘর থেকে সে চিৎকার করল", "৯ নম্বর ঘর থেকে পিহু চিৎকার করল, কিন্তু ফোনে সে ঘুমাচ্ছিল।"),
 "mr": ("कॅमेऱ्यात मुलगी घरी झोपली होती. खोली ९ मधून ती ओरडली", "खोली ९ मधून पिहू ओरडली, पण फोनमध्ये ती झोपली होती."),
 "ur": ("کیمرے میں بیٹی گھر پر سو رہی تھی۔ وہ کمرہ 9 سے چیخی", "کمرہ 9 سے پیہو چیخی، مگر فون میں وہ سو رہی تھی۔"),
 "fil": ("Tulog ang Anak Ko sa Camera. Sumigaw Siya Mula sa Room 9", "Sumigaw si Pihu mula sa Room 9, pero tulog siya sa camera ni Meera."),
 "id": ("Kamera Menunjukkan Putriku Tidur di Rumah. Dia Menjerit dari Kamar 9", "Pihu menjerit dari Kamar 9, tapi di kamera ponsel Meera dia tidur."),
 "ms": ("Kamera Tunjuk Anak Saya Tidur di Rumah. Dia Menjerit dari Bilik 9", "Pihu menjerit dari Bilik 9, tetapi di kamera telefon Meera dia tidur."),
 "my": ("ကင်မရာမှာ သမီးအိမ်မှာအိပ်နေတယ်။ အခန်း ၉ ကနေ အော်တယ်", "အခန်း ၉ ထဲက ပီဟူအော်ပေမဲ့ ဖုန်းထဲမှာ သူအိပ်နေတယ်။"),
 "th": ("กล้องเห็นลูกสาวหลับที่บ้าน แต่เธอกรีดร้องจากห้อง 9", "ปีหูกรีดร้องจากห้อง 9 แต่ในกล้องมือถือของมีรา เธอหลับอยู่"),
 "vi": ("Camera Cho Thấy Con Gái Ngủ Ở Nhà. Con Hét Từ Phòng 9", "Pihu hét từ phòng 9, nhưng trên camera của Meera con bé đang ngủ."),
 "es": ("La Cámara Mostraba a Mi Hija Dormida en Casa. Gritó desde la Sala 9", "Pihu gritó desde la sala 9, pero en la cámara de Meera dormía en casa."),
 "pt": ("A Câmera Mostrava Minha Filha Dormindo em Casa. Ela Gritou do Quarto 9", "Pihu gritou do quarto 9, mas na câmera de Meera ela dormia em casa."),
 "fr": ("La Caméra Montrait Ma Fille Endormie. Elle a Hurlé de la Chambre 9", "Pihu a hurlé depuis la chambre 9, mais sur la caméra de Meera elle dormait."),
 "de": ("Die Kamera Zeigte Meine Tochter Schlafend. Sie Schrie aus Zimmer 9", "Pihu schrie aus Zimmer 9, doch auf Meeras Kamera schlief sie zu Hause."),
 "it": ("La Telecamera Mostrava Mia Figlia che Dormiva. Ha Urlato dalla Stanza 9", "Pihu ha urlato dalla stanza 9, ma sulla telecamera di Meera dormiva a casa."),
 "nl": ("De Camera Toonde Mijn Dochter Slapend. Ze Schreeuwde uit Kamer 9", "Pihu schreeuwde uit kamer 9, maar op Meera's camera sliep ze thuis."),
 "sv": ("Kameran Visade Min Dotter Sovande. Hon Skrek från Rum 9", "Pihu skrek från rum 9, men på Meeras kamera sov hon hemma."),
 "pl": ("Kamera Pokazywała Śpiącą Córkę w Domu. Krzyczała z Sali 9", "Pihu krzyczała z sali 9, ale na kamerze Meery spała w domu."),
 "ru": ("Камера Показывала Спящую Дочь Дома. Она Кричала из Палаты 9", "Пиху кричала из палаты 9, но на камере Миры она спала дома."),
 "tr": ("Kamera Kızımın Evde Uyuduğunu Gösterdi. 9. Odadan Çığlık Attı", "Pihu 9. odadan çığlık attı ama Meera'nın kamerasında evde uyuyordu."),
 "ar": ("أظهرت الكاميرا ابنتي نائمة في البيت. صرخت من الغرفة 9", "صرخت بيهو من الغرفة 9، لكن كاميرا ميرا أظهرتها نائمة في البيت."),
 "ja": ("カメラでは娘は家で寝ていた。9号室から悲鳴が聞こえた", "9号室からピフの悲鳴。でもミーラのカメラでは家で寝ていた。"),
 "ko": ("카메라 속 딸은 집에서 자고 있었다. 9호실에서 비명이 들렸다", "9호실에서 피후가 비명을 질렀지만, 미라의 카메라 속 그녀는 자고 있었다."),
 "zh-CN": ("监控里女儿在家熟睡。她却在9号房尖叫", "皮胡在9号房尖叫，但米拉的监控里她正在家睡觉。"),
}

day.ep("room-nine", "pick-one",
   "[whispering] Never open Room 9 after midnight, the nurse warned. [quietly] Pihu screamed, Mama, help, from inside. "
   "On Meera's phone camera, Pihu slept at home. [long pause] Then the camera whispered: Mama, don't open it. "
   "[whispering] Subscribe... and never open Room 9 after midnight.",
   [clip(),
    clip("screamed-0.1", file="clip2.mp4"),
    clip("slept-0.1", file="clip3.mp4"),
    clip("whispered-0.2", file="clip4.mp4"),
    title3("subscribe-0.5", "THE CAMERA", "WAS THE ONE", "WHISPERING.", "Which Pihu do you trust?", ("subscribe", 0.4))],
   [("sting", "never", 0), ("heartbeat", "screamed", 0), ("sting", "slept", 0), ("sting", "whispered", 0)],
   ["screamed"], ["whispered"],
   {"scene": 0, "lines": ["DON'T OPEN", "ROOM 9"], "sub": "my daughter screamed inside"},
   "The Camera Showed My Daughter Asleep at Home. She Screamed From Room 9.",
   "A nurse warned Meera never to open Room 9 after midnight. Then Pihu screamed from inside. Pihu was asleep at home.",
   "Which Pihu do you trust?",
   clips=[{"ai": "Meera in blue scrubs and grey cardigan standing in a dim hospital corridor before a closed door marked 9, hand hovering over the handle, teal shadows, amber light leaking under the door", "key": True,
           "motion": "Meera slowly reaches for the door handle as the light under the door flickers", "move": "dolly-in", "fallback": "hospital corridor night"},
          {"ai": "Close-up of a closed hospital door marked 9 with a faint small handprint pressed on its frosted glass from inside, dim teal corridor", "motion": "the small handprint slowly slides down the glass",
           "move": "pan-left", "fallback": "hospital door dark"},
          {"ai": "A phone in Meera's hand showing a baby-monitor style camera view of Pihu in her yellow star nightdress asleep in bed hugging her pink rabbit, Kaali the black cat beside her, glowing in a dark corridor", "motion": "Pihu on the screen breathes slowly while Kaali's ears twitch",
           "move": "dolly-in", "fallback": "phone screen dark"},
          {"ai": "Extreme close-up of a phone screen in the dark showing Pihu's sleeping face with her eyes now open staring straight into the camera, teal glow on Meera's frightened face reflected in the glass", "key": True,
           "motion": "Pihu's eyes slowly open on the screen and stare into the lens", "move": "rise", "fallback": "dark phone screen"}],
   look="2d", kind="pick-one", share="the friend who works night shifts",
   langs={k: {"title": t, "hook": h} for k, (t, h) in LANGS.items()})

day.save()
