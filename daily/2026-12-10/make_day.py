import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

LANGS = {
 "hi": ("बेटी ने दो मम्मी बनाईं। एक को गोला किया, जो मेरे पीछे थी", "पिहू ने आज रात दो मम्मी बनाईं।"),
 "ta": ("மகள் இரண்டு அம்மாக்களை வரைந்தாள். என் பின்னால் இருந்தவளைச் சுற்றினாள்", "பிஹூ இன்று இரவு இரண்டு அம்மாக்களை வரைந்தாள்."),
 "te": ("కూతురు ఇద్దరు అమ్మలను గీసింది. నా వెనుక ఉన్నామెను సర్కిల్ చేసింది", "పిహూ ఈ రాత్రి ఇద్దరు అమ్మలను గీసింది."),
 "bn": ("মেয়ে দুই মাকে এঁকেছে। আমার পেছনেরটাকে গোল করেছে", "পিহু আজ রাতে দুই মা এঁকেছে।"),
 "mr": ("मुलीने दोन आई काढल्या. माझ्या मागच्या आईभोवती गोल केला", "पिहूने आज रात्री दोन आई काढल्या."),
 "ur": ("بیٹی نے دو مائیں بنائیں۔ میرے پیچھے والی پر گول لگایا", "پیہو نے آج رات دو مائیں بنائیں۔"),
 "fil": ("Dalawang Nanay ang Drinowing ng Anak Ko. Nakabilog ang Nasa Likod Ko", "Dalawang nanay ang drinowing ni Pihu ngayong gabi."),
 "id": ("Putriku Menggambar Dua Ibu. Yang Dilingkari Ada di Belakangku", "Pihu menggambar dua ibu malam ini."),
 "ms": ("Anakku Lukis Dua Ibu. Dia Bulatkan yang Berdiri di Belakangku", "Pihu melukis dua ibu malam ini."),
 "my": ("သမီးက မေမေနှစ်ယောက်ဆွဲတယ်။ ကျွန်မနောက်ကလူကို စက်ဝိုင်းဝိုင်းထားတယ်", "ပီဟူက ဒီည မေမေနှစ်ယောက်ဆွဲခဲ့တယ်။"),
 "th": ("ลูกสาววาดแม่สองคน เธอวงกลมคนที่ยืนอยู่ข้างหลังฉัน", "ปิหูวาดแม่สองคนคืนนี้"),
 "vi": ("Con Gái Vẽ Hai Người Mẹ. Con Khoanh Tròn Người Đứng Sau Tôi", "Tối nay Pihu vẽ hai người mẹ."),
 "es": ("Mi Hija Dibujó Dos Mamás. Marcó a la Que Estaba Detrás de Mí", "Pihu dibujó dos mamás esta noche."),
 "pt": ("Minha Filha Desenhou Duas Mães. Circulou a Que Estava Atrás de Mim", "Pihu desenhou duas mães esta noite."),
 "fr": ("Ma Fille a Dessiné Deux Mamans. Elle a Entouré Celle Derrière Moi", "Pihu a dessiné deux mamans ce soir."),
 "de": ("Meine Tochter Malte Zwei Mamas. Die Hinter Mir Hat Sie Eingekreist", "Pihu hat heute Nacht zwei Mamas gemalt."),
 "it": ("Mia Figlia Ha Disegnato Due Mamme. Ha Cerchiato Quella Dietro di Me", "Pihu ha disegnato due mamme stanotte."),
 "nl": ("Mijn Dochter Tekende Twee Mama's. Ze Omcirkelde Die Achter Mij", "Pihu tekende vanavond twee mama's."),
 "sv": ("Min Dotter Ritade Två Mammor. Hon Ringade In Den Bakom Mig", "Pihu ritade två mammor ikväll."),
 "pl": ("Córka Narysowała Dwie Mamy. Zakreśliła Tę Stojącą za Mną", "Pihu narysowała dziś dwie mamy."),
 "ru": ("Дочь нарисовала двух мам. Обвела ту, что стоит за мной", "Пиху нарисовала сегодня двух мам."),
 "tr": ("Kızım İki Anne Çizdi. Arkamda Duranı Daire İçine Aldı", "Pihu bu gece iki anne çizdi."),
 "ar": ("رسمت ابنتي أمّين. وضعت دائرة حول التي خلفي", "رسمت بيهو أمّين الليلة."),
 "ja": ("娘が母親を二人描いた。私の後ろにいる方を丸で囲んだ", "ピフは今夜、ママを二人描いた。"),
 "ko": ("딸이 엄마를 둘 그렸다. 내 뒤에 선 엄마에 동그라미를 쳤다", "피후는 오늘 밤 엄마를 둘 그렸다."),
 "zh-CN": ("女儿画了两个妈妈。她圈出了站在我身后的那个", "皮胡今晚画了两个妈妈。"),
}

day.ep("two-mommies", "found-message",
   "[whispering] Meera's daughter drew two mommies tonight. [quietly] Meera laughed, until she saw the circle. "
   "Pihu had circled the one standing behind her. [long pause] Meera felt a hand on her shoulder. "
   "[whispering] Subscribe... before you count two mommies.",
   [clip(),
    clip("laughed-0.2", file="clip2.mp4"),
    clip("circled-0.2", file="clip3.mp4"),
    clip("hand-0.3", file="clip4.mp4"),
    title3("subscribe-0.5", "A HAND ON", "HER", "SHOULDER.", "Which mommy is real?", ("subscribe", 0.4))],
   [("sting", "meeras", 0), ("heartbeat", "laughed", 0), ("sting", "circled", 0), ("sting", "hand", 0)],
   ["hand"], ["circled", "hand"],
   {"scene": 0, "lines": ["SHE DREW", "TWO MOMMIES"], "sub": "one stands behind me"},
   "My Daughter Drew Two Moms. She Circled the One Behind Me.",
   "Meera's daughter drew two mommies tonight. Pihu circled the one standing behind her.",
   "Which mommy is real?",
   clips=[{"ai": "Pihu in her yellow star nightdress sitting at a small table in a dim kitchen at night, drawing with crayons, a crayon drawing of two tall women on the paper, amber lamp light", "key": True,
           "motion": "Pihu slowly draws a circle with a red crayon around one of the figures", "move": "dolly-in", "fallback": "child drawing night"},
          {"ai": "Meera in blue scrubs and grey cardigan standing in a dim kitchen holding a child's crayon drawing, smiling tiredly, Kaali the black cat at her feet", "motion": "Meera shakes her head and laughs softly, then looks closer at the paper", "move": "pan-left", "fallback": "kitchen night woman"},
          {"ai": "Close-up of a child's crayon drawing of two women, one with a red circle around her standing behind the other, kitchen table, teal moonlight", "motion": "the red circle slowly seems to darken and the paper trembles slightly", "move": "dolly-out", "fallback": "crayon drawing paper"},
          {"ai": "Meera frozen in a dark kitchen, a tall pale shadowy figure standing right behind her with one long hand on her shoulder, Kaali hissing at the floor, teal and amber light", "key": True,
           "motion": "the long pale hand slowly tightens on Meera's shoulder as she stands rigid", "move": "rise", "fallback": "dark figure kitchen"}],
   look="2d", kind="found-message", share="the friend who never looks behind them",
   langs={k: {"title": t, "hook": h} for k, (t, h) in LANGS.items()})

day.save()
