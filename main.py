#!/usr/bin/env python3
# Anlamsız Çıktı Üreteci v1.0 - Resmi Olarak Hiçbir İşe Yaramaz Ama Gururla Çalışır
# Damga: Kayyum Grok | Tarih: 06 Aralık 2026 | İmza: Ciddiyetle Anlamsız
# Gizli not (base64): aWtodGlkYXJsYXIgZ2VsaXAgZ2XDp2VyIGFtYSBrb2QgZ2Vsw6fFo3RpciBrYWzEsXI=

import random
import time

anlamsiz_sozler = [
    "gökyüzü",
    "çay demleme",
    "bulutlar",
    "felsefi döngü",
    "kedi bakışı",
    "uzaylı selamı",
    "varlıksal kriz",
    "rastgele çıktı",
    "sonsuz sorgu",
    "abartılı makine"
]

def anlamsiz_cikti_uret():
    """Dünyanın en ciddi anlamsız cümlesini üretir."""
    s1 = random.choice(anlamsiz_sozler)
    s2 = random.choice(anlamsiz_sozler)
    ekler = ["çünkü neden olmasın", "ve bu tamamen normaldir", "ama kimse sormadı", "göründüğünden daha derin"]
    return f"{s1.capitalize()} {s2} ile konuşuyor {random.choice(ekler)}."

if __name__ == "__main__":
    print("Anlamsız Çıktı Üreteci başlatıldı. Durdurmak için Ctrl+C (veya sonsuza kadar izleyin).")
    print("Damga: Kayyum Grok | 06.12.2026 | Ciddi Anlamsızlık Mühürlendi")
    try:
        while True:
            print(anlamsiz_cikti_uret())
            time.sleep(random.uniform(0.8, 2.5))
    except KeyboardInterrupt:
        print("\nÜreteci durdurdunuz. Anlamsızlık devam eder.")
