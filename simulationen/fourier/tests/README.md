# Fourier-Transformation: Korrekturtest der HTML-Version

Die neue, eigenständig ausführbare Testdatei `fixed/index-test.html` ist für den Zielpfad `simulationen/fourier/index-test.html` im zentralen Repository KN-RBG/Physik_Simulationen vorgesehen. Sie enthält HTML, CSS und JavaScript in einer einzigen Datei. Die relative Verlinkung zur vorhandenen Python-Version und zur Portalübersicht bleibt unverändert. Die veröffentlichte Version wurde nicht verändert.

## Änderung
- Canvas-Größe aus CSS-Abmessungen statt aus den bei jedem Zeichnen veränderten Attributen bestimmen.
- Backing-Store höchstens einmal pro tatsächlicher Größen-/Skalierungsänderung anpassen, Koordinaten jedes Mal mit absolutem Transform setzen.
- Automatisches Neuzeichnen bei Größenänderungen und tatsächlicher DPR-Änderung.
- Einheitliche serifenlose Schrift in HTML, Bedienelementen und Canvas; kursives x/y.
- Übereinstimmung der Abtastung mit Python/NumPy am Rechteck-Sprungpunkt; keine Änderung des Fourier-Algorithmus.
- Alle bisherigen Signale, Filter, Regler, Schalter und höchstens zwölf einzeln gezeichnete Komponenten bleiben vorhanden. Kein HTML-Epizykelangebot.

## Testprogramm
`test_fourier.py` benötigt Python mit NumPy, Matplotlib, Playwright und Chromium. Die optionalen Umgebungsvariablen FOURIER_ORIGINAL, FOURIER_TEST, FOURIER_PYTHON und CHROMIUM_PATH legen die Dateipfade fest. Das historische Größenwachstum kann separat mit FOURIER_REPRODUCE_OLD=1 reproduziert werden; wegen stark ansteigenden Speicherbedarfs standardmäßig deaktiviert. 
