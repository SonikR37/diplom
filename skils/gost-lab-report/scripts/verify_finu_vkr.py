#!/usr/bin/env python3
"""Check machine-verifiable FinU VКR layout rules in a built DOCX."""

import re
import sys
import zipfile
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def check(label, condition, detail):
    print(f"[{'PASS' if condition else 'FAIL'}] {label}: {detail}")
    return bool(condition)


def main(path):
    ok = True
    with zipfile.ZipFile(path) as z:
        doc = ET.fromstring(z.read("word/document.xml"))
        styles = ET.fromstring(z.read("word/styles.xml"))
        document_xml = z.read("word/document.xml").decode("utf-8")
        footnotes_xml = z.read("word/footnotes.xml").decode("utf-8") if "word/footnotes.xml" in z.namelist() else ""
        footer_xmls = [z.read(n).decode("utf-8") for n in z.namelist()
                       if re.fullmatch(r"word/footer\d+\.xml", n)]
        header_xmls = [z.read(n).decode("utf-8") for n in z.namelist()
                       if re.fullmatch(r"word/header\d+\.xml", n)]

    sect = list(doc.iter(W + "sectPr"))[-1]
    mar = sect.find(W + "pgMar")
    header = int(mar.get(W + "header", "-1"))
    footer = int(mar.get(W + "footer", "-1"))
    ok &= check("колонтитулы", abs(header - 1134) <= 3 and abs(footer - 709) <= 3,
                f"{header}/{footer} twips; требуется 2/1,25 см")
    ok &= check("титул без номера", sect.find(W + "titlePg") is not None,
                "включён отдельный первый колонтитул")
    ok &= check("номер страницы внизу", any("PAGE" in x and 'w:val="center"' in x
                                             for x in footer_xmls),
                "поле PAGE в центрированном нижнем колонтитуле")
    ok &= check("без номера сверху", not any("PAGE" in x for x in header_xmls),
                "верхний колонтитул не содержит поля PAGE")

    style = next((s for s in styles.findall(W + "style")
                  if s.get(W + "styleId") == "FootnoteText"), None)
    size = None
    line = None
    if style is not None:
        rpr = style.find(W + "rPr")
        ppr = style.find(W + "pPr")
        if rpr is not None and rpr.find(W + "sz") is not None:
            size = rpr.find(W + "sz").get(W + "val")
        if ppr is not None and ppr.find(W + "spacing") is not None:
            line = ppr.find(W + "spacing").get(W + "line")
    ok &= check("стиль сносок", size == "20" and line == "240",
                f"FootnoteText: {size} полупунктов, интервал {line}; требуется 10 пт и 1,0")
    if "footnoteReference" in document_xml:
        ok &= check("сноски сохранены", bool(re.search(r'<w:footnote\b[^>]*w:id="[1-9]\d*"', footnotes_xml)),
                    "ссылки в тексте и записи в footnotes.xml")

    paragraphs = ["".join(t.text or "" for t in p.iter(W + "t")) for p in doc.iter(W + "p")]
    full_text = "\n".join(paragraphs)
    ok &= check("титульный лист", "Финансовый университет" in full_text and
                "Выпускная квалификационная работа" in full_text,
                "найдены реквизиты из бланка")
    appendix_heads = [p.strip() for p in paragraphs if p.strip().lower().startswith("приложение ")]
    bad = [p for p in appendix_heads if not re.fullmatch(r"Приложение\s+№\s*\d+", p, re.IGNORECASE)]
    ok &= check("числовые приложения", not bad, f"некорректные заголовки: {bad}")
    ok &= check("без реферата", not re.search(r"(?m)^РЕФЕРАТ$", full_text),
                "структура без обязательного общего реферата")
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: verify_finu_vkr.py report.docx")
    raise SystemExit(main(sys.argv[1]))
