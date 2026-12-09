---
title: QtCDB2
translationKey: project-qtcdb2
summary: "Prepísaný softvér v Qt na meranie koincidenčného Dopplerovho rozšírenia anihilačnej čiary pozitrónov."
weight: 20
status: todo
area: CDB
sourceLabel: SourceForge
sourceURL: "https://sourceforge.net/projects/qtcdb2/"
downloadURL: "https://sourceforge.net/projects/qtcdb2/files/"
screenshots:
  - src: "/images/qtcdb2/qtcdb2-scope-trapezoid.png"
    alt: "QtCDB2 – záložka Scope: impulzy z ľavého a pravého detektora po lichobežníkovom (trapezoidal) filtrovaní."
    caption: "QtCDB2 – záložka Scope: impulzy z ľavého a pravého detektora po lichobežníkovom (trapezoidal) filtrovaní."
  - src: "/images/qtcdb2/qtcdb2-1d-energy.png"
    alt: "QtCDB2 – záložka 1D: energetické spektrá s energetickou kalibráciou."
    caption: "QtCDB2 – záložka 1D: energetické spektrá s energetickou kalibráciou."
docsPath: "/dokumentacia/qtcdb2"
---

QtCDB2 je nanovo prepísaný softvér na meranie koincidenčného Dopplerovho rozšírenia anihilačnej čiary pozitrónov. Oproti staršiemu QtCDB táto verzia nepotrebuje reťaz externého triggera. Program je založený na knižniciach Qt a Qwt. Na spustenie bináriek je potrebný DAQ Adlink PCI-9820 alebo iný DAQ Adlink založený na wd-dask. Na správnu činnosť je potrebný zisk predzosilňovača HPGe 500 mV/MeV. Program robí lichobežníkové (trapezoidal) filtrovanie impulzov a energetickú kalibráciu.

SourceForge uvádza stav vývoja 4 – Beta, licenciu GNU GPL verzia 3.0 (GPLv3), rozhranie Qt a jazyk C++. Určené publikum je vzdelávanie a veda/výskum. Uvedené témy sú fyzika a vizualizácia dát. Kategória operačného systému je OS Independent. Uverejnené snímky majú popisy Main window, Input histograms a Calibration histograms.

Zdrojový kód je verejný git. Prehliadač kódu je na <https://sourceforge.net/p/qtcdb2/code/> a ukazuje vetvu `master`. Klonovanie:

```
git clone https://git.code.sf.net/p/qtcdb2/code qtcdb2
```

Stránka súborov uvádza inštalátory pre Windows z rokov 2012 a 2014 (`qtcdb2-x64-installer140822.exe`, `qtcdb2-x64-installer120918.exe`, `qtcdb2-x86-installer120918.exe`).

{{< todo >}}Doplňte, čím sa QtCDB2 líši od cdbtools.{{< /todo >}}
