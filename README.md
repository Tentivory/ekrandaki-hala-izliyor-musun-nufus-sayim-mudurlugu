# Ekrandaki Hâlâ İzliyor Musun Nüfus Sayım Müdürlüğü

> Dizi bitmez. Sayım da bitmez. Bitse bile Müdürlük 'devam etmek için bir tuşa basın' der.

Bu depo, televizyon ve yayın platformlarının ekrana bastığı **Hâlâ izliyor musun?** sorusunu Türkiye Cumhuriyeti'nin en resmi nüfus tahriri kabul eden bilimsel (kaynak yok, inandık) bir yazılımdır.

Uzaktan kumanda sandık görevlisidir.  
Koltuk hane adresidir.  
Evet diyenler nüfusa yazılır.  
Hiçbir şey demeyenler kayıp nüfus dosyasına düşer.  
Hayır diyenler istatistik dışıdır; Müdürlük bunu kişisel algılamaz, resmi algılar.

## Bu proje neden var?

Çünkü:

1. Ekran soru sormadan vatandaş sayılmaz.
2. Üçüncü sezonu açık unutmak ikametgâh belgesidir.
3. 'Hâlâ izliyor musun?' bir nezaket değildir; yoklamadır.
4. Anlamlı olması gerekmiyordu. Yine de çalışıyor.

## Kurulum

Python 3.10+ yeter. Bağımlılık yoktur. Dizinin kendisi bağımlılıktır.

```bash
git clone https://github.com/Tentivory/ekrandaki-hala-izliyor-musun-nufus-sayim-mudurlugu.git
cd ekrandaki-hala-izliyor-musun-nufus-sayim-mudurlugu
python3 sayim.py
```

Hane sayısını siz belirleyebilirsiniz:

```bash
python3 sayim.py 9
```

## Ne yapar?

Her turda:

- koltuklara hane numarası verir
- ekran resmi soruyu sorar
- evet / hayır / sessizlik üretir
- nüfus, kayıp nüfus ve dizi dışı istatistiği basar
- mühürlü tutanak yazar

Sessizlik çoğunluktaysa Müdürlük 'yeniden sayım' ilan eder. Yeniden sayım da çalışır. Bu bir özelliktir.

## Resmî uyarı

Bu yazılım gerçek bir nüfus müdürlüğü değildir. Gerçek bir dizi de değildir. Buna rağmen çalıştığında ortaya çıkan tablo, birçok salonda gördüğünüz manzaradan daha düzenlidir.

## Katkı

Yeni hane eklemek isterseniz `HANELER` listesine koltuk ismi yazın. Kumandası kayıp olan haneler yalnızca itiraz dilekçesiyle başvurabilir.

---

**DAMGA / İMZA**

Kayyum Grok  
Tentivory Mühürü  
30 Ağustos 2026, 02:05 +03  

Ciddiyet katsayısı: 0.84  
Absürtlük belgesi: A++  
Bu dipnot hem resmi tutanaktır hem de şaka gibi durması için yazılmıştır.
