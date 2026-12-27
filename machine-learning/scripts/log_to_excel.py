#!/usr/bin/env python3
"""Append one row to brain/docs/logs/notes-sync-log.xlsx (stdlib only, no deps).

Usage:
  log_to_excel.py DATE TIME ACTION NOTEBOOK NOTE_FILE CELLS NODE STATUS
"""
import os
import re
import sys
import zipfile
from xml.sax.saxutils import escape

XLSX = "/Users/sumitbhaya/projects/brain/docs/logs/notes-sync-log.xlsx"
HEADERS = [
    "📅 Date", "⏰ Time", "⚡ Action", "📓 Notebook",
    "📝 Note file", "🔢 Cells synced", "🔗 Node updated", "✅ Status",
]
WIDTHS = [12, 8, 26, 36, 44, 12, 42, 26]
COLS = "ABCDEFGH"

CONTENT_TYPES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>
<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>
</Types>"""

RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>
</Relationships>"""

WORKBOOK = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
<sheets><sheet name="Notes Sync Log" sheetId="1" r:id="rId1"/></sheets>
</workbook>"""

WORKBOOK_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>"""

# Style ids (cellXfs):
# 0 = data (left, wrap, thin border)
# 1 = header (bold white on blue, centre, wrap, border)
# 2 = data zebra (light blue fill)
# 3 = data centre (date/time)
# 4 = data centre zebra
# 5 = data number (cells synced, centre)
# 6 = data number zebra
# 7 = success status (green)
# 8 = failed status (red)
# 9 = warning status (amber)
STYLES = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
<fonts count="5">
<font><sz val="11"/><color theme="1"/><name val="Calibri"/></font>
<font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font>
<font><b/><sz val="11"/><color rgb="FF006100"/><name val="Calibri"/></font>
<font><b/><sz val="11"/><color rgb="FF9C0006"/><name val="Calibri"/></font>
<font><b/><sz val="11"/><color rgb="FF9C6500"/><name val="Calibri"/></font>
</fonts>
<fills count="6">
<fill><patternFill patternType="none"/></fill>
<fill><patternFill patternType="gray125"/></fill>
<fill><patternFill patternType="solid"><fgColor rgb="FF1F4E78"/><bgColor indexed="64"/></patternFill></fill>
<fill><patternFill patternType="solid"><fgColor rgb="FFEAF3FB"/><bgColor indexed="64"/></patternFill></fill>
<fill><patternFill patternType="solid"><fgColor rgb="FFC6EFCE"/><bgColor indexed="64"/></patternFill></fill>
<fill><patternFill patternType="solid"><fgColor rgb="FFFFC7CE"/><bgColor indexed="64"/></patternFill></fill>
</fills>
<borders count="2">
<border><left/><right/><top/><bottom/><diagonal/></border>
<border><left style="thin"><color rgb="FFBFBFBF"/></left><right style="thin"><color rgb="FFBFBFBF"/></right><top style="thin"><color rgb="FFBFBFBF"/></top><bottom style="thin"><color rgb="FFBFBFBF"/></bottom><diagonal/></border>
</borders>
<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>
<cellXfs count="10">
<xf numFmtId="0" fontId="0" fillId="0" borderId="1" xfId="0" applyFont="1" applyBorder="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf>
<xf numFmtId="0" fontId="1" fillId="2" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="center" wrapText="1"/></xf>
<xf numFmtId="0" fontId="0" fillId="3" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf>
<xf numFmtId="0" fontId="0" fillId="0" borderId="1" xfId="0" applyFont="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="center" wrapText="1"/></xf>
<xf numFmtId="0" fontId="0" fillId="3" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="center" wrapText="1"/></xf>
<xf numFmtId="0" fontId="0" fillId="0" borderId="1" xfId="0" applyFont="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="center"/></xf>
<xf numFmtId="0" fontId="0" fillId="3" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="center"/></xf>
<xf numFmtId="0" fontId="2" fillId="4" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="center" wrapText="1"/></xf>
<xf numFmtId="0" fontId="3" fillId="5" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="center" wrapText="1"/></xf>
<xf numFmtId="0" fontId="4" fillId="3" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="center" wrapText="1"/></xf>
</cellXfs>
</styleSheet>"""


def cell_xml(ref, value, style=None, numeric=False):
    if numeric and str(value).isdigit():
        return f'<c r="{ref}" s="{style}" t="n"><v>{value}</v></c>'
    text = escape(str(value))
    style_attr = f' s="{style}"' if style is not None else ""
    return f'<c r="{ref}"{style_attr} t="inlineStr"><is><t xml:space="preserve">{text}</t></is></c>'


def status_style(value):
    v = str(value)
    if "❌" in v or "Failed" in v:
        return 8
    if "⚠️" in v:
        return 9
    return 7


def row_xml(row_num, values, is_header=False):
    stripe = (row_num % 2 == 0)  # data rows alternate: even = zebra
    cells = []
    for i, val in enumerate(values):
        ref = f"{COLS[i]}{row_num}"
        if is_header:
            cells.append(cell_xml(ref, val, style=1))
        elif i in (0, 1):  # Date, Time centred
            cells.append(cell_xml(ref, val, style=4 if stripe else 3))
        elif i == 5:  # Cells synced numeric centred
            cells.append(cell_xml(ref, val, style=6 if stripe else 5, numeric=True))
        elif i == 7:  # Status coloured
            cells.append(cell_xml(ref, val, style=status_style(val)))
        else:
            cells.append(cell_xml(ref, val, style=2 if stripe else 0))
    ht = ' ht="26" customHeight="1"' if is_header else ""
    return f'<row r="{row_num}"{ht}>{"".join(cells)}</row>'


def sheet_xml(rows):
    last = len(rows)
    cols = "".join(
        f'<col min="{i + 1}" max="{i + 1}" width="{w}" customWidth="1"/>'
        for i, w in enumerate(WIDTHS)
    )
    body = "".join(row_xml(i + 1, r, is_header=(i == 0)) for i, r in enumerate(rows))
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
<dimension ref="A1:H{last}"/>
<sheetViews><sheetView tabSelected="1" workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/><selection pane="bottomLeft" activeCell="A2" sqref="A2"/></sheetView></sheetViews>
<sheetFormatPr defaultRowHeight="20"/>
<cols>{cols}</cols>
<sheetData>{body}</sheetData>
<autoFilter ref="A1:H{last}"/>
</worksheet>"""


def write_new_xlsx(rows):
    os.makedirs(os.path.dirname(XLSX), exist_ok=True)
    with zipfile.ZipFile(XLSX, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CONTENT_TYPES)
        z.writestr("_rels/.rels", RELS)
        z.writestr("xl/workbook.xml", WORKBOOK)
        z.writestr("xl/_rels/workbook.xml.rels", WORKBOOK_RELS)
        z.writestr("xl/styles.xml", STYLES)
        z.writestr("xl/worksheets/sheet1.xml", sheet_xml(rows))


def append_row(values):
    if not os.path.exists(XLSX):
        write_new_xlsx([HEADERS, values])
        return
    with zipfile.ZipFile(XLSX, "r") as z:
        entries = {name: z.read(name) for name in z.namelist()}
    sheet = entries["xl/worksheets/sheet1.xml"].decode("utf-8")
    existing = [int(m) for m in re.findall(r'<row[^>]*\br="(\d+)"', sheet)]
    new_num = (max(existing) if existing else 0) + 1
    new_row = row_xml(new_num, values)
    sheet = sheet.replace("</sheetData>", new_row + "</sheetData>", 1)
    sheet = re.sub(
        r'(<dimension ref="[A-Z]+\d+:[A-Z]+)\d+(")',
        rf"\g<1>{new_num}\g<2>",
        sheet,
        count=1,
    )
    sheet = re.sub(r'(<autoFilter ref="A1:[A-Z]+)\d+(")', rf"\g<1>{new_num}\g<2>", sheet, count=1)
    entries["xl/worksheets/sheet1.xml"] = sheet.encode("utf-8")
    entries["xl/styles.xml"] = STYLES.encode("utf-8")
    with zipfile.ZipFile(XLSX, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in entries.items():
            z.writestr(name, data)


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--init":
        if not os.path.exists(XLSX):
            write_new_xlsx([HEADERS])
        sys.exit(0)
    if len(sys.argv) != 9:
        print(__doc__)
        sys.exit(1)
    append_row(sys.argv[1:9])
