import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

LANGS = {
 "hi": ("हमारी बिल्ली ने बेटी के खरगोश पर फुफकारा। मैंने उसे धोया था", "काली ने पिहू के गुलाबी खरगोश पर फुफकारा।"),
 "ta": ("எங்கள் பூனை மகளின் முயல் பொம்மையைப் பார்த்துச் சீறியது", "காளி பிஹூவின் இளஞ்சிவப்பு முயலைப் பார்த்துச் சீறியது."),
 "te": ("మా పిల్లి కూతురి కుందేలు బొమ్మను చూసి బుసకొట్టింది", "కాళి పిహూ గులాబీ కుందేలు బొమ్మపై బుసకొట్టింది."),
 "bn": ("আমাদের বিড়াল মেয়ের খরগোশ দেখে ফোঁস করল। আমি ওটা ধুয়েছিলাম", "কালী পিহুর গোলাপি খরগোশকে দেখে ফোঁস করল।"),
 "mr": ("आमची मांजर मुलीच्या ससा बाहुलीवर गुरगुरली. मी ती धुतली होती", "काळीने पिहूच्या गुलाबी सशावर फुत्कार टाकला."),
 "ur": ("ہماری بلی نے بیٹی کے خرگوش پر غرّایا۔ میں نے اسے دھویا تھا", "کالی نے پیہو کے گلابی خرگوش پر غرّایا۔"),
 "fil": ("Sinitsitan ng Pusa Namin ang Kuneho ng Anak Ko. Nilabhan Ko Iyon", "Sinitsitan ni Kaali ang pink na kuneho ni Pihu."),
 "id": ("Kucing Kami Mendesis pada Kelinci Putriku. Baru Saja Kucuci", "Kaali mendesis pada kelinci merah muda milik Pihu."),
 "ms": ("Kucing Kami Mendesis pada Patung Arnab Anakku. Baru Dibasuh", "Kaali mendesis pada patung arnab merah jambu Pihu."),
 "my": ("ကျွန်မတို့ကြောင်က သမီးရဲ့ယုန်ရုပ်ကို ရှူးခဲ့တယ်။ ဒါကို ဘာမှမလုပ်ရသေး", "ကာလီက ပီဟူရဲ့ ပန်းရောင်ယုန်ရုပ်ကို ရှူးခဲ့တယ်။"),
 "th": ("แมวเราขู่ตุ๊กตากระต่ายของลูกสาว ฉันเพิ่งซักมันเมื่อกี้", "กาลีขู่ตุ๊กตากระต่ายสีชมพูของปิหู"),
 "vi": ("Mèo Nhà Tôi Rít Lên Với Thỏ Bông Của Con Gái. Tôi Vừa Giặt Nó", "Kaali rít lên với chú thỏ bông hồng của Pihu."),
 "es": ("Nuestra Gata Siseó al Conejo de Mi Hija. Lo Acababa de Lavar", "Kaali siseó al conejo rosa de Pihu."),
 "pt": ("Nossa Gata Sibilou pro Coelho da Minha Filha. Eu Tinha Acabado de Lavá-lo", "Kaali sibilou para o coelho rosa da Pihu."),
 "fr": ("Notre Chatte a Craché sur le Lapin de Ma Fille. Je Venais de le Laver", "Kaali a craché sur le lapin rose de Pihu."),
 "de": ("Unsere Katze Fauchte den Hasen Meiner Tochter An. Ich Hatte Ihn Gewaschen", "Kaali fauchte Pihus rosa Hasen an."),
 "it": ("La Nostra Gatta Soffiava al Coniglio di Mia Figlia. L'Avevo Appena Lavato", "Kaali soffiava al coniglio rosa di Pihu."),
 "nl": ("Onze Kat Siste naar het Konijn van Mijn Dochter. Ik Had Het Net Gewassen", "Kaali siste naar Pihu's roze konijn."),
 "sv": ("Vår Katt Fräste åt Min Dotters Kanin. Jag Hade Precis Tvättat Den", "Kaali fräste åt Pihus rosa kanin."),
 "pl": ("Nasza Kotka Syczała na Królika Mojej Córki. Dopiero Go Wyprałam", "Kaali syczała na różowego królika Pihu."),
 "ru": ("Наша кошка шипела на кролика дочери. Я только что его постирала", "Кали шипела на розового кролика Пиху."),
 "tr": ("Kedimiz Kızımın Tavşanına Tısladı. Onu Az Önce Yıkamıştım", "Kaali, Pihu'nun pembe tavşanına tısladı."),
 "ar": ("قطتنا فحّت على أرنب ابنتي. كنت قد غسلته للتو", "فحّت كالي على أرنب بيهو الوردي."),
 "ja": ("うちの猫が娘のうさぎに威嚇した。さっき洗ったばかりなのに", "カーリーはピフのピンクのうさぎに威嚇した。"),
 "ko": ("우리 고양이가 딸의 토끼 인형에게 하악질했다. 방금 빨았는데", "칼리가 피후의 분홍 토끼 인형에게 하악질했다."),
 "zh-CN": ("我们的猫对女儿的兔子哈气。我刚洗过它", "卡莉对皮胡的粉色兔子哈气。"),
}

day.ep("rabbit-breath", "story",
   "[whispering] Kaali hissed at Pihu's pink rabbit. [quietly] Meera laughed. She had washed that rabbit today. "
   "It was still drying on the balcony. [long pause] The rabbit in Pihu's arms was breathing. "
   "[whispering] Subscribe... before the rabbit breathes.",
   [clip(),
    clip("laughed-0.2", file="clip2.mp4"),
    clip("balcony-0.2", file="clip3.mp4"),
    clip("breathing-0.3", file="clip4.mp4"),
    title3("subscribe-0.5", "THE RABBIT", "WAS", "BREATHING.", "Would you pick it up?", ("subscribe", 0.4))],
   [("sting", "kaali", 0), ("heartbeat", "washed", 0), ("sting", "balcony", 0), ("sting", "breathing", 0)],
   ["breathing"], ["balcony", "breathing"],
   {"scene": 0, "lines": ["KAALI HISSED", "AT THE RABBIT"], "sub": "i had just washed it"},
   "Our Cat Hissed at My Daughter's Rabbit. I'd Just Washed It.",
   "Kaali hissed at Pihu's pink rabbit. Meera had washed it that day. It was drying on the balcony.",
   "Pick it up or leave it?",
   clips=[{"ai": "Kaali, the black cat, on a dark bedroom floor with fur on end and ears flat, hissing at a small girl asleep in bed hugging a pink rabbit, amber night light", "key": True,
           "motion": "Kaali's fur rises and she hisses, her red collar bell trembling", "move": "dolly-in", "fallback": "black cat hissing dark"},
          {"ai": "Meera in blue scrubs and grey cardigan smiling tiredly in a dim bedroom doorway, looking at Kaali, Pihu asleep in the background", "motion": "Meera shakes her head and laughs softly", "move": "pan-left", "fallback": "dark bedroom doorway"},
          {"ai": "A wet pink toy rabbit hanging from a clothesline on a night balcony, dripping, city lights in the distance, teal moonlight", "motion": "the wet rabbit sways gently on the line, dripping", "move": "dolly-out", "fallback": "balcony night clothesline"},
          {"ai": "Pihu asleep in her yellow star nightdress hugging a pink rabbit close to her chest, the rabbit's chest rising and falling, Meera frozen at the edge of the frame, teal and amber light", "key": True,
           "motion": "the rabbit's chest slowly rises and falls and its head turns toward Meera", "move": "rise", "fallback": "child bed toy dark"}],
   look="2d", kind="pet-warning", share="the friend whose cat stares at their kid's toys",
   langs={k: {"title": t, "hook": h} for k, (t, h) in LANGS.items()})

day.save()
