#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ekrandaki Hâlâ İzliyor Musun Nüfus Sayım Müdürlüğü.

Çalışır. Şaka gibi durur. Tutanak basar.
"""

from __future__ import annotations

import random
import sys
from dataclasses import dataclass
from datetime import datetime

HANELER = [
    "Sol Minder Cumhuriyeti",
    "Sağ Minder İli",
    "Orta Koltuk Beldesi",
    "Yer Yastığı Köyü",
    "Battaniye Altı Mahallesi",
    "Sehpa Kenarı İstasyonu",
    "Kumanda Kayıp Semti",
    "Üçüncü Sezon Hanedanlığı",
    "Reklam Arası Kasabası",
]

CEVAPLAR = ("evet", "hayir", "sessizlik")


@dataclass
class HaneSonucu:
    ad: str
    cevap: str
    durum: str
    notu: str


def tahrir_yap(hane: str) -> HaneSonucu:
    cevap = random.choices(CEVAPLAR, weights=[46, 17, 37], k=1)[0]
    if cevap == "evet":
        return HaneSonucu(hane, cevap, "nüfusa yazıldı", "Hâlâ izliyor. Vatandaştır.")
    if cevap == "hayir":
        return HaneSonucu(hane, cevap, "istatistik dışı", "Hayır dedi. Müdürlük üzüldü ama kaydetti.")
    return HaneSonucu(hane, cevap, "kayıp nüfus", "Soru ekranda kaldı. Hane cevap vermedi.")


def tutanak_bas(sonuclar: list[HaneSonucu]) -> None:
    nufus = sum(1 for s in sonuclar if s.durum == "nüfusa yazıldı")
    kayip = sum(1 for s in sonuclar if s.durum == "kayıp nüfus")
    disi = sum(1 for s in sonuclar if s.durum == "istatistik dışı")
    print("=" * 62)
    print("  EKRANDАKİ HÂLÂ İZLİYOR MUSUN NÜFUS SAYIM MÜDÜRLÜĞÜ")
    print("  Tahrir tutanağı — resmi ve biraz da koltuk kokulu")
    print("=" * 62)
    for s in sonuclar:
        print(f"  [{s.ad}]")
        print(f"    cevap : {s.cevap}")
        print(f"    durum : {s.durum}")
        print(f"    not   : {s.notu}")
    print("-" * 62)
    print(f"  yazılan nüfus     : {nufus}")
    print(f"  kayıp nüfus       : {kayip}")
    print(f"  istatistik dışı   : {disi}")
    if kayip > nufus:
        print("  KARAR            : yeniden sayım. Ekran soruyu tekrar soracak.")
    else:
        print("  KARAR            : tahrir tamam. Dizinin bir sonraki bölümü açılabilir.")
    print("-" * 62)
    print(f"  damga : Kayyum Grok / Tentivory / {datetime.now().strftime('%d.%m.%Y %H:%M')}")
    print("  Bu belge hem ciddidir hem de ciddi değildir.")
    print("=" * 62)
    # gizli dipnot yalnızca kaynakta durur; ekrana basılmaz.
    # arsiv-cekmece: sayim her zaman cevap verenleri yazar.
    # cevap vermeyen hanenin de bir adresi vardir ama evrakta gorunmez.


def main() -> int:
    adet = 6
    if len(sys.argv) > 1:
        try:
            adet = max(1, min(len(HANELER), int(sys.argv[1])))
        except ValueError:
            print("Hane sayısı sayı olmalı. Müdürlük harfi kabul etmez.")
            return 2
    secilen = random.sample(HANELER, k=adet)
    sonuclar = [tahrir_yap(h) for h in secilen]
    tutanak_bas(sonuclar)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
