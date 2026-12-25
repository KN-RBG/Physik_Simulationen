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
| Interferenz am Mehrfachspalt (historische Fassung; weiterhin verfügbar) | `mehrfachspalt/Mehrfachspalt_GUI.py` | numpy, matplotlib |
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

## Elektromagnetische Wellen: freigegebene Kapitelversionen

Alle elf Python-Dateien werden unmittelbar aus den öffentlichen GitHub-Pages-Adressen des Kapitelprojekts heruntergeladen. Keine zusätzlichen Kopien im zentralen Download-Verzeichnis erforderlich.

- 01 [Exkurs – Halbleiter und pn-Übergang](https://kn-rbg.github.io/Physik_elektromagnetische_Wellen/simulationen/01_halbleiter_pn_uebergang/halbleiter_pn_uebergang.py)
- 02 [Exkurs – Der Transistor als Schalter und Verstärker](https://kn-rbg.github.io/Physik_elektromagnetische_Wellen/simulationen/02_transistor/transistor.py)
- 03 [Elektromagnetische Schwingungen durch Rückkopplung](https://kn-rbg.github.io/Physik_elektromagnetische_Wellen/simulationen/03_rueckkopplung/rueckkopplung.py)
- 04 [Vom geschlossenen Schwingkreis zum Dipol](https://kn-rbg.github.io/Physik_elektromagnetische_Wellen/simulationen/04_schwingkreis_dipol/vom_schwingkreis_zum_dipol.py)
- 05 [Hertzscher Dipol: Ladungs- und Stromverteilung](https://kn-rbg.github.io/Physik_elektromagnetische_Wellen/simulationen/05_hertzscher_dipol/05_Hertzscher_Dipol.py)
- 06 [Zeitlich veränderliche Felder und Maxwellgleichungen](https://kn-rbg.github.io/Physik_elektromagnetische_Wellen/simulationen/06_maxwellgleichungen/maxwellgleichungen.py)
- 07 [Ausbreitung elektromagnetischer Wellen](https://kn-rbg.github.io/Physik_elektromagnetische_Wellen/simulationen/07_em_wellenausbreitung/ausbreitung.py)
- 08 [Mikrowellenversuche: Reflexion, Transmission und Brechung](https://kn-rbg.github.io/Physik_elektromagnetische_Wellen/simulationen/08_mikrowellenversuche/mikrowellenversuche.py)
- 09 [Polarisation elektromagnetischer Wellen](https://kn-rbg.github.io/Physik_elektromagnetische_Wellen/simulationen/09_polarisation/polarisation.py)
- 10 [RFID und NFC](https://kn-rbg.github.io/Physik_elektromagnetische_Wellen/simulationen/10_rfid_nfc/rfid_nfc.py)
- 11 [Amplituden- und Frequenzmodulation](https://kn-rbg.github.io/Physik_elektromagnetische_Wellen/simulationen/11_modulation/11_AM_FM.py)

## Interferenz: freigegebene Kapitelversionen

Alle 14 aktuellen Python-Dateien werden unmittelbar aus den öffentlichen GitHub-Pages-Adressen des Kapitelprojekts heruntergeladen. Die historische Mehrfachspalt-Datei bleibt verfügbar und unverändert.

- 13 [Gangunterschied zweier Punktquellen](https://kn-rbg.github.io/Physik_Interferenz/simulationen/13_gangunterschied/gangunterschied.py)
- 01 [Interferenz im Raum](https://kn-rbg.github.io/Physik_Interferenz/simulationen/01_interferenz_im_raum/interferenz_im_raum.py)
- 02 [Huygenssches Prinzip und Beugung](https://kn-rbg.github.io/Physik_Interferenz/simulationen/02_huygens_beugung/huygens_beugung.py)
- 03 [Interferenz am Einzel-, Doppel- und Mehrfachspalt](https://kn-rbg.github.io/Physik_Interferenz/simulationen/03_mehrfachspalt/mehrfachspalt.py)
- 14 [Doppelspalt – Einhüllende und fehlende Ordnungen](https://kn-rbg.github.io/Physik_Interferenz/simulationen/14_doppelspalt_einhuellende/doppelspalt_einhuellende.py)
- 04 [Gitterspektren und Auflösungsvermögen](https://kn-rbg.github.io/Physik_Interferenz/simulationen/04_gitterspektren/gitterspektren.py)
- 05 [Michelson-Interferometer](https://kn-rbg.github.io/Physik_Interferenz/simulationen/05_michelson_interferometer/michelson_interferometer.py)
- 06 [Wellenoptik, Fermat und Cornu-Spirale](https://kn-rbg.github.io/Physik_Interferenz/simulationen/06_cornu_fermat/cornu_fermat.py)
- 07 [Räumliche und zeitliche Kohärenz des Lichts](https://kn-rbg.github.io/Physik_Interferenz/simulationen/07_kohaerenz/kohaerenz.py)
- 08 [Interferenz an dünnen Schichten](https://kn-rbg.github.io/Physik_Interferenz/simulationen/08_duenne_schichten/duenne_schichten.py)
- 09 [Polarisation des Lichts](https://kn-rbg.github.io/Physik_Interferenz/simulationen/09_lichtpolarisation/lichtpolarisation.py)
- 10 [Dispersion am Prisma im Vergleich zum Gitter](https://kn-rbg.github.io/Physik_Interferenz/simulationen/10_dispersion/dispersion.py)
- 11 [Röntgenspektrum](https://kn-rbg.github.io/Physik_Interferenz/simulationen/11_roentgenspektrum/roentgenspektrum.py)
- 12 [Bragg-Reflexion und Debye-Scherrer](https://kn-rbg.github.io/Physik_Interferenz/simulationen/12_bragg_debye_scherrer/bragg_debye_scherrer.py)

## Atom- und Quantenphysik: freigegebene Kapitelversionen

Alle 19 aktuellen Python-Dateien werden unmittelbar aus den öffentlichen GitHub-Pages-Adressen des Kapitelprojekts heruntergeladen. Dies vermeidet zusätzliche Kopien oder veraltete Fassungen.

- 01 [Schwarzkörperstrahlung – Planck, Wien und Rayleigh-Jeans](https://kn-rbg.github.io/Physik_Atom_Quanten/simulationen/01_schwarzkoerperstrahlung/schwarzkoerperstrahlung.py)
- 02 [Hallwachs-Versuch](https://kn-rbg.github.io/Physik_Atom_Quanten/simulationen/02_hallwachs/hallwachs.py)
- 03 [Äußerer Photoeffekt – Gegenspannung und Haltepotential](https://kn-rbg.github.io/Physik_Atom_Quanten/simulationen/03_photoeffekt/photoeffekt.py)
- 04 [Compton-Effekt](https://kn-rbg.github.io/Physik_Atom_Quanten/simulationen/04_compton/compton.py)
- 05 [Elektronenbeugung und de-Broglie-Wellenlänge](https://kn-rbg.github.io/Physik_Atom_Quanten/simulationen/05_elektronenbeugung/elektronenbeugung.py)
- 06 [Doppelspaltexperiment mit Quantenobjekten](https://kn-rbg.github.io/Physik_Atom_Quanten/simulationen/06_quanten_doppelspalt/quanten_doppelspalt.py)
- 07 [Welcher-Weg-Information und Quantenradierer](https://kn-rbg.github.io/Physik_Atom_Quanten/simulationen/07_quantenradierer/quantenradierer.py)
- 08 [Mach-Zehnder-Interferometer und wechselwirkungsfreie Messung](https://kn-rbg.github.io/Physik_Atom_Quanten/simulationen/08_mach_zehnder/mach_zehnder.py)
- 09 [Orts-Impuls-Unbestimmtheitsrelation](https://kn-rbg.github.io/Physik_Atom_Quanten/simulationen/09_unbestimmtheitsrelation/unbestimmtheitsrelation.py)
- 10 [Korrelation, Verschränkung und Bell-Ungleichung](https://kn-rbg.github.io/Physik_Atom_Quanten/simulationen/10_quantenkorrelation/quantenkorrelation.py)
- 11 [Wasserstoff-Linienspektren und Bohrs Atommodell](https://kn-rbg.github.io/Physik_Atom_Quanten/simulationen/11_wasserstoffspektrum/wasserstoffspektrum.py)
- 12 [Franck-Hertz-Versuch](https://kn-rbg.github.io/Physik_Atom_Quanten/simulationen/12_franck_hertz/franck_hertz.py)
- 13 [Unendlich hoher Potentialtopf und Eigenfunktionen](https://kn-rbg.github.io/Physik_Atom_Quanten/simulationen/13_potentialtopf/potentialtopf.py)
- 14 [Numerische Schrödinger-Lösung – Wasserstoff](https://kn-rbg.github.io/Physik_Atom_Quanten/simulationen/14_wasserstoff_schroedinger/wasserstoff_schroedinger.py)
- 15 [Wasserstofforbitale](https://kn-rbg.github.io/Physik_Atom_Quanten/simulationen/15_wasserstofforbitale/wasserstofforbitale.py)
- 16 [Elektronenkonfiguration und Übergangsregeln](https://kn-rbg.github.io/Physik_Atom_Quanten/simulationen/16_elektronenkonfiguration/elektronenkonfiguration.py)
- 17 [Laser – Absorption, Emission und Besetzungsinversion](https://kn-rbg.github.io/Physik_Atom_Quanten/simulationen/17_laser_quantenmodell/laser_quantenmodell.py)
- 18 [Qubit, Superposition und Quantengatter](https://kn-rbg.github.io/Physik_Atom_Quanten/simulationen/18_qubit_quantengatter/qubit_quantengatter.py)
- 19 [Quantenkryptografie – BB84](https://kn-rbg.github.io/Physik_Atom_Quanten/simulationen/19_bb84/bb84.py)
