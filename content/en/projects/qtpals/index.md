---
title: QtPALS
translationKey: project-qtpals
summary: "Qt software for positron lifetime measurement with the DRS4 evaluation board."
featured: true
weight: 10
status: active
area: PALS
hardware:
  - DRS4 V3
  - DRS4 V4
  - DRS4 V5
capabilities:
  - CFD timing
  - Calibration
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
    alt: "QtPALS main window: positron lifetime spectrum (T3 histogram, log scale) from DRS4 during a running measurement."
    caption: "QtPALS main window: positron lifetime spectrum (T3 histogram, log scale) from DRS4 during a running measurement."
  - src: "/images/qtpals/qtpals-scope.png"
    alt: "QtPALS Scope tab: signals from Hamamatsu photomultipliers in the three-detector setup (Ch1 start, Ch2 and Ch3 stops)."
    caption: "QtPALS Scope tab: signals from Hamamatsu photomultipliers in the three-detector setup (Ch1 start, Ch2 and Ch3 stops)."
  - src: "/images/qtpals/qtpals-s1-pulse-shape.png"
    alt: "QtPALS – S1 tab: 2D histogram of pulse shapes for the optional pulse shape filter."
    caption: "QtPALS – S1 tab: 2D histogram of pulse shapes for the optional pulse shape filter."
docsPath: "/docs/qtpals"
---

QtPALS is a Qt application for positron annihilation lifetime spectroscopy (PALS). It uses DRS4 evaluation boards, versions V3, V4, and V5. The program includes CFD (constant fraction discriminator) timing and calibration. QtPALS offers an optional pulse shape filter.

On SourceForge the project summary is “Qt software for positron lifetime measurement.” It measures the time between two pulses on the [DRS4 evaluation board](http://www.psi.ch/drs/evaluation-board). The time difference is stored in a histogram and evaluated in other programs such as LT or PALSFit. The description names a 2-, 3-, or 4-detector PALS setup. The DRS4 inputs listed there are: Ch1 — start detector, 1274 keV; Ch2 — 511 keV stop detector 1; Ch3 — 511 keV stop detector 2; Ch4 — external trigger input. After the FPGA firmware, an external trigger is not required.

The source is a public git repository. The code browser is at <https://sourceforge.net/p/qtpals/code/> and shows branch `master` and tag `v2026.12.1`. Clone it with:

```
git clone https://git.code.sf.net/p/qtpals/code qtpals
```

The README in that tree states the license as the GNU GPL, version 3 only (GPL-3.0-only). The files page publishes a Windows x64 installer, including `QtPALS-2026.12.1-x64-setup.exe`.

{{< todo >}}Add one sentence on what the `master`, `mqtt`, `quadro`, and `trojdetektor` branches contain.{{< /todo >}}
