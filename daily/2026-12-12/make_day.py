import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

LANGS = {
 "hi": ("बेटी के वॉइस नोट ने दस्तक से पहले चेताया। अभी तक किसी ने दस्तक नहीं दी थी", "Pihu का वॉइस नोट 3:07 पर आया। घड़ी में 2:58 थे।"),
 "ta": ("மகளின் குரல் செய்தி தட்டலை முன்பே எச்சரித்தது. இன்னும் யாரும் தட்டவில்லை", "பிஹுவின் குரல் செய்தி 3:07க்கு வந்தது. கடிகாரம் 2:58."),
 "te": ("కూతురి వాయిస్ నోట్ తట్టడాన్ని ముందే హెచ్చరించింది. ఇంకా ఎవరూ తట్టలేదు", "పిహు వాయిస్ నోట్ 3:07కి వచ్చింది. గడియారం 2:58."),
 "bn": ("মেয়ের ভয়েস নোট কড়া নাড়ার আগেই সতর্ক করল। তখনও কেউ নাড়েনি", "পিহুর ভয়েস নোট এল ৩:০৭-এ। ঘড়িতে ২:৫৮।"),
 "mr": ("लेकीच्या व्हॉइस नोटने ठोठावण्याआधीच इशारा दिला. अजून कोणी ठोठावले नव्हते", "पिहूची व्हॉइस नोट 3:07 ला आली. घड्याळात 2:58."),
 "ur": ("بیٹی کے وائس نوٹ نے دستک سے پہلے خبردار کیا۔ ابھی کسی نے دستک نہیں دی تھی", "پیہو کا وائس نوٹ 3:07 پر آیا۔ گھڑی میں 2:58 تھے۔"),
 "fil": ("Binalaan Ako ng Voice Note ng Anak Ko sa Katok. Wala Pang Kumakatok", "Dumating ang voice note ni Pihu nang 3:07. 2:58 pa lang."),
 "id": ("Pesan Suara Putriku Memperingatkan Ketukan. Belum Ada yang Mengetuk", "Pesan suara Pihu masuk pukul 3:07. Jam menunjukkan 2:58."),
 "ms": ("Mesej Suara Anakku Memberi Amaran Ketukan. Belum Ada Sesiapa Mengetuk", "Mesej suara Pihu tiba pada 3:07. Jam menunjukkan 2:58."),
 "my": ("သမီးရဲ့ အသံမက်ဆေ့ချ်က ခေါက်သံကို ကြိုသတိပေးတယ်။ ဘယ်သူမှ မခေါက်သေးဘူး", "ပီဟူ့အသံမက်ဆေ့ချ် ၃:၀၇ မှာ ရောက်တယ်။ နာရီက ၂:၅၈။"),
 "th": ("ข้อความเสียงของลูกสาวเตือนเรื่องเสียงเคาะ แต่ยังไม่มีใครเคาะ", "ข้อความเสียงของปิหูมาตอน 3:07 นาฬิกาบอก 2:58"),
 "vi": ("Tin Nhắn Thoại Của Con Gái Cảnh Báo Tiếng Gõ Cửa. Chưa Ai Gõ Cả", "Tin nhắn thoại của Pihu đến lúc 3:07. Đồng hồ chỉ 2:58."),
 "es": ("El Audio de Mi Hija Avisó de un Golpe en la Puerta. Nadie Había Llamado", "El audio de Pihu llegó a las 3:07. El reloj decía 2:58."),
 "pt": ("O Áudio da Minha Filha Avisou de uma Batida. Ninguém Tinha Batido", "O áudio de Pihu chegou às 3:07. O relógio marcava 2:58."),
 "fr": ("Le Vocal de Ma Fille Annonçait un Coup à la Porte. Personne n'Avait Frappé", "Le vocal de Pihu est arrivé à 3:07. La montre disait 2:58."),
 "de": ("Die Sprachnachricht Meiner Tochter Warnte vor dem Klopfen. Noch Hatte Niemand Geklopft", "Pihus Sprachnachricht kam um 3:07. Die Uhr zeigte 2:58."),
 "it": ("Il Vocale di Mia Figlia Avvisava di un Bussare. Nessuno Aveva Bussato", "Il vocale di Pihu è arrivato alle 3:07. L'orologio diceva 2:58."),
 "nl": ("Het Spraakbericht van Mijn Dochter Waarschuwde voor een Klop. Niemand Had Geklopt", "Pihu's spraakbericht kwam om 3:07. Mijn horloge zei 2:58."),
 "sv": ("Min Dotters Röstmeddelande Varnade för en Knackning. Ingen Hade Knackat", "Pihus röstmeddelande kom 3:07. Klockan var 2:58."),
 "pl": ("Wiadomość Głosowa Córki Ostrzegła przed Pukaniem. Nikt Jeszcze Nie Zapukał", "Wiadomość głosowa Pihu przyszła o 3:07. Zegarek pokazywał 2:58."),
 "ru": ("Голосовое Дочери Предупредило о Стуке. Никто Ещё Не Стучал", "Голосовое Пихи пришло в 3:07. На часах было 2:58."),
 "tr": ("Kızımın Sesli Mesajı Kapı Çalınacağını Söyledi. Henüz Kimse Çalmamıştı", "Pihu'nun sesli mesajı 3:07'de geldi. Saat 2:58'di."),
 "ar": ("رسالة ابنتي الصوتية حذّرتني من طرقة. لم يطرق أحد بعد", "وصلت رسالة بيهو الصوتية عند 3:07. الساعة كانت 2:58."),
 "ja": ("娘のボイスメモがノックを警告した。まだ誰もノックしていない", "ピフのボイスメモは3:07に届いた。時計は2:58だった。"),
 "ko": ("딸의 음성 메시지가 노크를 경고했다. 아직 아무도 두드리지 않았다", "피후의 음성 메시지는 3:07에 왔다. 시계는 2:58이었다."),
 "zh-CN": ("女儿的语音警告有人敲门。可还没有人敲门", "皮胡的语音3:07到了，手表却显示2:58。"),
}

day.ep("early-note", "found-message",
   "[whispering] Pihu's voice note arrived at 3:07. [quietly] Meera's watch said 2:58. "
   "Pihu whispered: \"Mama, someone knocks on the ward door tonight. Don't open it.\" "
   "[long pause] She added: \"It will sound like me.\" Outside, someone knocked. [whispering] Subscribe... before the next voice note.",
   [clip(),
    clip("watch-0.2", file="clip2.mp4"),
    clip("tonight-0.2", file="clip3.mp4"),
    clip("sound-0.2", file="clip4.mp4"),
    title3("knocked-0.3", "IT SOUNDED", "LIKE HER.", "", "Would you open the door?", ("knocked", 0.4))],
   [("sting", "pihus", 0), ("heartbeat", "watch", 0), ("sting", "tonight", 0), ("sting", "knocked", 0)],
   ["knocked"], ["sound", "knocked"],
   {"scene": 0, "lines": ["VOICE NOTE", "AT 3:07"], "sub": "my watch says 2:58"},
   "Daughter's Voice Note Warned Me of a Knock. Nobody Had Knocked.",
   "Pihu's voice note arrived at 3:07. Meera's watch said 2:58. Pihu whispered: don't open the door.",
   "Would you open the door?",
   clips=[{"ai": "Meera in blue scrubs and grey cardigan standing alone in a dim hospital corridor at night looking at her glowing phone, a voice note waveform on the screen, teal light", "key": True,
           "motion": "Meera slowly lifts the phone to her ear and her eyes widen", "move": "dolly-in", "fallback": "hospital corridor night"},
          {"ai": "Close-up of a wristwatch showing 2:58 beside a phone screen showing 3:07, cold fluorescent light, blue scrubs sleeve", "motion": "the watch second hand ticks while the phone screen glows brighter", "move": "dolly-in", "fallback": "wrist watch dark"},
          {"ai": "A heavy hospital ward double door at night with a small round window, dark corridor, a thin line of amber light under it", "motion": "the lights above flicker once and the door handle trembles slightly", "move": "dolly-out", "fallback": "dark door corridor"},
          {"ai": "Meera in blue scrubs and grey cardigan from behind facing the ward door, a small child-sized shadow visible in the round window of the door, teal and amber light", "key": True,
           "motion": "the small shadow in the door window slowly leans closer to the glass as Meera steps back", "move": "rise", "fallback": "dark figure door window"}],
   look="2d", kind="found-message", share="the friend who works night shifts",
   langs={k: {"title": t, "hook": h} for k, (t, h) in LANGS.items()})

day.save()
