---
title: QtCDB2
translationKey: project-qtcdb2
summary: "Rewritten Qt software for coincidence Doppler broadening of the positron annihilation line."
weight: 20
status: todo
area: CDB
sourceLabel: SourceForge
sourceURL: "https://sourceforge.net/projects/qtcdb2/"
downloadURL: "https://sourceforge.net/projects/qtcdb2/files/"
screenshots:
  - src: "/images/qtcdb2/qtcdb2-scope-trapezoid.png"
    alt: "QtCDB2 – Scope tab: left and right detector pulses after trapezoidal filtering."
    caption: "QtCDB2 – Scope tab: left and right detector pulses after trapezoidal filtering."
  - src: "/images/qtcdb2/qtcdb2-1d-energy.png"
    alt: "QtCDB2 – 1D tab: energy spectra with energy calibration."
    caption: "QtCDB2 – 1D tab: energy spectra with energy calibration."
docsPath: "/docs/qtcdb2"
---

QtCDB2 is rewritten software for coincidence Doppler broadening of the positron annihilation line. Compared with the older QtCDB, this version does not need an external trigger chain. It is based on the Qt and Qwt libraries. Running the binaries requires an Adlink PCI-9820 or another Adlink DAQ based on wd-dask. Correct operation needs an HPGe preamplifier gain of 500 mV/MeV. It does trapezoidal filtering of the pulses and energy calibration.

SourceForge lists development status 4 – Beta, the GNU General Public License version 3.0 (GPLv3), a Qt user interface, and C++. The intended audience is education and science/research. The listed topics are physics and data visualization. The operating-system category is OS Independent. Published screenshots are captioned Main window, Input histograms, and Calibration histograms.

The source is a public git repository. The code browser is at <https://sourceforge.net/p/qtcdb2/code/> and shows branch `master`. Clone it with:

```
git clone https://git.code.sf.net/p/qtcdb2/code qtcdb2
```

The files page lists Windows installers from 2012 and 2014 (`qtcdb2-x64-installer140822.exe`, `qtcdb2-x64-installer120918.exe`, `qtcdb2-x86-installer120918.exe`).

{{< todo >}}State how QtCDB2 differs from cdbtools.{{< /todo >}}
