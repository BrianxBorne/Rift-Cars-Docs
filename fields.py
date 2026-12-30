from pathlib import Path
from pdfrw import PdfReader
import questionary
from questionary import Choice

folders = [Path("Nairobi-Fillable"), Path("Nakuru-Fillable")]

def clean(val):
    s = str(val)
    return s[1:-1] if s.startswith("(") and s.endswith(")") else s.lstrip("/")

pdfs = [p for f in folders for p in sorted(f.rglob("*.pdf"), key=lambda x: str(x).lower())]
choices = [Choice(title=f"[{p.parts[0]}] {p.relative_to(p.parts[0])}", value=str(p)) for p in pdfs] + [Choice(title="Exit", value="exit")]

while True:
    pdf = questionary.select("Select a PDF:", choices=choices).ask()
    if not pdf or pdf == "exit":
        break

    print(f"\n\033[1mFields in {Path(pdf).name}:\033[0m\n")
    for page_num, page in enumerate(PdfReader(pdf).pages, 1):
        for annot in page.Annots or []:
            parent = annot.Parent or annot
            name = clean(annot.T or parent.T)
            ftype = clean(annot.FT or parent.FT)
            if name or ftype:
                print(f"Page {page_num} | Name: {name}, Type: {ftype}")

    print("\n\n")
