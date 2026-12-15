"""Refresh the inline TypeScript source in the self-contained HTML entry."""
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
source = (root / "share.tsx").read_text()
artifact = root / "share.html"
html = artifact.read_text()
marker = '<script id="app-source" type="text/plain">\n'
before, after = html.split(marker, 1)
_, tail = after.split("\n    </script>", 1)
if "</script>" in source.lower():
    raise SystemExit("A literal script end tag cannot be embedded in the source.")
expected = before + marker + source + "\n    </script>" + tail
if "--check" in sys.argv:
    if html != expected:
        raise SystemExit("share.html and share.tsx differ. Run python3 build.py.")
else:
    artifact.write_text(expected)
