#!/usr/bin/env python3
"""Build a CV .docx (and PDF) in the house style from a JSON file.

Usage: python3 template/build_cv.py applications/<name>/cv.json
Output: cv.docx and cv.pdf next to the JSON file.
"""
import json, subprocess, sys, copy
from pathlib import Path
import docx
from docx.shared import Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT

HERE = Path(__file__).parent
BODY, HEAD = "Open Sans", "Playfair Display"
GREY = "666666"
TAB_POS = 8640  # right tab at text width (twips)


def fonts(run, name):
    rpr = run._r.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts"); rpr.insert(0, rf)
    for a in ("ascii", "hAnsi", "cs", "eastAsia"):
        rf.set(qn("w:" + a), name)


def run(p, text, font=BODY, size=10, bold=False, italic=False, color=None):
    r = p.add_run(text)
    fonts(r, font)
    r.font.size = Pt(size)
    r.bold = bold or None
    r.italic = italic or None
    if color:
        r.font.color.rgb = RGBColor.from_string(color)
    return r


def spacing(p, before=None, after=None):
    pf = p.paragraph_format
    if before is not None: pf.space_before = Pt(before / 20)
    if after is not None: pf.space_after = Pt(after / 20)


def keep_next(p):
    p.paragraph_format.keep_with_next = True


def link(p, text, url):
    rid = p.part.relate_to(url, RT.HYPERLINK, is_external=True)
    h = OxmlElement("w:hyperlink"); h.set(qn("r:id"), rid)
    r = p.add_run(text); fonts(r, BODY); r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(0, 0, 0)
    h.append(r._r); p._p.append(h)


def contact_line(doc, items, after):
    p = doc.add_paragraph(); spacing(p, after=after)
    for i, it in enumerate(items):
        if i: run(p, "  |  ", color=GREY)
        if isinstance(it, dict):
            link(p, it["text"], it["url"])
        else:
            run(p, it)


def section_title(doc, title):
    p = doc.add_paragraph(); keep_next(p); spacing(p, 200, 80)
    ppr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr"); b = OxmlElement("w:bottom")
    for k, v in (("val", "single"), ("sz", "4"), ("space", "2"), ("color", "999999")):
        b.set(qn("w:" + k), v)
    bdr.append(b); ppr.append(bdr)
    run(p, title, HEAD, 13, bold=True)


def bullet(doc, label, text):
    p = doc.add_paragraph(style="List Paragraph"); spacing(p, after=30)
    ppr = p._p.get_or_add_pPr()
    num = OxmlElement("w:numPr")
    il = OxmlElement("w:ilvl"); il.set(qn("w:val"), "0")
    ni = OxmlElement("w:numId"); ni.set(qn("w:val"), "2")
    num.append(il); num.append(ni); ppr.append(num)
    if label: run(p, label, bold=True); run(p, " " + text if text else "")
    else: run(p, text)


def entry(doc, e):
    p = doc.add_paragraph(); keep_next(p); spacing(p, 100, 20)
    tabs = OxmlElement("w:tabs"); t = OxmlElement("w:tab")
    t.set(qn("w:val"), "right"); t.set(qn("w:pos"), str(TAB_POS))
    tabs.append(t); p._p.get_or_add_pPr().append(tabs)
    run(p, e["title"], bold=True)
    if e.get("date"): run(p, "\t" + e["date"])
    if e.get("subtitle"):
        s = doc.add_paragraph(); spacing(s, after=40)
        if e.get("bullets"): keep_next(s)
        run(s, e["subtitle"], italic=True)
    for b in e.get("bullets", []):
        bullet(doc, None, b)


def build(data, out):
    doc = docx.Document(HERE / "base.docx")
    p = doc.add_paragraph(); spacing(p, after=60)
    run(p, data["name"], HEAD, 18, bold=True)
    for i, line in enumerate(data["contact"]):
        contact_line(doc, line, 20 if i < len(data["contact"]) - 1 else 40)
    for sec in data["sections"]:
        section_title(doc, sec["title"])
        for b in sec["blocks"]:
            t = b["type"]
            if t == "paragraph":
                p = doc.add_paragraph(); spacing(p, after=40); run(p, b["text"])
            elif t == "entry":
                entry(doc, b)
            elif t == "bullets":  # items: strings or {"label","text"}
                for it in b["items"]:
                    if isinstance(it, dict): bullet(doc, it.get("label"), it.get("text", ""))
                    else: bullet(doc, None, it)
            else:
                raise SystemExit(f"unknown block type: {t}")
    doc.save(out)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    src = Path(sys.argv[1]); out = src.with_suffix(".docx")
    build(json.loads(src.read_text(encoding="utf8")), out)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir",
                    str(out.parent), str(out)], check=True, capture_output=True)
    print("wrote", out, "and", out.with_suffix(".pdf"))
