"""Build an editable screenplay using the user-selected Taxi Driver layout.

Requires python-docx. The JSON contains authored content, never instructions.
Fonts are referenced, not bundled. Render the DOCX and inspect pages before delivery.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION_START
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ROW_HEIGHT_RULE, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "assets" / "taxi-driver-layout.json"
TYPES = {"scene", "action", "dialogue", "subscene", "caption", "title_card", "end", "page_break"}


def xml_flag(parent, tag, value):
    element = parent.find(qn(tag))
    if element is None:
        element = OxmlElement(tag)
        parent.append(element)
    element.set(qn("w:val"), str(value))


def font_for(style, latin, east_asia, size, bold=False):
    style.font.name = latin
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.color.rgb = RGBColor(0, 0, 0)
    fonts = style.element.get_or_add_rPr().get_or_add_rFonts()
    for key in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        fonts.attrib.pop(qn("w:" + key), None)
    for key in ("ascii", "hAnsi", "cs"):
        fonts.set(qn("w:" + key), latin)
    fonts.set(qn("w:eastAsia"), east_asia)


def paragraph_style(doc, name, cfg, *, size=10, bold=False, underline=False,
                    align=WD_ALIGN_PARAGRAPH.JUSTIFY, leading=16):
    style = doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    style.base_style = doc.styles["Normal"]
    font_for(style, cfg["body_font"], cfg["body_font_east_asia"], size, bold)
    style.font.underline = underline
    pf = style.paragraph_format
    pf.line_spacing = Pt(leading)
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.alignment = align
    pf.widow_control = True
    pf.keep_together = False
    pp = style.element.get_or_add_pPr()
    xml_flag(pp, "w:snapToGrid", 0)
    return style


def put_text(paragraph, text, *, bold=False, space_expansion=2, underline=False):
    """Apply the reference's approximately half-em word spaces with real runs."""
    for token in re.split(r"( +)", text):
        if not token:
            continue
        run = paragraph.add_run(token)
        run.bold = bold
        run.underline = underline
        if token.isspace() and "\n" not in token and space_expansion:
            xml_flag(run._r.get_or_add_rPr(), "w:spacing", round(space_expansion * 20))


def put_parts(paragraph, block, *, dialogue=False, spacing=2):
    parts = block.get("parts", [{"text": block.get("text", ""), "kind": "speech" if dialogue else "text"}])
    for part in parts:
        text = part["text"]
        bold = part.get("bold", dialogue and part.get("kind", "speech") != "direction")
        put_text(paragraph, text, bold=bold, space_expansion=spacing)


def set_section(section, c):
    section.page_width = Pt(c["page_width_pt"])
    section.page_height = Pt(c["page_height_pt"])
    section.left_margin = Pt(c["left_margin_pt"])
    section.right_margin = Pt(c["right_margin_pt"])
    section.top_margin = Pt(c["top_margin_pt"])
    section.bottom_margin = Pt(c["bottom_margin_pt"])
    section.footer_distance = Pt(c["footer_distance_pt"])
    section.header_distance = Pt(0)
    section.different_first_page_header_footer = False
    grid = section._sectPr.find(qn("w:docGrid"))
    if grid is not None:
        section._sectPr.remove(grid)


def add_footer(section, c):
    section.footer.is_linked_to_previous = False
    p = section.footer.paragraphs[0]
    p.style = "Taxi Footer"
    put_text(p, "- ", space_expansion=2)
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    run = OxmlElement("w:r")
    text = OxmlElement("w:t")
    text.text = "1"
    run.append(text)
    field.append(run)
    p._p.append(field)
    put_text(p, " -", space_expansion=2)
    numbering = OxmlElement("w:pgNumType")
    numbering.set(qn("w:start"), "1")
    section._sectPr.append(numbering)


def cover(doc, data, c):
    meta = data.get("cover", {})
    items = [
        ("S C E N A R I O", "Taxi Cover Label"),
        (meta.get("version", ""), "Taxi Cover Version"),
        (meta.get("title_display", " ".join(data["title"]) if " " not in data["title"] else data["title"]), "Taxi Cover Title"),
        (meta.get("english_title", ""), "Taxi Cover English"),
        (meta.get("producer", ""), "Taxi Cover Producer"),
        (meta.get("credits", ""), "Taxi Cover Credit"),
        (meta.get("rights", ""), "Taxi Cover Rights"),
    ]
    table = doc.add_table(rows=len(items), cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    width = c["page_width_pt"] - c["left_margin_pt"] - c["right_margin_pt"]
    table.columns[0].width = Pt(width)
    tp = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement("w:" + side)
        e.set(qn("w:val"), "nil")
        borders.append(e)
    tp.append(borders)
    margins = OxmlElement("w:tblCellMar")
    for side in ("top", "left", "bottom", "right"):
        e = OxmlElement("w:" + side)
        e.set(qn("w:w"), "0")
        e.set(qn("w:type"), "dxa")
        margins.append(e)
    tp.append(margins)
    for row, (text, style), height in zip(table.rows, items, c["cover_row_heights_pt"]):
        row.height = Pt(height)
        row.height_rule = WD_ROW_HEIGHT_RULE.EXACTLY
        cell = row.cells[0]
        cell.width = Pt(width)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
        p = cell.paragraphs[0]
        p.style = style
        if style == "Taxi Cover Title":
            put_text(p, text, space_expansion=c["cover_title_space_expansion_pt"], bold=False)
        elif style == "Taxi Cover Label":
            put_text(p, text, space_expansion=3.5, underline=True)
        elif style == "Taxi Cover Credit" and isinstance(text, list):
            for i, credit in enumerate(text):
                if i:
                    p.add_run(" / ")
                role = p.add_run(credit["role"] + "  ")
                role.font.size = Pt(9)
                p.add_run(credit["name"]).font.size = Pt(12)
        else:
            p.add_run(text)
    # The section-break paragraph after the table must not create a blank page.
    section = doc.add_section(WD_SECTION_START.NEW_PAGE)
    break_p = doc.paragraphs[-1]
    break_p.paragraph_format.line_spacing = Pt(1)
    break_p.paragraph_format.space_before = Pt(0)
    break_p.paragraph_format.space_after = Pt(0)
    return section


def validate(data):
    if not isinstance(data.get("title"), str) or not data["title"].strip():
        raise ValueError("title must be a nonempty string")
    if not isinstance(data.get("blocks"), list) or not data["blocks"]:
        raise ValueError("blocks must be a nonempty list")
    previous_scene = 0
    for block in data["blocks"]:
        kind = block.get("type")
        if kind not in TYPES:
            raise ValueError("Unknown block type: " + str(kind))
        if kind == "dialogue":
            if type(block.get("tab_count", 2)) is not int or block.get("tab_count", 2) not in (1, 2):
                raise ValueError("tab_count must be 1 or 2")
            if not block.get("speaker"):
                raise ValueError("dialogue requires speaker")
            if "parts" in block and any(p.get("kind", "speech") not in {"speech", "direction"} for p in block["parts"]):
                raise ValueError("Dialogue parts must be speech or direction")
            if any(ch in block["speaker"] for ch in "\t\n\r"):
                raise ValueError("Speaker must be one line without tabs")
            if "indent_pt" in block:
                raise ValueError("indent_pt is obsolete; remove paragraph indentation")
            if "parts" not in block and re.search(r"[()]", block.get("text", "")):
                raise ValueError("Dialogue with parentheticals must use separate speech/direction parts")
        if kind == "scene":
            if not isinstance(block.get("number"), int) or block["number"] != previous_scene + 1:
                raise ValueError("Scene numbers must start at 1 and be consecutive")
            previous_scene = block["number"]
            if not block.get("location") or not block.get("time"):
                raise ValueError("scene requires location and time")
        for part in block.get("parts", []):
            if not isinstance(part.get("text"), str):
                raise ValueError("Each part requires text")
            if kind == "dialogue" and "bold" in part:
                raise ValueError("Dialogue weight is determined by speech/direction; do not override bold")
        if kind == "caption" and block.get("emphasis", "strong") not in {"strong", "plain"}:
            raise ValueError("Caption emphasis must be strong or plain")
    display = data.get("cover", {}).get("title_display", data["title"])
    if data.get("include_cover", True) and ("\n" in display or len(display.replace(" ", "")) > 10):
        raise ValueError("Cover title exceeds the single-line reference layout; preserve the title and adapt the cover separately")


def build(data, output, profile=PROFILE, replace=False):
    validate(data)
    output = Path(output)
    if output.exists() and not replace:
        raise FileExistsError(f"Refusing to overwrite {output}; use --replace deliberately")
    cfg = json.loads(Path(profile).read_text(encoding="utf-8"))
    c = cfg["document"]
    doc = Document()
    compat = doc.settings.element.find(qn("w:compat"))
    if compat is None:
        compat = OxmlElement("w:compat")
        doc.settings.element.append(compat)
    xml_flag(compat, "w:doNotExpandShiftReturn", 1)
    doc.core_properties.title = data["title"]
    doc.core_properties.author = data.get("author", "")
    font_for(doc.styles["Normal"], c["body_font"], c["body_font_east_asia"], c["body_pt"])
    normal = doc.styles["Normal"].paragraph_format
    normal.space_after = Pt(0)
    normal.line_spacing = Pt(c["body_line_pt"])
    paragraph_style(doc, "Taxi Action", c)
    dialogue_style = paragraph_style(doc, "Taxi Dialogue", c, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
    scene = paragraph_style(doc, "Taxi Scene", c, size=c["scene_pt"], bold=True, underline=True,
                            align=WD_ALIGN_PARAGRAPH.LEFT, leading=c["scene_line_pt"])
    scene.paragraph_format.keep_with_next = True
    scene.paragraph_format.space_after = Pt(c["block_gap_pt"])
    paragraph_style(doc, "Taxi Subscene", c, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
    paragraph_style(doc, "Taxi Caption", c, size=11, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, leading=17.6)
    paragraph_style(doc, "Taxi Caption Plain", c, align=WD_ALIGN_PARAGRAPH.CENTER)
    paragraph_style(doc, "Taxi Title Card", c, size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, leading=20.8)
    paragraph_style(doc, "Taxi End", c, align=WD_ALIGN_PARAGRAPH.RIGHT)
    foot = paragraph_style(doc, "Taxi Footer", c, align=WD_ALIGN_PARAGRAPH.CENTER)
    font_for(foot, c["footer_font"], c["footer_font_east_asia"], 10)
    for name, font, ea, size, leading in [
        ("Taxi Cover Label", "Franklin Gothic Demi", "Franklin Gothic Demi", 14, 20),
        ("Taxi Cover Version", "HYHeadLine-Medium", "HY헤드라인M", 8, 16),
        ("Taxi Cover English", "HYHeadLine-Medium", "HY헤드라인M", 10, 16),
        ("Taxi Cover Producer", "Franklin Gothic Demi", "Franklin Gothic Demi", 16, 22),
        ("Taxi Cover Credit", c["body_font"], c["body_font_east_asia"], 12, 18),
        ("Taxi Cover Rights", "Franklin Gothic Medium", "Franklin Gothic Medium", 7, 12),
    ]:
        s = paragraph_style(doc, name, c, size=size, align=WD_ALIGN_PARAGRAPH.CENTER, leading=leading)
        font_for(s, font, ea, size)
    # A fresh style avoids Word's built-in Title border, tracking and theme defaults.
    title = paragraph_style(doc, "Taxi Cover Title", c, size=32, align=WD_ALIGN_PARAGRAPH.CENTER, leading=44)
    font_for(title, c["cover_title_font"], c["cover_title_font_east_asia"], 32)
    title.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.line_spacing = Pt(44)
    title.paragraph_format.space_before = Pt(0)
    title.paragraph_format.space_after = Pt(0)
    title.paragraph_format.keep_with_next = False
    set_section(doc.sections[0], c)
    body_section = cover(doc, data, c) if data.get("include_cover", True) else doc.sections[0]
    set_section(body_section, c)
    add_footer(body_section, c)
    previous = None
    last_content = None
    for block in data["blocks"]:
        kind = block["type"]
        if kind == "page_break":
            if previous == "dialogue":
                doc.add_paragraph(style="Taxi Action")
            p = doc.add_paragraph()
            p.add_run().add_break(WD_BREAK.PAGE)
            previous = None
            last_content = None
            continue
        if kind == "end" and last_content is not None:
            last_content.paragraph_format.keep_with_next = True
        styles = {"scene": "Taxi Scene", "action": "Taxi Action", "dialogue": "Taxi Dialogue",
                  "subscene": "Taxi Subscene", "caption": "Taxi Caption", "title_card": "Taxi Title Card", "end": "Taxi End"}
        gap = block.get("gap_before_pt")
        if gap is None:
            gap = 0 if previous == "dialogue" and kind == "dialogue" else (c["block_gap_pt"] if kind == "dialogue" or previous == "dialogue" else (0 if previous is None or previous == "scene" else c["block_gap_pt"]))
        dialogue_boundary = kind == "dialogue" or previous == "dialogue"
        if dialogue_boundary and gap:
            if previous == "scene":
                doc.paragraphs[-1].paragraph_format.space_after = Pt(0)
            blank = doc.add_paragraph(style="Taxi Action")
            blank.paragraph_format.line_spacing = Pt(gap)
            if kind in {"end", "dialogue"}:
                blank.paragraph_format.keep_with_next = True
            gap = 0
        p = doc.add_paragraph(style=styles[kind])
        if kind == "caption" and block.get("emphasis", "strong") == "plain":
            p.style = "Taxi Caption Plain"
        p.paragraph_format.space_before = Pt(gap)
        if kind == "scene":
            put_text(p, f'{block["number"]}. {block["location"]} / {block["time"]}', bold=True, underline=True)
        elif kind == "dialogue":
            put_text(p, block["speaker"], bold=True)
            p.add_run("\t" * block.get("tab_count", 2)).bold = True
            put_parts(p, block, dialogue=True, spacing=c["space_expansion_pt"])
        elif kind == "subscene":
            put_text(p, "- " + block["text"], bold=True)
            p.paragraph_format.keep_with_next = True
        elif kind in {"caption", "title_card"}:
            put_text(p, block["text"], bold=kind == "title_card" or block.get("emphasis", "strong") == "strong")
        elif kind == "end":
            put_text(p, block.get("text", "-END-"), space_expansion=0)
        else:
            put_parts(p, block, spacing=c["space_expansion_pt"])
        previous = kind
        last_content = p
    if previous == "dialogue":
        doc.add_paragraph(style="Taxi Action")
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output)
    return {"output": str(output.resolve()), "blocks": len(data["blocks"]),
            "profile": cfg["id"], "cover_font_substitute": c["cover_title_is_substitute"],
            "rendered": False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--profile", type=Path, default=PROFILE)
    parser.add_argument("--replace", action="store_true")
    args = parser.parse_args()
    contents = json.loads(args.input.read_text(encoding="utf-8-sig"))
    print(json.dumps(build(contents, args.output, args.profile, args.replace), ensure_ascii=False))
