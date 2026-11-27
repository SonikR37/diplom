#!/usr/bin/env python3
"""Recreate the local FinU VКR templates from the supplied official blank."""

from copy import deepcopy
from pathlib import Path
from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

SKILL = Path(__file__).resolve().parent.parent
PROJECT = SKILL.parents[1]
SOURCE = PROJECT / "Шаблон титульный лист.DOCX"


def replace(paragraph, text):
    if paragraph.runs:
        paragraph.runs[0].text = text
        for run in paragraph.runs[1:]:
            run.text = ""
    else:
        paragraph.add_run(text)


def main():
    if not SOURCE.exists():
        raise SystemExit(f"Missing source title page: {SOURCE}")
    doc = Document(SOURCE)
    # Preserve the university blank's own typeface and spacing. The merger
    # imports the body Normal style, so title paragraphs need an isolated copy.
    title_style = deepcopy(doc.styles["Normal"]._element)
    title_style.set(qn("w:styleId"), "TitleNormalFinU")
    title_style.attrib.pop(qn("w:default"), None)
    title_style.find(qn("w:name")).set(qn("w:val"), "Title Normal FinU")
    doc.styles.element.append(title_style)
    for p in doc.paragraphs:
        p.style = "Title Normal FinU"
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    p.style = "Title Normal FinU"

    p = doc.paragraphs
    replace(p[5], "{{FACULTY}}")
    replace(p[15], "на тему «{{TOPIC}}»")
    replace(p[17], "Направление подготовки {{PROGRAMME}}")
    replace(p[19], "{{SPECIALIZATION}}")
    replace(p[31], "Москва – {{YEAR}} г.")
    cells = [row.cells[-1] for row in doc.tables[0].rows]
    for idx, value in [(1, "{{GROUP}}"), (2, "{{STUDENT_NAME}}"),
                       (3, "Руководитель {{TEACHER_TITLE}}"),
                       (4, "{{TEACHER_NAME}}")]:
        replace(cells[idx].paragraphs[0], value)
        for hint in cells[idx].paragraphs[1:]:
            hint._element.getparent().remove(hint._element)
    replace(cells[6].paragraphs[0],
            "Заведующий кафедрой к.э.н., доцент\n___________________ О.В. Панина\n«_____» _____________ {{YEAR}} г.")
    for stale in cells[6].paragraphs[1:]:
        stale._element.getparent().remove(stale._element)
    # The supplied blank uses filler paragraphs and explanatory labels. After
    # filling fields, those fillers push the signature date onto page two.
    for idx in (6, 16, 18, 20, 25, 26, 27, 28, 29, 30):
        p[idx]._element.getparent().remove(p[idx]._element)
    sec = doc.sections[0]
    sec.left_margin = Cm(3)
    sec.right_margin = Cm(1.5)
    sec.top_margin = Cm(2)
    sec.bottom_margin = Cm(2)
    sec.header_distance = Cm(2)
    sec.footer_distance = Cm(1.25)
    sec.different_first_page_header_footer = True
    for header_p in sec.header.paragraphs:
        header_p.clear()  # the source blank has a PAGE field at the top
    for child in list(sec.header._element):
        if child.tag != qn("w:p"):
            sec.header._element.remove(child)  # PAGE is inside an SDT block
    footer_p = sec.footer.paragraphs[0]
    footer_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    footer_p._p.append(field)
    # Source blank has two default table styles. Keep only one default.
    default_tables = [s for s in doc.styles if s.type == WD_STYLE_TYPE.TABLE
                      and s._element.get(qn("w:default")) == "1"]
    for style in default_tables[1:]:
        style._element.attrib.pop(qn("w:default"), None)
    out = SKILL / "templates" / "title_pages" / "finu_vkr.docx"
    doc.save(out)

    ref = Document(SKILL / "templates" / "reference.docx")
    sec = ref.sections[0]
    sec.header_distance = Cm(2)
    sec.footer_distance = Cm(1.25)
    try:
        foot = ref.styles["Footnote Text"]
    except KeyError:
        foot = None
    if foot is None:
        foot = ref.styles.add_style("Footnote Text", WD_STYLE_TYPE.PARAGRAPH)
    foot.font.name = "Times New Roman"
    foot.font.size = Pt(10)
    foot.paragraph_format.line_spacing = 1
    foot.paragraph_format.first_line_indent = Cm(0)
    toc_heading = ref.styles["UnnumberedHeading1NoTOC"]
    ppr = toc_heading._element.get_or_add_pPr()
    outline = ppr.find(qn("w:outlineLvl"))
    if outline is None:
        outline = OxmlElement("w:outlineLvl")
        ppr.append(outline)
    outline.set(qn("w:val"), "9")
    ref.save(SKILL / "templates" / "reference_finu_vkr.docx")
    print(out)


if __name__ == "__main__":
    main()
