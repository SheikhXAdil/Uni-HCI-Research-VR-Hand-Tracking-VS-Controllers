"""Export the Word documents, literature workbook, BibTeX, and supplement."""

import csv
import json
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from docx import Document
from docx.enum.section import WD_SECTION_START
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.shared import Inches, Pt, RGBColor
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter


RESOURCES = Path(__file__).resolve().parent
ROOT = RESOURCES.parent
LITERATURE = RESOURCES / "literature"
WRITING = RESOURCES / "writing"
SUBMISSION = ROOT / "submission"
BLUE = "173D54"
COVER_LOGO = RESOURCES / "local" / "assets" / "pucit-logo.png"


def write_literature_exports():
    with (LITERATURE / "study-extraction.tsv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.reader(source, delimiter="\t"))
    header, *entries = rows
    assert all(len(row) == len(header) for row in entries)
    assert len({row[5].lower() for row in entries}) == len(entries)

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Study comparison"
    sheet.append(header)
    for entry in entries:
        sheet.append([*entry[:2], int(entry[2]), *entry[3:]])
    sheet.freeze_panes = "D2"
    sheet.auto_filter.ref = sheet.dimensions
    for column, width in enumerate((20, 45, 9, 55, 34, 29, 31, 22, 48, 48, 55, 53), 1):
        sheet.column_dimensions[get_column_letter(column)].width = width
    for cell in sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor=BLUE)
        cell.alignment = Alignment(wrap_text=True, vertical="center")
    sheet.row_dimensions[1].height = 27
    for cells in sheet.iter_rows(min_row=2):
        sheet.row_dimensions[cells[0].row].height = 78
        for cell in cells:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            if cell.row % 2 == 0:
                cell.fill = PatternFill("solid", fgColor="EAF2F5")
        for cell, url, label in (
            (cells[5], f"https://doi.org/{cells[5].value}", None),
            (cells[6], cells[6].value, "Open verification source"),
        ):
            cell.hyperlink = url
            cell.style = "Hyperlink"
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            if label:
                cell.value = label
    workbook.save(LITERATURE / "literature-comparison.xlsx")

    proceedings = {"adkins2024", "schaefer2022", "jamalian2022", "xu2022",
                   "voigtantons2020", "kojic2024", "krishna2026"}
    references = []
    for key, authors, year, title, venue, doi, *_ in entries:
        entry_type, venue_field = ("inproceedings", "booktitle") if key in proceedings else ("article", "journal")
        title = title.replace("&", r"\&")
        references.append(
            f"@{entry_type}{{{key},\n"
            f"  author = {{{authors}}},\n"
            f"  title = {{{{{title}}}}},\n"
            f"  {venue_field} = {{{venue}}},\n"
            f"  year = {{{year}}},\n"
            f"  doi = {{{doi}}},\n"
            f"  url = {{https://doi.org/{doi}}}\n}}"
        )
    references.extend([
        """@misc{cubismdata2025,
  author = {Steed, Anthony},
  title = {Cubism Logfiles},
  year = {2025},
  howpublished = {University College London research data repository},
  note = {Version 1, dataset},
  doi = {10.5522/04/29598341.v1}
}""",
        """@article{gilgomez2017,
  author = {Gil-Gómez, José-Antonio and Manzano-Hernández, Pilar and Albiol-Pérez, Sergio and Aula-Valero, Carmen and Gil-Gómez, Hermenegildo and Lozano-Quilis, José-Antonio},
  title = {{USEQ}: A Short Questionnaire for Satisfaction Evaluation of Virtual Rehabilitation Systems},
  journal = {Sensors},
  year = {2017},
  volume = {17},
  pages = {1589},
  doi = {10.3390/s17071589}
}""",
    ])
    (LITERATURE / "references.bib").write_text("\n\n".join(references) + "\n", encoding="utf-8")


def add_formatted_text(paragraph, line):
    for part in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|\[[^\]]+\]\([^)]+\))", line):
        if part.startswith("**"):
            paragraph.add_run(part[2:-2]).bold = True
        elif part.startswith("*"):
            paragraph.add_run(part[1:-1]).italic = True
        elif link := re.fullmatch(r"\[([^\]]+)\]\(([^)]+)\)", part):
            label, url = link.groups()
            hyperlink = OxmlElement("w:hyperlink")
            hyperlink.set(qn("r:id"), paragraph.part.relate_to(url, RT.HYPERLINK, is_external=True))
            run = paragraph.add_run(label)
            run.underline = True
            run.font.color.rgb = RGBColor.from_string(BLUE)
            hyperlink.append(run._element)
            paragraph._element.append(hyperlink)
        elif part:
            paragraph.add_run(part)


def apply_font(style, family, size, bold=False):
    style.font.name = family
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.color.rgb = RGBColor.from_string("000000")
    fonts = style._element.get_or_add_rPr().rFonts
    for attribute in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        fonts.attrib.pop(qn(f"w:{attribute}"), None)


def read_author():
    path = RESOURCES / "local" / "submission-details.json"
    details = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    return details.get("author", ""), details.get("roll_number", ""), details.get("instructor", "")


def new_word_document(title, body_spacing, author, roll_number):
    document = Document()
    section = document.sections[0]
    section.page_width, section.page_height = Inches(8.5), Inches(11)
    section.top_margin = section.bottom_margin = Inches(1)
    section.left_margin = section.right_margin = Inches(1)
    normal = document.styles["Normal"]
    apply_font(normal, "Times New Roman", 12)
    normal.paragraph_format.line_spacing = body_spacing
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.widow_control = True
    for name, size in (("Title", 22), ("Heading 1", 14), ("Heading 2", 12)):
        style = document.styles[name]
        apply_font(style, "Times New Roman", size, bold=True)
        style.font.italic = False
        style.paragraph_format.space_before = Pt(12)
        style.paragraph_format.space_after = Pt(5)
        style.paragraph_format.keep_with_next = True
        style.paragraph_format.line_spacing = 1.15
    caption = document.styles["Caption"]
    apply_font(caption, "Times New Roman", 10.5)
    caption.font.italic = False
    caption.paragraph_format.line_spacing = 1.15
    caption.paragraph_format.space_before = Pt(4)
    caption.paragraph_format.space_after = Pt(6)
    reference = document.styles.add_style("Research Reference", WD_STYLE_TYPE.PARAGRAPH)
    reference.base_style = normal
    reference.paragraph_format.left_indent = Inches(0.35)
    reference.paragraph_format.first_line_indent = Inches(-0.35)
    reference.paragraph_format.line_spacing = 1.15
    reference.paragraph_format.keep_together = True
    document.core_properties.title = title
    document.core_properties.author = author
    document.core_properties.identifier = roll_number
    document.core_properties.subject = "Human–Computer Interaction research project"
    return document


def write_cover(document, title, subtitle, author, roll_number, instructor):
    for text, size, bold, before, after in (
        ("Human–Computer Interaction", 28, False, 42, 10),
        ("Research Project", 24, False, 0, 26),
        (title, 19, True, 0, 10),
        (subtitle, 13, False, 0, 23),
    ):
        cover_line(document, text, size, bold, before, after)
    if COVER_LOGO.is_file():
        crest = document.add_paragraph()
        crest.alignment = WD_ALIGN_PARAGRAPH.CENTER
        crest.paragraph_format.line_spacing = 1
        crest.paragraph_format.space_after = Pt(22)
        crest.add_run().add_picture(str(COVER_LOGO), width=Inches(1.75))
    if author:
        cover_line(document, "Submitted by", 13, True, 0, 7)
        cover_line(document, author, 14, True, 0, 3)
    if roll_number:
        cover_line(document, roll_number, 13, True, 0, 22)
    if instructor:
        cover_line(document, f"Submitted to: {instructor}", 13, True, 0, 8)
    if COVER_LOGO.is_file():
        cover_line(document, "Department of Software Engineering", 12, False, 0, 5)


def cover_line(document, value, size, bold, before, after):
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_before = Pt(before)
    paragraph.paragraph_format.space_after = Pt(after)
    paragraph.paragraph_format.line_spacing = 1.12
    run = paragraph.add_run(value)
    run.font.name = "Calibri"
    run.font.size = Pt(size)
    run.bold = bold


def add_page_numbers(section):
    section.footer.is_linked_to_previous = False
    section.footer_distance = Inches(0.5)
    number = OxmlElement("w:pgNumType")
    number.set(qn("w:start"), "1")
    section._sectPr.insert_element_before(number, "w:cols", "w:formProt", "w:docGrid")
    paragraph = section.footer.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    field.append(paragraph.add_run("1")._element)
    paragraph._element.append(field)


def write_results_table(document, block):
    rows = [
        [cell.strip() for cell in line.strip("|").split("|")]
        for index, line in enumerate(block.splitlines()) if index != 1
    ]
    table = document.add_table(rows=0, cols=len(rows[0]))
    table.style = "Table Grid"
    table.autofit = False
    widths = [Inches(width) for width in (1.18, 1.05, 0.89, 1.07, 1.12, 1.19)]
    for column, width in zip(table.columns, widths):
        column.width = width
    for index, row in enumerate(rows):
        word_row = table.add_row()
        row_properties = word_row._tr.get_or_add_trPr()
        row_properties.append(OxmlElement("w:cantSplit"))
        if index == 0:
            row_properties.append(OxmlElement("w:tblHeader"))
        for column, (cell, value, width) in enumerate(zip(word_row.cells, row, widths)):
            cell.width = width
            paragraph = cell.paragraphs[0]
            paragraph.paragraph_format.line_spacing = 1.08
            paragraph.paragraph_format.space_before = Pt(4)
            paragraph.paragraph_format.space_after = Pt(4)
            paragraph.paragraph_format.keep_with_next = index < len(rows) - 1
            if column >= 2:
                paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            run = paragraph.add_run(value)
            run.font.size = Pt(10.5)
            run.bold = index == 0
            if index == 0:
                shading = OxmlElement("w:shd")
                shading.set(qn("w:fill"), "E9EFF2")
                cell._tc.get_or_add_tcPr().append(shading)


def render_word_blocks(document, source, blocks):
    for block in blocks:
        if block.startswith("#"):
            title = block.lstrip("# ")
            level = len(block) - len(block.lstrip("#")) - 1
            document.add_heading(title, level=level)
        elif block.startswith("|"):
            write_results_table(document, block)
        elif block.startswith("!["):
            image_name = block.split("(", 1)[1].rstrip(")")
            document.add_picture(str((source.parent / image_name).resolve()), width=Inches(6.48))
            document.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
            document.paragraphs[-1].paragraph_format.keep_with_next = True
        elif block.startswith("- "):
            for line in block.splitlines():
                add_formatted_text(document.add_paragraph(style="List Bullet"), line[2:])
        else:
            caption = block.startswith(("**Table ", "**Figure "))
            style = "Caption" if caption else "Research Reference" if re.match(r"^\[\d+\]", block) else None
            paragraph = document.add_paragraph(style=style)
            add_formatted_text(paragraph, block)
            if block.startswith("**Table "):
                paragraph.paragraph_format.keep_with_next = True


def write_word_paper():
    paper = WRITING / "research-paper.md"
    title_block, subtitle_block, *body = paper.read_text(encoding="utf-8").strip().split("\n\n")
    title = title_block.removeprefix("# ")
    author, roll_number, instructor = read_author()
    document = new_word_document(title, 1.5, author, roll_number)
    write_cover(document, title, subtitle_block.strip("*"), author, roll_number, instructor)
    add_page_numbers(document.add_section(WD_SECTION_START.NEW_PAGE))
    render_word_blocks(document, paper, body)
    document.save(SUBMISSION / "research-paper.docx")


def write_ai_usage_report():
    source = WRITING / "ai-usage-report.md"
    heading, *body = source.read_text(encoding="utf-8").strip().split("\n\n")
    author, roll_number, instructor = read_author()
    document = new_word_document(heading.removeprefix("# "), 1.15, author, roll_number)
    render_word_blocks(document, source, [heading])
    if author:
        document.add_paragraph(" · ".join(filter(None, (author, roll_number))))
    if instructor:
        document.add_paragraph(f"Submitted to {instructor}")
    render_word_blocks(document, source, body)
    document.save(SUBMISSION / "ai-usage-report.docx")


def write_supplement():
    files = [
        "data/cubism-source.zip", "data/cubism-attempts.csv",
        "analysis/README.md", "analysis/analyze_cubism.py", "analysis/cubism-analysis.ipynb",
        "analysis/event-audit.csv", "analysis/results.csv", "analysis/participant-contrasts.csv",
        "analysis/all-level-participant-contrasts.csv", "analysis/cubism-comparison.png",
        "analysis/cubism-comparison.pdf", "literature/search-log.md", "literature/study-extraction.tsv",
        "literature/literature-comparison.xlsx", "literature/references.bib",
    ]
    with ZipFile(SUBMISSION / "research-supplement.zip", "w", ZIP_DEFLATED) as archive:
        for name in files:
            path = RESOURCES / name
            archive.write(path, arcname=path.relative_to(ROOT).as_posix())
        archive.write(ROOT / "requirements.txt", arcname="requirements.txt")


if __name__ == "__main__":
    SUBMISSION.mkdir(exist_ok=True)
    write_literature_exports()
    write_word_paper()
    write_ai_usage_report()
    write_supplement()
