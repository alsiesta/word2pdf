from pathlib import Path
from docx2pdf import convert


def main() -> None:
    root_dir = Path(__file__).resolve().parent
    input_dir = root_dir / "input_dir"
    output_dir = root_dir / "output_dir"

    if not input_dir.is_dir():
        raise SystemExit(f"Eingabeordner existiert nicht: {input_dir}")

    output_dir.mkdir(parents=True, exist_ok=True)

    docx_files = sorted(input_dir.glob("*.docx"))
    if not docx_files:
        raise SystemExit("Keine .docx Dateien im Eingabeordner gefunden.")

    for docx_path in docx_files:
        convert(str(docx_path), str(output_dir))


if __name__ == "__main__":
    main()
