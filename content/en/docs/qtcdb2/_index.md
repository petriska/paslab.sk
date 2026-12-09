---
title: QtCDB2
translationKey: docs-qtcdb2
summary: "Coincidence Doppler broadening of the positron annihilation line. SourceForge status: Beta."
weight: 20
group: programs
---

QtCDB2 is rewritten software for coincidence Doppler broadening of the positron annihilation line. Compared with the older QtCDB, it does not need an external trigger chain. It is based on the Qt and Qwt libraries. The binaries need an Adlink PCI-9820 or another Adlink DAQ based on wd-dask. Correct operation needs an HPGe preamplifier gain of 500 mV/MeV. It does trapezoidal filtering of the pulses and energy calibration.

{{< figure src="/images/qtcdb2/qtcdb2-scope-trapezoid.png" alt="QtCDB2 – Scope tab: left and right detector pulses after trapezoidal filtering." caption="QtCDB2 – Scope tab: left and right detector pulses after trapezoidal filtering." >}}

{{< figure src="/images/qtcdb2/qtcdb2-1d-energy.png" alt="QtCDB2 – 1D tab: energy spectra with energy calibration." caption="QtCDB2 – 1D tab: energy spectra with energy calibration." >}}

SourceForge lists development status 4 – Beta and the GNU General Public License version 3.0 (GPLv3).

Project: <https://sourceforge.net/projects/qtcdb2/>

{{< todo >}}Add the processing steps and how QtCDB2 differs from cdbtools.{{< /todo >}}
