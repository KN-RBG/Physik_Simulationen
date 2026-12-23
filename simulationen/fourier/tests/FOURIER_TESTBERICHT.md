# Testbericht – HTML-Simulation Fourier-Transformation
Stand: 23.12.2026 · Testversion, noch keine offizielle Veröffentlichung

## Fehler und Korrektur

Der gemeldete Darstellungsfehler wurde in einem realen Chromium-Browser mit 1362 × 696 CSS-Pixeln und Geräte-Pixelfaktor 1,25 reproduziert. Die alte Canvas-Funktion verwendete die HTML-Attribute width/height als Ausgangsgröße und schrieb anschließend die mit dem Pixelfaktor multiplizierten Werte wieder in diese Attribute. Dadurch wuchsen die internen Zeichenflächen bei jeder Neuzeichnung erneut: oben von 1063 über 1329, 1661, 2076, 2595, 3244 auf 4055 Pixel Breite, unten von 1625 auf 6200 Pixel. Achsen verschwanden, Kurven wurden blass und fragmentiert. Die Vorher-Aufnahme zeigt diese frühe Fehlerstufe.

Die neue Funktion bestimmt die sichtbare CSS-Größe unabhängig von den internen Canvas-Pixeln, setzt die korrekte Pixeldichte und Transformation absolut und reagiert auf tatsächliche Layout- und DPR-Änderungen. DPR ist wie zuvor auf 2,5 begrenzt. Schriftfamilie in Canvas, Steuerelementen und Text ist einheitlich serifenlos, x und y kursiv. Die bisherige Gestaltung und die drei Diagramme bleiben erhalten.

Die Fourier-Rechnung blieb unverändert. Eine einzelne Abtaststelle am Rechteck-Sprung x = π wurde an die bestehende Python/NumPy-Abtastung angepasst (Index 800); zuvor wählten JS und Python unterschiedliche Seiten des Sprungs durch Rundungsreihenfolge. Die neue Version verwendet denselben Abtastschritt wie NumPy. Das Frequenzspektrum, die Filter und die maximal zwölf einzeln dargestellten Komponenten bleiben erhalten. Die Epizykel bleiben ausschließlich Python vorbehalten.

## Tatsächlich durchgeführt

- Historische Fehlerreproduktion: 1/1 erwartete Fehlerbeobachtung.
- Endgültiger Kandidat: **53/53 automatisierte Prüfgruppen bestanden**. Separater abschließender Smoke-Test ebenfalls bestanden.
- 168 numerische Zustände: 4 Signalarten, 6 Reihenlängen (1, 5, 11, 12, 25, 50), 7 Filter-/Grenzfrequenzkombinationen. Abgleich mit alter HTML-Rechnung und der tatsächlichen Berechnung der vorhandenen Python-Version.
- Maximale absolute Abweichungen zur Python-Version: Signal 1,11 · 10⁻¹⁶, komplexe Koeffizienten 2,84 · 10⁻¹⁴, Rekonstruktion 2,04 · 10⁻¹³, RMS-Abweichung 5,69 · 10⁻¹⁴. Sämtliche physikalisch relevanten Harmonischen stimmen überein. 30 Fälle mit Unterschieden in der Auswahl rein numerischer Nullanteile, davon 20 mit unterschiedlicher Anzahl; Ursache: FFT in Python gegenüber direkter DFT in JavaScript. Kein messbarer Einfluss auf die Kurven; keine neue algorithmische Filterregel eingeführt.
- Reale Regler-/Tasteninteraktionen: Signalwahl, Plus/Minus einschließlich Grenzen 1 und 50, Tief-/Hochpass, Grenze, unabhängige Anzeige aller Kurventypen, maximal zwölf Einzelkomponenten.
- 9 Kombinationen aus Viewport/Pixelfaktor, jeweils 24 Neuzeichnungen (216 insgesamt). Getestete Pixelfaktoren 1, 1,25, 1,5, 2, 2,5, 3. Auflösungen 1362 × 696, 1000 × 690, 1920 × 1080, 390 × 844. Keine Größenvervielfachung und kein horizontaler Überlauf. Bei kleineren Fenstern sind Inhalte vertikal scrollbar.
- Live-Wechsel vier Fenstergrößen, drei DPR-Wechsel und CSS-Zoom 100, 125 und 150 Prozent.
- Tatsächlicher Offline-Start aus HTML-Datei; keine externen Ressourcen, keine Browser-Konsolenwarnungen, keine JavaScript-Fehler.
- Tatsächlicher Python-Download aus einer lokalen Kopie der Repository-Verzeichnisstruktur per HTTP: Datei bytegenau identisch zum Original. Link zur Portalübersicht unverändert.
- Visuelle Prüfung der Screenshots vorher/nachher, mit 1362 × 696 / 1,25 und weiteren Auflösungen; lesbare Achsen, Legenden, Kurven und einheitliche serifenlose Schrift.

## Noch ausstehend

Persönlicher Test auf dem Windows-Unterrichts-PC bzw. im konkret verwendeten Browser (die automatisierte Umgebung war Linux/Chromium mit emulierten Windows-Pixelfaktoren). Produktive GitHub-Dateien und Python-Datei wurden nicht geändert; Live-Pages-Deployment ist nicht Bestandteil der lokalen Prüfung. Bei statischer Suche nach der konkreten fehlerhaften Kombination aus width/height-Attribut und DPR-Vergrößerung wurde in den übrigen lokalen Repository-Kopien kein weiteres Vorkommen gefunden; dies ist keine vollständige Browserprüfung aller anderen Simulationen.

Prüfprogramm: test_fourier.py; Ergebnisse: fourier-tests.log, fourier-results.json; historische Fehlerreproduktion: fourier-original-repro.log.

Geprüfter SHA-256 der vollständigen eigenständig lauffähigen HTML-Datei: b2f2ac40510f46fd2c108ad4821d756200f4061c45111ad02a6115e759a6e60d.

**Empfohlener nächster Schritt:** Korrigierte HTML-Testversion auf dem betroffenen Windows-PC persönlich prüfen und bei erfolgreicher Darstellung zur offiziellen Veröffentlichung freigeben.
