import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

LANGS = {
 "hi": ("बेबी मॉनिटर ने दो बार गुडनाइट कहा। बेटी मेरे पास थी", "दादी कहती थीं: दो बार गुडनाइट कभी मत कहना।"),
 "ta": ("பேபி மானிட்டர் இரண்டு முறை குட்நைட் சொன்னது. மகள் என் அருகில்", "பாட்டி சொன்னார்: இரண்டு முறை குட்நைட் சொல்லாதே."),
 "te": ("బేబీ మానిటర్ రెండుసార్లు గుడ్‌నైట్ చెప్పింది. కూతురు నా పక్కనే", "అమ్మమ్మ చెప్పింది: రెండుసార్లు గుడ్‌నైట్ చెప్పకు."),
 "bn": ("বেবি মনিটর দুবার গুডনাইট বলল। মেয়ে আমার পাশেই ছিল", "ঠাকুমা বলতেন: দুবার গুডনাইট বলো না।"),
 "mr": ("बेबी मॉनिटरने दोनदा गुडनाइट म्हटले. मुलगी शेजारीच होती", "आजी म्हणायची: दोनदा गुडनाइट म्हणू नकोस."),
 "ur": ("بے بی مانیٹر نے دو بار شب بخیر کہا۔ بیٹی میرے پاس تھی", "دادی کہتی تھیں: دو بار شب بخیر کبھی مت کہنا۔"),
 "fil": ("Dalawang Beses Nag-Goodnight ang Baby Monitor. Katabi Ko ang Anak Ko", "Sabi ni Lola: huwag magsabi ng goodnight nang dalawang beses."),
 "id": ("Baby Monitor Bilang Selamat Malam Dua Kali. Putriku di Sampingku", "Kata nenek: jangan ucapkan selamat malam dua kali."),
 "ms": ("Monitor Bayi Kata Selamat Malam Dua Kali. Anak Saya di Sebelah", "Nenek pesan: jangan ucap selamat malam dua kali."),
 "my": ("ကလေးမော်နီတာက နှစ်ကြိမ် ညဘက်ကောင်းပါစေ ပြောတယ်။ သမီးက ကပ်လျက်", "အဘွားပြောခဲ့တယ်: နှစ်ကြိမ် မပြောနဲ့။"),
 "th": ("จอดูเด็กบอกราตรีสวัสดิ์สองครั้ง ลูกสาวนอนข้างฉัน", "คุณยายเตือน: อย่าพูดราตรีสวัสดิ์สองครั้ง"),
 "vi": ("Màn Hình Em Bé Chúc Ngủ Ngon Hai Lần. Con Gái Nằm Cạnh Tôi", "Bà dặn: đừng bao giờ chúc ngủ ngon hai lần."),
 "es": ("El Monitor de Bebé Dijo Buenas Noches Dos Veces. Mi Hija Estaba Conmigo", "La abuela decía: nunca digas buenas noches dos veces."),
 "pt": ("O Monitor de Bebê Disse Boa Noite Duas Vezes. Minha Filha Estava Comigo", "A avó avisava: nunca diga boa noite duas vezes."),
 "fr": ("Le Babyphone a Dit Bonne Nuit Deux Fois. Ma Fille Était Près de Moi", "Grand-mère disait: ne dis jamais bonne nuit deux fois."),
 "de": ("Das Babyphone Sagte Zweimal Gute Nacht. Meine Tochter Lag Neben Mir", "Oma warnte: Sag niemals zweimal Gute Nacht."),
 "it": ("Il Baby Monitor Ha Detto Buonanotte Due Volte. Mia Figlia Era con Me", "La nonna avvertiva: non dire mai buonanotte due volte."),
 "nl": ("De Babyfoon Zei Twee Keer Welterusten. Mijn Dochter Lag Naast Me", "Oma waarschuwde: zeg nooit twee keer welterusten."),
 "sv": ("Babyvakten Sa God Natt Två Gånger. Min Dotter Låg Bredvid Mig", "Mormor varnade: säg aldrig god natt två gånger."),
 "pl": ("Elektroniczna Niania Dwa Razy Powiedziała Dobranoc. Córka Leżała Obok", "Babcia ostrzegała: nigdy nie mów dobranoc dwa razy."),
 "ru": ("Радионяня Дважды Сказала Спокойной Ночи. Дочь Лежала Рядом", "Бабушка предупреждала: никогда не говори спокойной ночи дважды."),
 "tr": ("Bebek Telsizi İki Kez İyi Geceler Dedi. Kızım Yanımdaydı", "Babaanne uyarırdı: asla iki kez iyi geceler deme."),
 "ar": ("جهاز مراقبة الطفل قال تصبحين على خير مرتين. ابنتي كانت بجانبي", "حذّرت الجدة: لا تقولي تصبحين على خير مرتين."),
 "ja": ("ベビーモニターが2回おやすみと言った。娘は隣にいた", "祖母は言った。おやすみを2回言ってはいけない。"),
 "ko": ("베이비 모니터가 잘 자를 두 번 말했다. 딸은 내 옆에 있었다", "할머니는 말했다. 잘 자를 두 번 말하지 마."),
 "zh-CN": ("婴儿监视器说了两次晚安。女儿就睡在我身边", "奶奶警告过：千万别说两次晚安。"),
}

day.ep("goodnight-twice", "found-message",
   "[whispering] Never say goodnight twice, Dadi warned. [quietly] Meera's baby monitor said it. Goodnight, Mama. Twice. "
   "[long pause] Pihu slept beside her. The monitor whispered, Mama, I'm in the closet. "
   "[whispering] Subscribe... and never say goodnight twice.",
   [clip(),
    clip("meeras-0.1", file="clip2.mp4"),
    clip("pihu-0.1", file="clip3.mp4"),
    clip("closet-0.9", file="clip4.mp4"),
    title3("subscribe-0.5", "I'M IN THE", "CLOSET,", "MAMA.", "Open it or run?", ("subscribe", 0.4))],
   [("sting", "never", 0), ("heartbeat", "twice", 0), ("sting", "pihu", 0), ("sting", "closet", 0)],
   ["twice"], ["closet"],
   {"scene": 0, "lines": ["NEVER SAY", "GOODNIGHT TWICE"], "sub": "the monitor just did"},
   "The Baby Monitor Said Goodnight Twice. My Daughter Was Beside Me.",
   "Never say goodnight twice, Dadi warned. The monitor did. Pihu was asleep beside Meera.",
   "Open it or run?",
   clips=[{"ai": "A glowing baby monitor on a dark nightstand, its small screen showing a dim child's room with a closet door slightly ajar, soft green light, close-up", "key": True,
           "motion": "the monitor screen flickers and the closet door in it opens a few centimetres", "move": "dolly-in", "fallback": "baby monitor night"},
          {"ai": "Meera in blue scrubs and grey cardigan sitting on the edge of a bed in a dark bedroom, holding the baby monitor close to her face, amber lamp light", "motion": "Meera slowly lifts the monitor toward her ear, frozen", "move": "pan-left", "fallback": "woman bedroom night"},
          {"ai": "Pihu in her yellow star nightdress fast asleep in bed beside Meera, hugging her pink rabbit, Kaali the black cat staring rigidly at the closet, teal moonlight", "motion": "Kaali's ears turn toward the closet while Pihu sleeps", "move": "dolly-in", "fallback": "child sleeping dark room"},
          {"ai": "A closet door in a dark child's bedroom, open a crack, two small pale eyes glinting in the black gap, faint teal light, the baby monitor glowing on the floor in front", "key": True,
           "motion": "the closet door creaks open a little wider as the eyes glint", "move": "rise", "fallback": "dark closet door"}],
   look="2d", kind="found-message", share="the friend who sleeps with a baby monitor on",
   langs={k: {"title": t, "hook": h} for k, (t, h) in LANGS.items()})

day.save()
