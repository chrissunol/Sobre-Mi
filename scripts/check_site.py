from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent

class SiteParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.references = []
        self.duplicates = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if "id" in values:
            identifier = values["id"]
            if identifier in self.ids:
                self.duplicates.append(identifier)
            self.ids.add(identifier)
        for key in ("href", "src"):
            if key in values and values[key]:
                self.references.append(values[key])

parser = SiteParser()
parser.feed((ROOT / "index.html").read_text(encoding="utf-8"))
errors = [f"ID duplicado: {identifier}" for identifier in parser.duplicates]
for reference in parser.references:
    url = urlsplit(reference)
    if url.scheme or url.netloc:
        continue
    if url.path and not (ROOT / url.path).exists():
        errors.append(f"Archivo inexistente: {reference}")
    elif not url.path and url.fragment and url.fragment not in parser.ids:
        errors.append(f"Ancla inexistente: {reference}")
if errors:
    print("\n".join(errors))
    raise SystemExit(1)
print(f"OK: {len(parser.references)} referencias y {len(parser.ids)} identificadores verificados.")
