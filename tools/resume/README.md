# Build the web resume and PDF

From the repository root, with the project's Ruby gems installed, install uv,
fontconfig, and Liberation Sans. Then run:

```sh
bash tools/resume/build.sh
python3 -m http.server 4000 --bind 127.0.0.1 --directory _site
```

Open http://127.0.0.1:4000/resume/. After a content edit, rerun the build in
another terminal and refresh. The build runs Jekyll first, then generates and
validates the PDF inside the output directory. GitHub Actions uses the same
command before validating and uploading the site. Running Jekyll by itself
does not generate the PDF.

On NixOS, run the same commands inside a `nix shell nixpkgs#ruby_3_3`
environment after installing the project's Ruby gems and PDF font prerequisites.

## Update the content

Edit `_data/resume.json` and rerun the build. Array order controls the web
display. All credential records appear in the archive, `featured` controls
the linked highlights, and an integer `pdf_order` selects and orders PDF
credentials. Use `null` for archive-only credentials in the PDF selection.
Leave unknown issue dates and optional expiration or verification fields null.
Keep credential IDs stable and provide descriptive alternative text for images.

The `ctf_achievements` block feeds the CTF section on the web and in the PDF; each item's `credential_id` links to its certificate card in the archive, so keep those IDs matching.

All projects appear on the web. Set `include_in_pdf` on a project and on any
of its evidence links to control PDF inclusion. Root-relative evidence links
are resolved against the public website for PDF readers. Keep the PDF template
free of manually duplicated resume content. Its dependency lock can be updated
with `uv lock --script tools/resume/generate-pdf.py`.
