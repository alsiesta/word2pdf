# Word DOCX zu PDF

Ein kleines Python-Tool, das alle .docx Dateien aus dem Ordner input_dir in PDFs umwandelt und die Ergebnisse in output_dir ablegt.

## Voraussetzungen

- Windows
- Microsoft Word (für die DOCX→PDF Konvertierung)
- Python 3.8+

## Setup

1) Virtuelle Umgebung anlegen

python -m venv .venv

2) Aktivieren (PowerShell)

.venv\Scripts\Activate.ps1

3) Abhängigkeiten installieren

pip install -r requirements.txt

## Nutzung

1) Lege die .docx Dateien in den Ordner input_dir (im Projekt-Root).
2) Starte das Skript:

python word_to_pdf.py

3) Die PDFs liegen danach in output_dir.

## Hinweise

- input_dir muss existieren. output_dir wird automatisch angelegt.
- Es werden nur .docx Dateien im input_dir verarbeitet.
