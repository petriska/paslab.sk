---
title: QtCDB2
translationKey: docs-qtcdb2
summary: "Meranie koincidenčného Dopplerovho rozšírenia anihilačnej čiary. Stav na SourceForge: Beta."
weight: 20
group: programs
---

QtCDB2 je prepísaný softvér na meranie koincidenčného Dopplerovho rozšírenia anihilačnej čiary pozitrónov. Oproti staršiemu QtCDB nepotrebuje reťaz externého triggera. Je založený na knižniciach Qt a Qwt. Binárky potrebujú DAQ Adlink PCI-9820 alebo iný DAQ Adlink založený na wd-dask. Na správnu činnosť je potrebný zisk predzosilňovača HPGe 500 mV/MeV. Program robí lichobežníkové (trapezoidal) filtrovanie impulzov a energetickú kalibráciu.

{{< figure src="/images/qtcdb2/qtcdb2-scope-trapezoid.png" alt="QtCDB2 – záložka Scope: impulzy z ľavého a pravého detektora po lichobežníkovom (trapezoidal) filtrovaní." caption="QtCDB2 – záložka Scope: impulzy z ľavého a pravého detektora po lichobežníkovom (trapezoidal) filtrovaní." >}}

{{< figure src="/images/qtcdb2/qtcdb2-1d-energy.png" alt="QtCDB2 – záložka 1D: energetické spektrá s energetickou kalibráciou." caption="QtCDB2 – záložka 1D: energetické spektrá s energetickou kalibráciou." >}}

SourceForge uvádza stav vývoja 4 – Beta a licenciu GNU GPL verzia 3.0 (GPLv3).

Projekt: <https://sourceforge.net/projects/qtcdb2/>

{{< todo >}}Doplňte postup spracovania a čím sa QtCDB2 líši od cdbtools.{{< /todo >}}
