import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

LANGS = {
 "hi": ("सीढ़ियों से दो बेटियों ने पुकारा। मेरी एक ही है", "दो पिहू ने सीढ़ियों से मम्मा पुकारा।"),
 "ta": ("படிக்கட்டிலிருந்து இரண்டு மகள்கள் அழைத்தனர். எனக்கு ஒருத்திதான்", "இரண்டு பிஹு படிக்கட்டிலிருந்து அம்மா என்றனர்."),
 "te": ("మెట్ల నుంచి ఇద్దరు కూతుళ్లు పిలిచారు. నాకు ఒక్కరే", "ఇద్దరు పిహులు మెట్ల నుంచి అమ్మా అని పిలిచారు."),
 "bn": ("সিঁড়ি থেকে দুই মেয়ে ডাকল। আমার একটাই", "দুই পিহু সিঁড়ি থেকে মা বলে ডাকল।"),
 "mr": ("जिन्यावरून दोन मुलींनी हाक मारली. मला एकच आहे", "दोन पिहूंनी जिन्यावरून मम्मा म्हटले."),
 "ur": ("سیڑھیوں سے دو بیٹیوں نے پکارا۔ میری ایک ہی ہے", "دو پیہو نے سیڑھیوں سے ماما پکارا۔"),
 "fil": ("Dalawang Anak ang Tumawag Mula sa Hagdan. Isa Lang ang Anak Ko", "Dalawang Pihu ang tumawag ng Mama mula sa hagdan."),
 "id": ("Dua Putri Memanggil dari Tangga. Putriku Hanya Satu", "Dua Pihu memanggil Mama dari tangga."),
 "ms": ("Dua Anak Memanggil dari Tangga. Anak Saya Hanya Satu", "Dua Pihu memanggil Mama dari tangga."),
 "my": ("လှေကားက သမီးနှစ်ယောက်ခေါ်တယ်။ ကျွန်မမှာ တစ်ယောက်ပဲရှိတယ်", "ပီဟူနှစ်ယောက်က လှေကားကနေ မားမားလို့ခေါ်တယ်။"),
 "th": ("ลูกสาวสองคนเรียกจากบันได ฉันมีลูกคนเดียว", "พิหูสองคนเรียกแม่จากบันได"),
 "vi": ("Hai Đứa Con Gái Gọi Từ Cầu Thang. Tôi Chỉ Có Một", "Hai Pihu gọi mẹ từ cầu thang."),
 "es": ("Dos Hijas Me Llamaron Desde la Escalera. Solo Tengo Una", "Dos Pihu llamaron mamá desde la escalera."),
 "pt": ("Duas Filhas Me Chamaram da Escada. Só Tenho Uma", "Duas Pihu chamaram mamãe da escada."),
 "fr": ("Deux Filles m'ont Appelée dans l'Escalier. Je n'en ai Qu'une", "Deux Pihu ont appelé maman dans l'escalier."),
 "de": ("Zwei Töchter Riefen von der Treppe. Ich Habe Nur Eine", "Zwei Pihu riefen Mama von der Treppe."),
 "it": ("Due Figlie Mi Hanno Chiamata dalle Scale. Ne Ho Una Sola", "Due Pihu hanno chiamato mamma dalle scale."),
 "nl": ("Twee Dochters Riepen vanaf de Trap. Ik Heb Er Maar Eén", "Twee Pihu's riepen mama vanaf de trap."),
 "sv": ("Två Döttrar Ropade från Trappan. Jag Har Bara En", "Två Pihu ropade mamma från trappan."),
 "pl": ("Dwie Córki Zawołały ze Schodów. Mam Tylko Jedną", "Dwie Pihu zawołały mamo ze schodów."),
 "ru": ("Две Дочери Позвали с Лестницы. У Меня Одна", "Две Пихи позвали маму с лестницы."),
 "tr": ("İki Kızım Merdivenden Seslendi. Bir Kızım Var", "İki Pihu merdivenden anne diye seslendi."),
 "ar": ("ابنتان ناديتاني من الدرج. لدي واحدة فقط", "اثنتان من بيهو نادتا ماما من الدرج."),
 "ja": ("階段から娘が二人呼んだ。私には一人しかいない", "二人のピフが階段からママと呼んだ。"),
 "ko": ("계단에서 딸 둘이 불렀다. 내 딸은 하나뿐이다", "피후 둘이 계단에서 엄마를 불렀다."),
 "zh-CN": ("两个女儿在楼梯上叫我。我只有一个", "两个皮胡在楼梯上喊妈妈。")
}

day.ep("two-stairs", "pick-one",
   "[whispering] Two Pihus called Mama from the stairs. [quietly] Meera listened for Kaali's bell. It rang beside the left one. "
   "[long pause] The right one whispered, Mama, Kaali's been dead since yesterday. "
   "[whispering] Subscribe... and never choose a voice on the stairs.",
   [clip(),
    clip("meera-0.1", file="clip2.mp4"),
    clip("rang-0.2", file="clip3.mp4"),
    clip("whispered-0.2", file="clip4.mp4"),
    title3("dead-0.2", "KAALI DIED", "YESTERDAY.", "", "Which Pihu would you pick?", ("yesterday", 0.4))],
   [("sting", "two", 0), ("heartbeat", "meera", 0), ("sting", "rang", 0), ("sting", "dead", 0)],
   ["rang"], ["dead"],
   {"scene": 0, "lines": ["TWO PIHUS ON", "THE STAIRS"], "sub": "only one is her daughter"},
   "Two Daughters Called Me From the Stairs. I Have One.",
   "Two Pihus called Mama from the stairs. Kaali's bell rang beside the left one. The right one knew too much.",
   "Left Pihu or right Pihu?",
   clips=[{"ai": "Two identical little girls in yellow star nightdresses standing side by side on a dark staircase landing, faces in shadow, one holding a pink rabbit, teal and amber light", "key": True,
           "motion": "both girls slowly lift a hand and wave at the camera at the same moment", "move": "dolly-in", "fallback": "dark staircase night"},
          {"ai": "Meera in blue scrubs and grey cardigan at the bottom of a dark staircase, looking up, hand on the railing, listening", "motion": "Meera slowly tilts her head to listen", "move": "pan-right", "fallback": "dark stairs night"},
          {"ai": "Kaali the black cat with amber eyes, red collar and tiny bell sitting on a stair step beside the left little girl's feet, looking up calmly", "motion": "Kaali's tail curls slowly and her bell sways", "move": "pan-left", "fallback": "black cat stairs"},
          {"ai": "The right little girl in a yellow star nightdress on the dark stairs, face in shadow, leaning down toward Meera, a faint cold glow around her", "key": True,
           "motion": "the girl slowly leans forward and her head tilts to one side", "move": "rise", "fallback": "dark figure stairs"}],
   look="2d", kind="pick-one", share="the friend who never goes up the stairs first",
   langs={k: {"title": t, "hook": h} for k, (t, h) in LANGS.items()})

day.save()
