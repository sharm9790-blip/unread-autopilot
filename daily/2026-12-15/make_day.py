import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from batchlib import Day, clip, title3, lines, card, lock, call, series, COOL, WARM

day = Day(__file__)

LANGS = {
 "hi": ("बिल्ली ने बेटी की परछाई पर फुफकारा। वह चलती रही", "काली ने पिहू की परछाई पर फुफकारा।"),
 "ta": ("பூனை மகளின் நிழலைப் பார்த்து சீறியது. நிழல் தொடர்ந்து நடந்தது", "காளி பிஹுவின் நிழலைப் பார்த்து சீறியது."),
 "te": ("పిల్లి కూతురి నీడను చూసి గుర్రుమంది. నీడ నడుస్తూనే ఉంది", "కాళి పిహు నీడను చూసి గుర్రుమంది."),
 "bn": ("বিড়াল মেয়ের ছায়ার দিকে ফোঁস করল। ছায়া হাঁটতেই থাকল", "কালী পিহুর ছায়ার দিকে ফোঁস করল।"),
 "mr": ("मांजर लेकीच्या सावलीवर गुरगुरली. सावली चालतच राहिली", "काली पिहूच्या सावलीवर गुरगुरली."),
 "ur": ("بلی بیٹی کے سائے پر غرائی۔ سایہ چلتا رہا", "کالی نے پیہو کے سائے پر پھنکار ماری۔"),
 "fil": ("Sinitsitan ng Pusa Ko ang Anino ng Anak Ko. Patuloy Itong Lumakad", "Sinitsitan ni Kaali ang anino ni Pihu."),
 "id": ("Kucingku Mendesis ke Bayangan Putriku. Bayangan Itu Terus Berjalan", "Kaali mendesis ke bayangan Pihu."),
 "ms": ("Kucing Saya Mendesis pada Bayang Anak Saya. Ia Terus Berjalan", "Kaali mendesis pada bayang Pihu."),
 "my": ("ကြောင်က သမီးရဲ့အရိပ်ကို ဟောက်တယ်။ အရိပ်က ဆက်လျှောက်နေတယ်", "ကာလီက ပီဟူ့အရိပ်ကို ဟောက်တယ်။"),
 "th": ("แมวขู่เงาของลูกสาว เงานั้นยังเดินต่อไป", "คาลีขู่เงาของพิหู"),
 "vi": ("Mèo Xù Lông Với Bóng Con Gái Tôi. Cái Bóng Vẫn Bước Tiếp", "Kaali gầm gừ với cái bóng của Pihu."),
 "es": ("Mi Gata Bufó a la Sombra de Mi Hija. La Sombra Siguió Caminando", "Kaali bufó a la sombra de Pihu."),
 "pt": ("Minha Gata Bufou para a Sombra da Minha Filha. Ela Continuou Andando", "Kaali bufou para a sombra de Pihu."),
 "fr": ("Ma Chatte a Sifflé Contre l'Ombre de Ma Fille. Elle a Continué de Marcher", "Kaali a craché contre l'ombre de Pihu."),
 "de": ("Meine Katze Fauchte den Schatten Meiner Tochter an. Er Lief Weiter", "Kaali fauchte Pihus Schatten an."),
 "it": ("La Mia Gatta Ha Soffiato all'Ombra di Mia Figlia. Ha Continuato a Camminare", "Kaali ha soffiato all'ombra di Pihu."),
 "nl": ("Mijn Kat Siste naar de Schaduw van Mijn Dochter. Hij Liep Door", "Kaali siste naar Pihu's schaduw."),
 "sv": ("Min Katt Fräste åt Min Dotters Skugga. Den Fortsatte Gå", "Kaali fräste åt Pihus skugga."),
 "pl": ("Kot Syknął na Cień Mojej Córki. Cień Szedł Dalej", "Kaali syknęła na cień Pihu."),
 "ru": ("Кошка Зашипела на Тень Моей Дочери. Тень Шла Дальше", "Кали зашипела на тень Пихи."),
 "tr": ("Kedim Kızımın Gölgesine Tısladı. Gölge Yürümeye Devam Etti", "Kaali, Pihu'nun gölgesine tısladı."),
 "ar": ("هسّت قطتي على ظل ابنتي. وظل الظل يمشي", "هسّت كالي على ظل بيهو."),
 "ja": ("猫が娘の影に向かって威嚇した。影は歩き続けた", "カーリーはピフの影に威嚇した。"),
 "ko": ("고양이가 딸의 그림자에 하악질했다. 그림자는 계속 걸었다", "칼리가 피후의 그림자에 하악질했다."),
 "zh-CN": ("猫对着我女儿的影子哈气。影子一直在走", "卡莉对着皮胡的影子哈气。")
}

day.ep("shadow", "pet-warning",
   "[whispering] Kaali hissed at Pihu's shadow. [quietly] Meera watched Pihu stand still. The shadow kept walking. "
   "[long pause] It reached Meera's feet and whispered, Mama, don't turn on the light. "
   "[whispering] Subscribe... and never watch a shadow after dark.",
   [clip(),
    clip("meera-0.1", file="clip2.mp4"),
    clip("kept-0.2", file="clip3.mp4"),
    clip("reached-0.2", file="clip4.mp4"),
    title3("dont-0.4", "DON'T TURN", "ON THE", "LIGHT.", "Would you turn it on?", ("dont", 0.4))],
   [("sting", "kaali", 0), ("heartbeat", "meera", 0), ("sting", "kept", 0), ("sting", "mama", 0)],
   ["kept"], ["mama"],
   {"scene": 0, "lines": ["KAALI HISSED AT", "PIHU'S SHADOW"], "sub": "the shadow kept walking"},
   "My Cat Hissed at My Daughter's Shadow. It Kept Walking.",
   "Kaali hissed at Pihu's shadow. Meera watched Pihu stand still. The shadow kept walking.",
   "Would you turn on the light?",
   clips=[{"ai": "Kaali the black cat with amber eyes and red collar arched and hissing at a long shadow stretching across a dark bedroom wall, teal and amber light", "key": True,
           "motion": "Kaali's fur rises and she slowly backs away, her bell trembling", "move": "dolly-in", "fallback": "black cat dark"},
          {"ai": "Meera in blue scrubs and grey cardigan standing in a dark hallway doorway, watching Pihu in a yellow star nightdress standing still holding a pink rabbit, hallway lamp behind", "motion": "Meera slowly lifts a hand to her mouth", "move": "pan-right", "fallback": "dark hallway night"},
          {"ai": "A child's long shadow on a bedroom floor and wall, separate from the small girl standing still beside it, moonlight, no face", "motion": "the shadow slowly slides forward across the floor while the girl stays still", "move": "pan-left", "fallback": "shadow floor night"},
          {"ai": "Meera's feet in the dark with a thin child-shaped shadow reaching her, her hand on a light switch on the wall, cool blue light", "key": True,
           "motion": "the shadow stretches up the wall toward Meera's hand on the light switch", "move": "rise", "fallback": "light switch dark"}],
   look="2d", kind="pet-warning", share="the friend who sleeps with the hallway light on",
   langs={k: {"title": t, "hook": h} for k, (t, h) in LANGS.items()})

day.save()
