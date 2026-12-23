# Fourier-Transformation: Korrekturtest der HTML-Version

Die persönlich freigegebene und veröffentlichte Datei `../index.html` ist bytegleich mit der historischen Testfassung `../index-test.html`. Sie enthält HTML, CSS und JavaScript in einer einzigen Datei. Die relative Verlinkung zur vorhandenen Python-Version und zur Portalübersicht bleibt unverändert. Der Testbericht dokumentiert den Stand vor der Freigabe.

## Änderung
- Canvas-Größe aus CSS-Abmessungen statt aus den bei jedem Zeichnen veränderten Attributen bestimmen.
- Backing-Store höchstens einmal pro tatsächlicher Größen-/Skalierungsänderung anpassen, Koordinaten jedes Mal mit absolutem Transform setzen.
- Automatisches Neuzeichnen bei Größenänderungen und tatsächlicher DPR-Änderung.
- Einheitliche serifenlose Schrift in HTML, Bedienelementen und Canvas; kursives x/y.
- Übereinstimmung der Abtastung mit Python/NumPy am Rechteck-Sprungpunkt; keine Änderung des Fourier-Algorithmus.
- Alle bisherigen Signale, Filter, Regler, Schalter und höchstens zwölf einzeln gezeichnete Komponenten bleiben vorhanden. Kein HTML-Epizykelangebot.

## Testprogramm
`test_fourier.py` benötigt Python mit NumPy, Matplotlib, Playwright und Chromium. Die optionalen Umgebungsvariablen FOURIER_ORIGINAL, FOURIER_TEST, FOURIER_PYTHON und CHROMIUM_PATH legen die Dateipfade fest. Das historische Größenwachstum kann separat mit FOURIER_REPRODUCE_OLD=1 reproduziert werden; wegen stark ansteigenden Speicherbedarfs standardmäßig deaktiviert. 

Nach Veröffentlichung verweist `../index.html` bereits auf die korrigierte Fassung. Für den historischen Originalvergleich die alte Version aus Commit `68f446130224fd685df21d17da4d5d8f65de6a4f` (Dateien `simulationen/fourier/index.html`, `fourier1d.js` und `style.css` in einem gemeinsamen Ordner) bereitstellen und FOURIER_ORIGINAL auf deren index.html setzen. FOURIER_TEST zeigt auf die geprüfte Fassung.
