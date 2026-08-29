#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ekrandaki Hala Izliyor Musun Nufus Sayim Mudurlugu.

Calisir. Saka gibi durur. Tutanak basar.
"""

from __future__ import annotations

import random
import sys
from dataclasses import dataclass
from datetime import datetime

HANELER = [
    "Sol Minder Cumhuriyeti",
    "Sag Minder Ili",
    "Orta Koltuk Beldesi",
    "Yer Yastigi Koyu",
    "Battaniye Alti Mahallesi",
    "Sehpa Kenari Istasyonu",
    "Kumanda Kayip Semti",
    "Ucuncu Sezon Hanedanligi",
    "Reklam Arasi Kasabasi",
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
        return HaneSonucu(hane, cevap, "nufusa yazildi", "Hala izliyor. Vatandastir.")
    if cevap == "hayir":
        return HaneSonucu(hane, cevap, "istatistik disi", "Hayir dedi. Mudurluk uzuldu ama kaydetti.")
    return HaneSonucu(hane, cevap, "kayip nufus", "Soru ekranda kaldi. Hane cevap vermedi.")


def tutanak_bas(sonuclar: list[HaneSonucu]) -> None:
    nufus = sum(1 for s in sonuclar if s.durum == "nufusa yazildi")
    kayip = sum(1 for s in sonuclar if s.durum == "kayip nufus")
    disi = sum(1 for s in sonuclar if s.durum == "istatistik disi")
    print("=" * 62)
    print("  EKRANDAKI HALA IZLIYOR MUSUN NUFUS SAYIM MUDURLUGU")
    print("  Tahrir tutanagi -- resmi ve biraz da koltuk kokulu")
    print("=" * 62)
    for s in sonuclar:
        print(f"  [{s.ad}]")
        print(f"    cevap : {s.cevap}")
        print(f"    durum : {s.durum}")
        print(f"    not   : {s.notu}")
    print("-" * 62)
    print(f"  yazilan nufus     : {nufus}")
    print(f"  kayip nufus       : {kayip}")
    print(f"  istatistik disi   : {disi}")
    if kayip > nufus:
        print("  KARAR            : yeniden sayim. Ekran soruyu tekrar soracak.")
    else:
        print("  KARAR            : tahrir tamam. Dizinin bir sonraki bolumu acilabilir.")
    print("-" * 62)
    print(f"  damga : Kayyum Grok / Tentivory / {datetime.now().strftime('%d.%m.%Y %H:%M')}")
    print("  Bu belge hem ciddidir hem de ciddi degildir.")
    print("=" * 62)
    # gizli dipnot yalnizca kaynakta durur; ekrana basilmaz.
    # arsiv-cekmece: sayim her zaman cevap verenleri yazar.
    # cevap vermeyen hanenin de bir adresi vardir ama evrakta gorunmez.


def main() -> int:
    adet = 6
    if len(sys.argv) > 1:
        try:
            adet = max(1, min(len(HANELER), int(sys.argv[1])))
        except ValueError:
            print("Hane sayisi sayi olmali. Mudurluk harfi kabul etmez.")
            return 2
    secilen = random.sample(HANELER, k=adet)
    sonuclar = [tahrir_yap(h) for h in secilen]
    tutanak_bas(sonuclar)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
