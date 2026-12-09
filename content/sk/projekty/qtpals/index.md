---
title: QtPALS
translationKey: project-qtpals
summary: "Softvér v Qt na meranie doby života pozitrónov s evaluačnou doskou DRS4."
featured: true
weight: 10
status: active
area: PALS
hardware:
  - DRS4 V3
  - DRS4 V4
  - DRS4 V5
capabilities:
  - Časovanie CFD
  - Kalibrácia
branches:
  - master
  - mqtt
  - quadro
  - trojdetektor
sourceLabel: SourceForge
sourceURL: "https://sourceforge.net/projects/qtpals/"
downloadURL: "https://sourceforge.net/projects/qtpals/files/"
screenshots:
  - src: "/images/qtpals/qtpals-main.png"
    alt: "QtPALS – hlavné okno: spektrum dôb života pozitrónov (histogram T3, log. škála) z DRS4 počas prebiehajúceho merania."
    caption: "QtPALS – hlavné okno: spektrum dôb života pozitrónov (histogram T3, log. škála) z DRS4 počas prebiehajúceho merania."
  - src: "/images/qtpals/qtpals-scope.png"
    alt: "QtPALS – záložka Scope: priebehy signálov z fotonásobičov Hamamatsu v trojdetektorovej aparatúre (Ch1 štart, Ch2 a Ch3 stop)."
    caption: "QtPALS – záložka Scope: priebehy signálov z fotonásobičov Hamamatsu v trojdetektorovej aparatúre (Ch1 štart, Ch2 a Ch3 stop)."
  - src: "/images/qtpals/qtpals-s1-pulse-shape.png"
    alt: "QtPALS – záložka S1: 2D histogram tvaru impulzov pre voliteľný filter tvaru impulzu (pulse shape filter)."
    caption: "QtPALS – záložka S1: 2D histogram tvaru impulzov pre voliteľný filter tvaru impulzu (pulse shape filter)."
docsPath: "/dokumentacia/qtpals"
---

QtPALS je aplikácia v Qt na spektroskopiu doby života pozitrónov (PALS). Meria s evaluačnými doskami DRS4 vo verziách V3, V4 a V5. Súčasťou programu je časovanie CFD (constant fraction discriminator) a kalibrácia. QtPALS ponúka voliteľný filter tvaru impulzu (pulse shape filter).

Na SourceForge je projekt zhrnutý ako softvér v Qt na meranie doby života pozitrónov. Určuje čas medzi dvoma impulzmi na [evaluačnej doske DRS4](http://www.psi.ch/drs/evaluation-board). Časový rozdiel sa ukladá do histogramu a vyhodnocuje sa v iných programoch, napríklad LT alebo PALSFit. Popis uvádza zostavu s 2, 3 alebo 4 detektormi. Vstupy dosky sú: Ch1 — štartovací detektor 1274 keV, Ch2 — stop detektor 511 keV, Ch3 — druhý stop detektor 511 keV, Ch4 — vstup externého triggera. Po firmware FPGA externý trigger netreba.

Zdrojový kód je verejný git. Prehliadač kódu je na <https://sourceforge.net/p/qtpals/code/> a ukazuje vetvu `master` a značku `v2026.12.1`. Klonovanie:

```
git clone https://git.code.sf.net/p/qtpals/code qtpals
```

README v tom strome uvádza licenciu GNU GPL, len verzia 3 (GPL-3.0-only). Na stránke súborov je inštalátor pre Windows x64, vrátane `QtPALS-2026.12.1-x64-setup.exe`.

{{< todo >}}Jednou vetou doplňte obsah vetiev `master`, `mqtt`, `quadro` a `trojdetektor`.{{< /todo >}}
