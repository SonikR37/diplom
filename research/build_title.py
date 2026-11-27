"""Fill the university's title-page template with verified plan details."""

from pathlib import Path

from docx import Document


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "skils/gost-lab-report/templates/title_pages/finu_vkr.docx"
OUTPUT = ROOT / "Титульный лист ВКР.docx"

# Blank lines indicate details that are absent from the approved plan/template.
FIELDS = {
    "FACULTY": "Факультет «Высшая школа управления»",
    "TOPIC": "Формирование и реализация региональной политики в сфере развития туризма на примере Алтайского края",
    "PROGRAMME": "____________________________",
    "SPECIALIZATION": "____________________________",
    "GROUP": "________________",
    "STUDENT_NAME": "Рижук София Ростиславовна",
    "TEACHER_TITLE": "к.э.н., доцент",
    "TEACHER_NAME": "И. А. Пекова",
    "YEAR": "202_",
}


def replace_in_paragraph(paragraph):
    for run in paragraph.runs:
        for key, value in FIELDS.items():
            run.text = run.text.replace("{{" + key + "}}", value)


def main():
    doc = Document(TEMPLATE)
    for paragraph in doc.paragraphs:
        replace_in_paragraph(paragraph)
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    replace_in_paragraph(paragraph)
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    main()
