# /// script
# requires-python = ">=3.11"
# dependencies = ["reportlab==4.4.9", "pypdf==6.7.1"]
# ///
"""Typeset the approved resume and validate it before publishing the file."""

import argparse
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from pypdf import PdfReader

from resume_document import render


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path, help="Jekyll output directory")
    parser.add_argument("--data", type=Path, default=Path("_data/resume.json"))
    args = parser.parse_args()
    resume = json.loads(args.data.read_text(encoding="utf-8"))
    if not (args.site / "resume/index.html").is_file():
        parser.error("Build the Jekyll site before generating its PDF.")
    output = args.site / resume["pdf_path"].lstrip("/")
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temporary:
        candidate = Path(temporary) / output.name
        render(resume, candidate)
        reader = PdfReader(candidate, strict=True)
        pages = [page.extract_text().strip() for page in reader.pages]
        if not pages or not all(pages) or resume["name"] not in pages[0]:
            raise ValueError("Resume PDF has missing or unreadable text.")
        os.replace(candidate, output)
    print(f"Generated {output} ({len(pages)} page(s))")


if __name__ == "__main__":
    main()
