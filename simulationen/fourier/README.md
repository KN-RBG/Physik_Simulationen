# Fourier-Transformation: 1D-Signalanalyse

## 1. Eindimensionale Fourier-Demo (Python und HTML)

Die am 23.12.2026 persönlich geprüfte und freigegebene [HTML-Version](https://kn-rbg.github.io/Physik_Simulationen/simulationen/fourier/index.html) ist vollständig in `index.html` enthalten und ohne externe Ressourcen lauffähig. Die Vorlage ist `KN-RBG/Fourier_Transformation/Fourier_1D_GUI.py`.

- Signale: Sinus, Rechteck, Dreieck, Sägezahn.
- 1600 äquidistante Abtastpunkte im Intervall 0 ≤ x < 2π.
- Bis zu 50 harmonische Komponenten; Auswahl der stärksten nichtkonstanten harmonischen Anteile aus dem einseitigen DFT-Satz, anschließend Frequenzfilter. Der Gleichanteil bleibt analog zu Python erhalten.
- Unabhängige Checkboxen: Originalsignal, Fourier-Summe, Einzelkomponenten (max. 12).
- Filter: Alle, Tiefpass und Hochpass, Grenzfrequenz 1–50. Bei Alle ist der Grenzfrequenzregler deaktiviert.
- Diagramme: Signal mit Fourier-Näherung, Frequenzspektrum, Komponenten und Summe. Anzeige der Anzahl aktiver Anteile und RMS-Abweichung.
- Beim Rechtecksignal wird das Gibbs-Phänomen sichtbar.

Die Korrektur behebt das mit Bildschirm-Pixelfaktor > 1 bei Neuzeichnungen auftretende Aufblähen der Canvas-Backing-Stores. Die Signalabtastung am Rechteck-Sprung wurde an Python angepasst, der Fourier-Algorithmus und die Bedienelemente blieben erhalten. Einheitliche serifenlose Schrift, kursives x/y und dynamische Anpassung der Diagrammauflösung.

Die historischen modularen Dateien `fourier1d.js` und `style.css` werden von keiner HTML-Einstiegsseite mehr geladen; die freigegebene eigenständige Fassung ist maßgeblich. `index-test.html` bleibt als unveränderter Nachweis der persönlich geprüften Version erhalten.

## 2. Fourier-Epizykel und Wortkonturen (nur Python)

Die separate Simulation verwendet `KN-RBG/Fourier_Transformation/Fourier_Demo_GUI.py`. Wortkonturen werden über Fourier-Epizykel rekonstruiert. Benötigt Python, Tkinter, NumPy und Matplotlib. Keine HTML-Version und kein QR-Code für Epizykel.

## Links und QR-Code

- [Fourier-1D im Browser](https://kn-rbg.github.io/Physik_Simulationen/simulationen/fourier/index.html)
- [Python-Download Fourier 1D](https://kn-rbg.github.io/Physik_Simulationen/downloads/python/fourier/Fourier_1D_GUI.py)
- [Python-Download Fourier-Epizykel](https://kn-rbg.github.io/Physik_Simulationen/downloads/python/fourier/Fourier_Demo_GUI.py)
- Der vorhandene QR-Code `assets/qr/fourier.svg` verweist weiterhin unverändert auf die öffentliche HTML-Adresse.

## Entwicklung und Qualitätssicherung

**Status: HTML-Korrektur persönlich freigegeben und veröffentlicht.** Vor Veröffentlichung wurden 53/53 automatisierte Prüfgruppen einschließlich 168 numerischer Python-/HTML-Vergleichszustände bestanden. Getestet wurden alle Bedienelemente, 9 Kombinationen aus Fenstergröße und Pixelfaktor, Live-Größen- und DPR-Wechsel, Offline-Betrieb sowie der relative Python-Download. Der Nutzer hat die Testversion persönlich geprüft.

[Testbericht](tests/FOURIER_TESTBERICHT.md) · [Testprogramm und Reproduktion](tests/README.md).

SHA-256 der freigegebenen HTML-Datei: `b2f2ac40510f46fd2c108ad4821d756200f4061c45111ad02a6115e759a6e60d`.
