"""Single-column, selectable-text resume template."""

from functools import partial
from html import escape
from pathlib import Path
from subprocess import check_output
from urllib.parse import urljoin

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import HRFlowable, KeepTogether, Paragraph, SimpleDocTemplate


def render(resume, output, page_size=A4):
    family = "Liberation Sans"
    for face, weight in [("Resume", "Regular"), ("Resume-Bold", "Bold")]:
        path = check_output(["fc-match", "-f", "%{file}", f"{family}:style={weight}"], text=True)
        if Path(path).name != f"LiberationSans-{weight}.ttf":
            raise RuntimeError("Install Liberation Sans and fontconfig before building the resume PDF.")
        pdfmetrics.registerFont(TTFont(face, path))
    pdfmetrics.registerFontFamily("Resume", normal="Resume", bold="Resume-Bold")
    body = ParagraphStyle("Body", fontName="Resume", fontSize=10.5, leading=12.8,
                          textColor=HexColor("#202124"), spaceAfter=2)
    name = ParagraphStyle("Name", parent=body, fontName="Resume-Bold",
                          fontSize=24, leading=28, spaceAfter=2)
    heading = ParagraphStyle("Heading", parent=body, fontName="Resume-Bold",
                             fontSize=11.5, leading=14, spaceBefore=7, spaceAfter=2,
                             keepWithNext=True)
    project_title = ParagraphStyle("Project", parent=body, fontName="Resume-Bold",
                                   spaceBefore=6, keepWithNext=True)
    detail = ParagraphStyle("Detail", parent=body, fontSize=9.5, leading=12)
    role = ParagraphStyle("Role", parent=body, fontSize=11, leading=13)
    skill_line = ParagraphStyle("Skill", parent=body, spaceAfter=3)
    credential_line = ParagraphStyle("Credential", parent=detail, spaceAfter=4)
    context = ParagraphStyle("Context", parent=detail, keepWithNext=True)
    bullet_style = ParagraphStyle("Bullet", parent=body, leftIndent=10,
                                  bulletIndent=1, bulletFontName="Resume")

    blocks = []
    content_width = page_size[0] - 34 * mm - 12

    def add(markup, style=body, bullet=None):
        blocks.append(Paragraph(markup, style, bulletText=bullet))

    def section(title):
        add(title, heading)
        rule = HRFlowable(width="100%", thickness=0.45, color=HexColor("#aeb0b3"),
                                 spaceAfter=3)
        rule.keepWithNext = True
        blocks.append(rule)

    def link(label, url):
        return f'<link href="{escape(urljoin(resume["website"], url), quote=True)}"><u>{escape(label)}</u></link>'

    add(escape(resume["name"]), name)
    add(escape(resume["title"]), role)
    contacts = {item["label"]: item["url"] for item in resume["contacts"]}
    email = contacts["Email"]
    github = contacts["GitHub"]
    website = resume["website"]
    add("  |  ".join([link(email.removeprefix("mailto:"), email),
                      link(github.removeprefix("https://").rstrip("/"), github),
                      link(website.removeprefix("https://"), website)]), detail)

    section("Summary")
    add(escape(resume["summary"]))

    section("Education")
    education = resume["education"]
    add(f'<b>{escape(education["institution"])}</b> | {escape(education["status"])}')
    add(escape(education["degree"]))

    section("Technical Skills")
    for skill in resume["skills"]:
        add(f'<b>{escape(skill["label"])}:</b> {escape(skill["description"])}', skill_line)

    section("Selected Projects")
    for project in resume["projects"]:
        if not project["include_in_pdf"]:
            continue
        start = len(blocks)
        add(escape(project["title"]), project_title)
        add(escape(project["context"]), context)
        for bullet in project["bullets"]:
            add(escape(bullet), bullet_style, "•")
        pdf_links = [item for item in project.get("links", []) if item.get("include_in_pdf")]
        if pdf_links:
            add(" | ".join(link(item["label"], item["url"]) for item in pdf_links), detail)

        entry = blocks[start:]
        height = sum(p.wrap(content_width, 1000)[1] + p.getSpaceBefore() + p.getSpaceAfter()
                     for p in entry)
        if height <= 100:
            blocks[start:] = [KeepTogether(entry)]

    section("Certifications & Achievements")
    selected = (item for item in resume["credentials"] if item.get("pdf_order") is not None)
    for item in sorted(selected, key=lambda item: item["pdf_order"]):
        title = link(item["title"], item["verification"]) if item.get("verification") else escape(item["title"])
        dates = item.get("issued") or ""
        if item.get("expires"):
            dates = f'{dates} (valid through {item["expires"]})' if dates else f'Valid through {item["expires"]}'
        issuer = item["issuer"].split(" · ")[0]
        classification = None if item.get("omit_pdf_classification") else item["classification"]
        metadata = " · ".join(filter(None, [issuer, classification, dates]))
        add(f'<b>{title}</b><br/>{escape(metadata)}', credential_line)


    document = SimpleDocTemplate(
        str(output), pagesize=page_size, leftMargin=17 * mm, rightMargin=17 * mm,
        topMargin=17 * mm, bottomMargin=17 * mm, title=f'{resume["name"]} - Resume',
        author=resume["name"], subject="Information technology resume",
        creator="", producer="",
    )
    document.build(blocks, canvasmaker=partial(Canvas, initialFontName="Resume"))
