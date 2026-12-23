# Öffentliche Python-Versionen

Hier liegen **separate Kopien** der Python-Programme für den Unterricht. Die ursprünglichen Entwicklungs-Repositories bleiben in ihrer bisherigen Sichtbarkeit und werden **nicht** automatisch öffentlich.

Die Dateien sind auf offensichtliche Zugangsdaten und externe Projektdatei-Abhängigkeiten gesichtet worden. **Ein vollständiger grafischer Funktionstest auf Schulgeräten steht aus.** Diese Kopien sind eigenständig: Änderungen an den privaten Originalen werden nicht automatisch übernommen.

## Herunterladen und starten

1. Python 3 auf dem Rechner installieren.
2. Die gewünschte `.py`-Datei über das Physik-Simulationsportal herunterladen.
3. Ein Terminal in dem Download-Ordner öffnen.
4. Die passenden Pakete installieren, z. B. `python -m pip install numpy matplotlib`.
5. Das Programm mit `python dateiname.py` starten.

Unter Windows kann anstelle von `python` der Python-Starter `py` verwendet werden. Für die GUI-Versionen muss Python mit Tkinter installiert sein; unter Windows ist das normalerweise der Fall.

## Dateien und Bibliotheken

| Programm | Datei | Zusätzliche Pakete |
| --- | --- | --- |
| Gegenläufige Wellen | `wellenueberlagerung/Ueberlagerung_Wellen.py` | numpy, matplotlib |
| Zeigerdiagramm | `zeigerdiagramm/zeigerdiagramm.py` | numpy, matplotlib |
| Elektrische Feldlinien | `elektrische-feldlinien/elektrische_feldlinien.py` | numpy, matplotlib |
| Gleichlaufende Wellen | `gleichlaufende-wellen/gleichlaufende_wellen.py` | numpy, matplotlib; sounddevice für optionale Tonwiedergabe |
| Interferenz am Mehrfachspalt | `mehrfachspalt/Mehrfachspalt_GUI.py` | numpy, matplotlib |
| Federschwerependel | `federschwerependel/federschwerependel_animation.py` | numpy, matplotlib |
| LC-Schwingkreis und Federpendel | `schwingkreis-vergleich/schwingkreis_vergleich.py` | numpy, matplotlib |
| Fourier 1D | `fourier/Fourier_1D_GUI.py` | numpy, matplotlib |
| Fourier Demo | `fourier/Fourier_Demo_GUI.py` | numpy, matplotlib |
| Motorkennlinie | `motorkennlinie/Kennlinie_Schieberegler.py` | numpy, matplotlib |

Für das **Sternbilder-/LED-Modell** wird zunächst noch kein öffentlicher Python-Download angeboten, da es zusätzliche Pakete, Datenabfragen und Ausgabedateien benötigt. Das prüfen wir gesondert.

## Veröffentlichungsprozess

1. Im privaten Entwicklungsprojekt Änderungen fertigstellen.
2. Code auf Zugangsdaten, lokale Pfade und Abhängigkeiten prüfen.
3. Lokal ausführen und Funktionen testen.
4. Freigegebene Fassung hierher kopieren.
5. Portal-Metadaten sowie gegebenenfalls erforderliche Hilfsdateien aktualisieren.

Diese öffentlichen Dateien sind keine automatische Spiegelung der privaten Repositories.

Die Python-Datei der Simulation 04 [Bewegungsgleichungen harmonischer Schwingungen](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/04_bewegungsgleichungen/bewegungsgleichungen.py) wird direkt aus dem öffentlichen Kapitel-Repository `Physik_Mechanische_Schwingungen` verlinkt (Pakete: numpy, matplotlib). Es ist keine zusätzliche Kopie im Download-Verzeichnis nötig.

Die Python-Datei der Simulation 05 [Periodendauer und Richtgröße](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/05_periodendauer_richtgroesse/periodendauer_richtgroesse.py) wird direkt aus dem öffentlichen Kapitel-Repository `Physik_Mechanische_Schwingungen` verlinkt (Python 3 mit Tkinter, NumPy und Matplotlib). Keine zusätzliche Kopie erforderlich.

Die Python-Dateien der Simulationen 06–08 werden direkt aus dem öffentlichen Kapitel-Repository `Physik_Mechanische_Schwingungen` verlinkt (Python 3 mit Tkinter, NumPy und Matplotlib):

- [Fadenpendel](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/06_fadenpendel/fadenpendel.py)
- [Horizontaler Federschwinger](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/07_horizontaler_federschwinger/horizontaler_federschwinger.py)
- [Energie bei harmonischen Schwingungen](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/08_energie/energie.py)

Die Python-Datei der Simulation 09 wird direkt aus dem öffentlichen Kapitel-Repository `Physik_Mechanische_Schwingungen` verlinkt (Python 3 mit Tkinter, NumPy und Matplotlib):

- [Gedämpfte Schwingungen](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/09_gedaempfte_schwingungen/gedaempfte_schwingungen.py)

Die Python-Datei der Simulation 10 wird direkt aus dem öffentlichen Kapitel-Repository `Physik_Mechanische_Schwingungen` verlinkt (Python 3 mit Tkinter, NumPy und Matplotlib):

- [Erzwungene Schwingungen und Resonanz](https://kn-rbg.github.io/Physik_Mechanische_Schwingungen/simulationen/10_erzwungene_schwingungen/erzwungene_schwingungen.py)

Die freigegebene Python-Version der Simulation EM04 [Erzwungene elektromagnetische Schwingungen und Resonanz](https://kn-rbg.github.io/Physik_Elektromagnetische_Schwingungen/simulationen/04_erzwungene_schwingungen/erzwungene_schwingungen.py) steht direkt über die öffentliche GitHub-Pages-Adresse des Kapitelprojekts zur Verfügung (Python 3 mit Tkinter, NumPy und Matplotlib). Keine zusätzliche Kopie im Download-Verzeichnis erforderlich.

EM01–03 werden direkt vom Kapitelprojekt heruntergeladen:

- [Freier elektromagnetischer Schwingkreis](https://kn-rbg.github.io/Physik_Elektromagnetische_Schwingungen/simulationen/01_freier_schwingkreis/freier_schwingkreis.py)
- [Vergleich mechanischer und elektromagnetischer Schwingungen](https://kn-rbg.github.io/Physik_Elektromagnetische_Schwingungen/simulationen/02_schwingkreis_federpendel/vergleich.py)
- [Gedämpfter elektromagnetischer Schwingkreis](https://kn-rbg.github.io/Physik_Elektromagnetische_Schwingungen/simulationen/03_gedaempfter_schwingkreis/gedaempfter_schwingkreis.py)

Der frühere Python-Download des Schwingkreisvergleichs bleibt unverändert erreichbar.

## Mechanische Wellen: freigegebene Kapitelversionen

Die Python-Dateien werden unmittelbar aus den öffentlichen GitHub-Pages-Adressen des Kapitelprojekts heruntergeladen. Die bisherigen Kopien bleiben weiterhin erreichbar.

- 01 [Die Welle als wandernde Störung](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/01_wandernde_stoerung/welle_als_wandernde_stoerung.py)
- 02 [Zeitliche und räumliche Darstellung harmonischer Wellen](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/02_harmonische_welle/harmonische_wellen.py)
- 03 [Überlagerung gegenläufiger Einzelstörungen](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/03_einzelstoerungen/gegenlaeufige_einzelstoerungen.py)
- 04 [Gleichlaufende Wellen: Interferenz und Schwebung](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/04_gleichlaufende_wellen/gleichlaufende_wellen.py)
- 05 [Stehende Wellen durch gegenläufige Wellen](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/05_stehende_wellen/Ueberlagerung_Wellen.py)
- 06 [Reflexion am festen und losen Ende](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/06_reflexion_wellenende/reflexion_wellenende.py)
- 07 [Reflexion an zwei Enden – Eigenschwingungen](https://kn-rbg.github.io/Physik_Simulationen/downloads/python/reflexion-zwei-enden/reflexion_zwei_enden.py) (Bestand)
- 08 [Schallwellen und Eigenschwingungen von Luftsäulen](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/08_schallwellen_luftsaeulen/schallwellen_luftsaeulen.py)
- 09 [Akustischer Dopplereffekt](https://kn-rbg.github.io/Physik_Mechanische_Wellen/simulationen/09_dopplereffekt/09_Akustischer_Dopplereffekt.py)
