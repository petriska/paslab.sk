---
title: "Časová kalibrácia DRS4 V4 pomocou ADALM-Pluto"
date: 2026-12-06
draft: true
tags:
  - DRS4
  - kalibrácia
  - QtPALS
  - ADALM-Pluto
summary: "Pracovný koncept: prečo je sínus z Pluto pri 100 MHz na DRS4 skreslený a prečo sa na kalibráciu šírok ciel hodí skôr pásmo okolo 300 MHz."
translationKey: post-drs4-pluto
---

Dosky DRS4 V3 a V4 nemajú prepínateľný referenčný oscilátor 133 MHz, ktorý má verzia V5. Časovú základňu V4 preto treba kalibrovať iným signálom. Tieto poznámky sú o sínuse z ADALM-Pluto. Sú to pracovné postrehy na doplnenie, nie uzavretý postup.

## Prečo je 100 MHz na DRS4 skreslené

Pri 100 MHz vyzerá sínus z Pluto na DRS4 zdeformovane. Harmonické zložky a parazitné produkty Pluto spadajú do šírky pásma DRS4, približne 700 MHz, a doska ich preto zaznamená.

Na osciloskope s pásmom 180 MHz ten istý signál vyzerá čistejšie, lebo osciloskop vyššie zložky odreže. Rozdiel nie je v tom, že by DRS4 sínus pokazila. DRS4 ich prepustí, osciloskop nie.

## Vyššia frekvencia

Okolo 300 MHz je sínus na DRS4 čistý. Ďalšie harmonické už ležia nad pásmom dosky, takže ich DRS4 nevidí.

## Vzorky na periódu

Na lokálnu kalibráciu šírky vzorkovacej cely sa hodí strmý priechod nulou. Pri vzorkovaní 5,12 GS/s je počet vzoriek na periódu vzorkovacia frekvencia delená frekvenciou sínusu:

| Frekvencia | Výpočet | Vzorky na periódu |
| --- | --- | --- |
| 200 MHz | 5,12 GS/s / 200 MHz | 25,6 |
| 300 MHz | 5,12 GS/s / 300 MHz | 17,1 |

Pásmo 200–300 MHz je na tento účel rozumný rozsah. Horný koniec, okolo 300 MHz, dáva zhruba 16–17 vzoriek na periódu a priechod nulou je strmý. Pri 200 MHz je vzoriek na periódu viac (25,6); číslo 16–17 sa týka horného konca pásma, nie celej šírky intervalu.

## Ďalší krok

Ďalší krok je tabuľka absolútnej časovej korekcie pre jednotlivé cely. Zatiaľ nie je hotová.

{{< todo >}}Martin: overte frekvencie, ktoré sa reálne merali, doplňte zapojenie a grafy a uveďte vetvu kódu. Čísla v tabuľke sú len prepočet 5,12 GS/s delený frekvenciou sínusu. Pred zverejnením zmažte v hlavičke `draft: true`.{{< /todo >}}
