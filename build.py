from pathlib import Path
import shutil

SRC, OUT = Path("src"), Path("site")
header = Path("partials/header.html").read_text()
footer = Path("partials/footer.html").read_text()

def parse(path: Path):
    """Parse a page into its frontmatter and body"""
    fm_text, body = path.read_text().split("---", 1)
    fm = {}
    for line in fm_text.splitlines():
        key, value = line.split(":", 1)
        fm[key.strip()] = value.strip()
    return fm, body

##def build_list(section):

shutil.rmtree(OUT, ignore_errors=True)

for path in SRC.rglob("*"):
    if path.is_dir():
        continue
    dest = OUT / path.relative_to(SRC)
    dest.parent.mkdir(parents=True, exist_ok=True)

    if path.suffix != ".html":
        shutil.copy(path, dest)
        continue

    text = path.read_text()
    if text.lstrip().lower().startswith("<!doctype"):
        dest.write_text(text)
        continue

    fm, body = parse(path)
    dest.write_text(header.replace("{{title}}", fm["title"]) + body + footer)
