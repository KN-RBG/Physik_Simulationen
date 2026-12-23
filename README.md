# Physik_Simulationen
	Interaktive Physik-Simulationen für den Unterricht – Python und HTML

## Pflege des Simulationskatalogs

Nach jeder fertiggestellten Simulation bzw. Aktualisierung einer öffentlichen Version wird der zentrale Katalog `daten/simulationen.json` unmittelbar mit den aktuellen Python- und HTML-Links abgeglichen. Der QR-Code als SVG unter `assets/qr/` muss auf die aktuelle HTML-Adresse zeigen. Die sichtbare Kachel, beide Links, QR-Anzeige und QR-Download nach Veröffentlichung prüfen. Bestehende IDs und alte Browser-URLs für Arbeitsblätter erhalten bzw. auf aktuelle Version weiterleiten. Keine Duplikate oder veralteten Kacheln. Python-Erprobungen können bis zur HTML-Veröffentlichung auf der jeweiligen Projektübersicht bleiben.


Die Themenzuordnung folgt den eigenständigen Kapiteln Elektrisches Feld, Magnetisches Feld, Induktion, Mechanische Schwingungen, Mechanische Wellen, Elektromagnetische Schwingungen und Elektromagnetische Wellen. Kategorien im Themenfilter, in `assets/app.js` und in `daten/simulationen.json` konsistent halten. Elektromagnetische Schwingungen und Elektromagnetische Wellen sind seit 23.12.2026 eigenständige, unabhängig auswählbare Themengebiete. „Schwingkreis und Federpendel“ ist Elektromagnetische Schwingungen zugeordnet. Unter Elektromagnetische Wellen wird bis zur ersten Veröffentlichungsfreigabe „Simulationen in Vorbereitung“ angezeigt; bestehende Adressen, Python-Downloads und QR-Codes bleiben unverändert.

## Mechanische Schwingungen (23.12.2026)

Die Karten stehen in Unterrichtsreihenfolge: 01 Federschwerependel – Grundlagen, 02 Sinus- und Cosinusfunktionen, 03 Zeigerdiagramm, 04 Bewegungsgleichungen harmonischer Schwingungen, 05 Periodendauer und Richtgröße, 06 Fadenpendel, 07 Horizontaler Federschwinger, 08 Energie bei harmonischen Schwingungen, 09 Gedämpfte Schwingungen, 10 Erzwungene Schwingungen und Resonanz; anschließend Fourier-Transformation und Fourier-Epizykel (Vertiefungen). Simulation 04 ist nach persönlichem HTML-Praxistest freigegeben. [HTML-Version](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/04_bewegungsgleichungen/simulation.html) und [Python-Download](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/04_bewegungsgleichungen/bewegungsgleichungen.py) verweisen auf die kanonischen Dateien im Kapitel-Repository; der neue QR-Code liegt unter `assets/qr/bewegungsgleichungen.svg`. Bestehende URLs und Karten bleiben erhalten.

Simulation 05 ist nach persönlicher Python- und HTML-Freigabe seit 23.12.2026 veröffentlicht. [HTML-Version](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/05_periodendauer_richtgroesse/simulation.html) und [Python-Download](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/05_periodendauer_richtgroesse/periodendauer_richtgroesse.py) verweisen direkt auf die kanonischen Dateien des Kapitel-Repositories; der QR-Code befindet sich unter `assets/qr/periodendauer-richtgroesse.svg`.

Die Simulationen 06–08 sind seit 23.12.2026 nach ausdrücklicher Freigabe veröffentlicht. Kanonische HTML- und Python-Dateien im Kapitel-Repository, unabhängige QR-Codes unter `assets/qr/`:

- Fadenpendel: [HTML](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/06_fadenpendel/simulation.html) · [Python](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/06_fadenpendel/fadenpendel.py) · `assets/qr/fadenpendel.svg`
- Horizontaler Federschwinger: [HTML](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/07_horizontaler_federschwinger/simulation.html) · [Python](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/07_horizontaler_federschwinger/horizontaler_federschwinger.py) · `assets/qr/horizontaler-federschwinger.svg`
- Energie bei harmonischen Schwingungen: [HTML](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/08_energie/simulation.html) · [Python](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/08_energie/energie.py) · `assets/qr/energie-harmonische-schwingungen.svg`

Simulation 09 ist seit 23.12.2026 nach ausdrücklicher Freigabe veröffentlicht. Kanonische HTML- und Python-Dateien im Kapitel-Repository, unabhängige QR-Codes unter `assets/qr/`:

- Gedämpfte Schwingungen: [HTML](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/09_gedaempfte_schwingungen/simulation.html) · [Python](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/09_gedaempfte_schwingungen/gedaempfte_schwingungen.py) · `assets/qr/gedaempfte-schwingungen.svg`

Simulation 10 ist seit 23.12.2026 nach ausdrücklicher Freigabe veröffentlicht. Kanonische HTML- und Python-Dateien im Kapitel-Repository, unabhängige QR-Codes unter `assets/qr/`:

- Erzwungene Schwingungen und Resonanz: [HTML](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/10_erzwungene_schwingungen/simulation.html) · [Python](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/10_erzwungene_schwingungen/erzwungene_schwingungen.py) · `assets/qr/erzwungene-schwingungen.svg`

## Fourier-Transformation (23.12.2026)

Die korrigierte, eigenständige [HTML-Version](https://kn-rbg.github.io/Physik_Simulationen/simulationen/fourier/index.html) der 1D-Fourier-Signalanalyse ist nach persönlicher Prüfung freigegeben. Der Canvas-Skalierungsfehler ist behoben; 53/53 Prüfgruppen bestanden, darunter 168 numerische Vergleichszustände. [Python-Download](https://kn-rbg.github.io/Physik_Simulationen/downloads/python/fourier/Fourier_1D_GUI.py), bestehende Katalogadresse und QR-Code bleiben unverändert. Fourier-Epizykel und Wortkonturen werden weiterhin separat ausschließlich als Python-Version angeboten. [Dokumentation](simulationen/fourier/README.md).

## Elektromagnetische Schwingungen (23.12.2026)

Alle vier Simulationen sind persönlich freigegeben und offiziell veröffentlicht, in Unterrichtsreihenfolge:

- 01 – Freier elektromagnetischer Schwingkreis: [HTML](https://kn-rbg.github.io/Physik_Elektromagnetische_Schwingungen/simulationen/01_freier_schwingkreis/simulation.html) · [Python](https://kn-rbg.github.io/Physik_Elektromagnetische_Schwingungen/simulationen/01_freier_schwingkreis/freier_schwingkreis.py) · QR-Code `assets/qr/freier-elektromagnetischer-schwingkreis.svg`
- 02 – Vergleich mechanischer und elektromagnetischer Schwingungen: [HTML](https://kn-rbg.github.io/Physik_Elektromagnetische_Schwingungen/simulationen/02_schwingkreis_federpendel/simulation.html) · [Python](https://kn-rbg.github.io/Physik_Elektromagnetische_Schwingungen/simulationen/02_schwingkreis_federpendel/vergleich.py) · QR-Code `assets/qr/schwingkreis-vergleich.svg`
- 03 – Gedämpfter elektromagnetischer Schwingkreis: [HTML](https://kn-rbg.github.io/Physik_Elektromagnetische_Schwingungen/simulationen/03_gedaempfter_schwingkreis/simulation.html) · [Python](https://kn-rbg.github.io/Physik_Elektromagnetische_Schwingungen/simulationen/03_gedaempfter_schwingkreis/gedaempfter_schwingkreis.py) · QR-Code `assets/qr/gedaempfter-elektromagnetischer-schwingkreis.svg`
- 04 – Erzwungene elektromagnetische Schwingungen und Resonanz: [HTML](https://kn-rbg.github.io/Physik_Elektromagnetische_Schwingungen/simulationen/04_erzwungene_schwingungen/simulation.html) · [Python](https://kn-rbg.github.io/Physik_Elektromagnetische_Schwingungen/simulationen/04_erzwungene_schwingungen/erzwungene_schwingungen.py) · QR-Code `assets/qr/erzwungene-elektromagnetische-schwingungen.svg`

Die bisherige Browser-Adresse und der QR-Code von „Schwingkreis und Federpendel“ bleiben erhalten. Die alte Adresse leitet zur neuen kanonischen Simulation 02 weiter; die Portalkarte erscheint nur einmal. Die alte Python-Datei bleibt weiterhin direkt erreichbar. Elektromagnetische Wellen werden erst nach ausdrücklicher Veröffentlichungsfreigabe ergänzt.

## Mechanische Wellen (23.12.2026)

Alle acht neuen bzw. überarbeiteten Simulationen sind persönlich freigegeben; MW07 bleibt unverändert. Alle neun Karten sind in Unterrichtsreihenfolge eingeordnet. 542/542 Offline-Browserprüfgruppen der acht Entwicklungsfassungen bestanden.

- 01 – Die Welle als wandernde Störung: [HTML](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/01_wandernde_stoerung/simulation.html) · [Python](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/01_wandernde_stoerung/welle_als_wandernde_stoerung.py) · QR-Code `assets/qr/wandernde-stoerung.svg`
- 02 – Zeitliche und räumliche Darstellung harmonischer Wellen: [HTML](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/02_harmonische_welle/simulation.html) · [Python](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/02_harmonische_welle/harmonische_wellen.py) · QR-Code `assets/qr/harmonische-wellen.svg`
- 03 – Überlagerung gegenläufiger Einzelstörungen: [HTML](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/03_einzelstoerungen/simulation.html) · [Python](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/03_einzelstoerungen/gegenlaeufige_einzelstoerungen.py) · QR-Code `assets/qr/gegenlaeufige-einzelstoerungen.svg`
- 04 – Gleichlaufende Wellen: Interferenz und Schwebung: [HTML](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/04_gleichlaufende_wellen/simulation.html) · [Python](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/04_gleichlaufende_wellen/gleichlaufende_wellen.py) · QR-Code `assets/qr/gleichlaufende-wellen.svg`
- 05 – Stehende Wellen durch gegenläufige Wellen: [HTML](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/05_stehende_wellen/simulation.html) · [Python](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/05_stehende_wellen/Ueberlagerung_Wellen.py) · QR-Code `assets/qr/wellenueberlagerung.svg`
- 06 – Reflexion am festen und losen Ende: [HTML](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/06_reflexion_wellenende/simulation.html) · [Python](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/06_reflexion_wellenende/reflexion_wellenende.py) · QR-Code `assets/qr/reflexion-wellenende.svg`
- 07 – Reflexion an zwei Enden – Eigenschwingungen: [HTML](https://kn-rbg.github.io/Physik_Simulationen/simulationen/reflexion-zwei-enden/index.html) · [Python](https://kn-rbg.github.io/Physik_Simulationen/downloads/python/reflexion-zwei-enden/reflexion_zwei_enden.py) · QR-Code `assets/qr/reflexion-zwei-enden.svg` (Bestand unverändert)
- 08 – Schallwellen und Eigenschwingungen von Luftsäulen: [HTML](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/08_schallwellen_luftsaeulen/simulation.html) · [Python](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/08_schallwellen_luftsaeulen/schallwellen_luftsaeulen.py) · QR-Code `assets/qr/schallwellen-luftsaeulen.svg`
- 09 – Akustischer Dopplereffekt: [HTML](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/09_dopplereffekt/simulation.html) · [Python](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/09_dopplereffekt/09_Akustischer_Dopplereffekt.py) · QR-Code `assets/qr/akustischer-dopplereffekt.svg`

Die bisherigen Browser-Adressen und QR-Codes für Gleichlaufende Wellen, Wellenüberlagerung und Reflexion am Wellenende bleiben als Weiterleitungen zur aktuellen kanonischen Fassung erhalten. Frühere Python-Downloads sowie ursprüngliche Repositories bleiben unverändert erreichbar.
