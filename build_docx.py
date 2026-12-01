"""Genera el DIP de Contratack en .docx a partir de secciones/*.md y de la portada de plantilla.

Uso: python build_docx.py <plantilla.docx> <salida.docx>
"""
import copy
import re
import sys
from pathlib import Path

import docx
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from docx.text.paragraph import Paragraph

ROOT = Path(__file__).parent
SECCIONES = ROOT / "secciones"
NAVY = RGBColor(0x1E, 0x3A, 0x8A)
ORANGE = RGBColor(0xC2, 0x41, 0x0C)
FONT = "Calibri"
CONTENT_WIDTH_CM = 16.0  # A4 (21 cm) - 2 x 2,5 cm

COVER = {
    "title": "RA1.3 KICK-OFF: CONTRATACK",
    "date": "06/12/2026",
    "extra": [
        "Documento de Inicio de Proyecto (DIP) · v1.0",
        "Rol: Project Manager y desarrollador full-stack / IA",
        "Profesor: Carlos Basulto Pardo",
        "Repositorio: github.com/JoaquinSMV/contratack-kickoff",
    ],
}


# ---------------------------------------------------------------- utilidades XML
def set_cell_shading(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)


def set_table_borders(table, color="BFC7D5"):
    tblPr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)
        borders.append(el)
    tblPr.append(borders)


def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    trPr.append(el)


def no_split(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def add_field(run, instr):
    for tag, text in (("begin", None), ("instr", instr), ("separate", None), ("end", None)):
        if tag == "instr":
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = text
        else:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), tag)
        run._r.append(el)


# ---------------------------------------------------------------- numeración (listas)
class Numbering:
    def __init__(self, document):
        self.numbering = document.part.numbering_part.element
        self.bullet_abs = self._abstract("bullet", "•")
        self.decimal_abs = self._abstract("decimal", "%1.")

    def _next_id(self, tag, attr):
        ids = [int(e.get(qn(attr))) for e in self.numbering.findall(qn(tag))]
        return max(ids, default=0) + 1

    def _abstract(self, fmt, text):
        aid = self._next_id("w:abstractNum", "w:abstractNumId") + 100
        a = OxmlElement("w:abstractNum")
        a.set(qn("w:abstractNumId"), str(aid))
        lvl = OxmlElement("w:lvl")
        lvl.set(qn("w:ilvl"), "0")
        for tag, val in (("w:start", "1"), ("w:numFmt", fmt), ("w:lvlText", text), ("w:lvlJc", "left")):
            e = OxmlElement(tag)
            e.set(qn("w:val"), val)
            lvl.append(e)
        pPr = OxmlElement("w:pPr")
        ind = OxmlElement("w:ind")
        ind.set(qn("w:left"), "567")
        ind.set(qn("w:hanging"), "283")
        pPr.append(ind)
        lvl.append(pPr)
        a.append(lvl)
        first_num = self.numbering.find(qn("w:num"))
        if first_num is not None:
            first_num.addprevious(a)
        else:
            self.numbering.append(a)
        return aid

    def new_num(self, bullet):
        nid = self._next_id("w:num", "w:numId")
        n = OxmlElement("w:num")
        n.set(qn("w:numId"), str(nid))
        a = OxmlElement("w:abstractNumId")
        a.set(qn("w:val"), str(self.bullet_abs if bullet else self.decimal_abs))
        n.append(a)
        if not bullet:
            o = OxmlElement("w:lvlOverride")
            o.set(qn("w:ilvl"), "0")
            s = OxmlElement("w:startOverride")
            s.set(qn("w:val"), "1")
            o.append(s)
            n.append(o)
        self.numbering.append(n)
        return nid


def apply_num(paragraph, num_id):
    pPr = paragraph._p.get_or_add_pPr()
    numPr = OxmlElement("w:numPr")
    ilvl = OxmlElement("w:ilvl")
    ilvl.set(qn("w:val"), "0")
    nid = OxmlElement("w:numId")
    nid.set(qn("w:val"), str(num_id))
    numPr.append(ilvl)
    numPr.append(nid)
    pPr.append(numPr)


# ---------------------------------------------------------------- estilos
def setup_styles(d):
    normal = d.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(11)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    pf = normal.paragraph_format
    pf.line_spacing = 1.15
    pf.space_after = Pt(6)
    pf.left_indent = Cm(0)
    pf.right_indent = Cm(0)

    specs = {
        "Heading 1": (18, NAVY, 0, 12),
        "Heading 2": (14, NAVY, 14, 6),
        "Heading 3": (12, ORANGE, 12, 4),
    }
    for name, (size, color, before, after) in specs.items():
        st = d.styles[name]
        st.font.name = FONT
        st.font.size = Pt(size)
        st.font.bold = True
        st.font.italic = False
        st.font.color.rgb = color
        rpr = st.element.get_or_add_rPr()
        rpr.get_or_add_rFonts().set(qn("w:asciiTheme"), "")
        for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            rpr.rFonts.attrib.pop(qn(attr), None)
        rpr.rFonts.set(qn("w:ascii"), FONT)
        rpr.rFonts.set(qn("w:hAnsi"), FONT)
        st.paragraph_format.space_before = Pt(before)
        st.paragraph_format.space_after = Pt(after)
        st.paragraph_format.keep_with_next = True
        st.paragraph_format.left_indent = Cm(0)
        st.paragraph_format.right_indent = Cm(0)
        st.paragraph_format.first_line_indent = Cm(0)
    for name in ("TOC Heading", "Caption"):
        d.styles[name].paragraph_format.left_indent = Cm(0)
        d.styles[name].paragraph_format.right_indent = Cm(0)

    from docx.enum.style import WD_STYLE_TYPE

    for lvl, indent in ((1, 0), (2, 0.6)):
        name = f"toc {lvl}"
        try:
            st = d.styles[name]
        except KeyError:
            st = d.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
            st.element.set(qn("w:styleId"), f"TOC{lvl}")
        st.base_style = normal
        st.paragraph_format.space_after = Pt(2)
        st.paragraph_format.space_before = Pt(0)
        st.paragraph_format.line_spacing = 1.0
        st.paragraph_format.left_indent = Cm(indent)
        st.font.bold = lvl == 1

    h4 = d.styles.add_style("Encabezado 4 DIP", WD_STYLE_TYPE.PARAGRAPH)
    h4.base_style = normal
    h4.font.bold = True
    h4.font.size = Pt(11)
    h4.font.color.rgb = NAVY
    h4.paragraph_format.space_before = Pt(10)
    h4.paragraph_format.space_after = Pt(4)
    h4.paragraph_format.keep_with_next = True


# ---------------------------------------------------------------- texto en línea
INLINE = re.compile(r"(\*\*[^*]+\*\*|(?<![\w*])\*[^*\s][^*]*\*(?![\w*])|(?<!\w)_[^_]+_(?!\w)|`[^`]+`)")


def add_inline(paragraph, text, size=None, bold=False, color=None):
    for part in INLINE.split(text):
        if not part:
            continue
        b, i, code = bold, False, False
        if part.startswith("**") and part.endswith("**"):
            part, b = part[2:-2], True
        elif (part.startswith("*") and part.endswith("*")) or (part.startswith("_") and part.endswith("_")):
            part, i = part[1:-1], True
        elif part.startswith("`") and part.endswith("`"):
            part, code = part[1:-1], True
        r = paragraph.add_run(part)
        r.bold = b or None
        r.italic = i or None
        if code:
            r.font.name = "Consolas"
        if size:
            r.font.size = size
        if color:
            r.font.color.rgb = color


# ---------------------------------------------------------------- tablas
def add_table(d, rows):
    header, body = rows[0], rows[1:]
    ncols = len(header)
    def plain(s):
        return re.sub(r"[*_`]", "", s)

    col_text = [[plain(r[c]) if c < len(r) else "" for r in rows] for c in range(ncols)]
    # mínimo: que la palabra más larga quepa sin partirse (≈0,2 cm por carácter + márgenes)
    mins = [max(len(w) for t in col for w in (t.split() or [""])) * 0.2 + 0.45 for col in col_text]
    # deseado: proporcional a la longitud media del texto de la columna
    avgs = [sum(len(t) for t in col) / len(col) for col in col_text]
    extra = max(CONTENT_WIDTH_CM - sum(mins), 0)
    total_avg = sum(avgs) or 1
    widths_cm = [m + extra * a / total_avg for m, a in zip(mins, avgs)]
    scale = CONTENT_WIDTH_CM / sum(widths_cm)
    widths = [Cm(w * scale) for w in widths_cm]

    t = d.add_table(rows=len(rows), cols=ncols)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    set_table_borders(t)
    tblPr = t._tbl.tblPr
    tblW = tblPr.find(qn("w:tblW"))
    if tblW is None:
        tblW = OxmlElement("w:tblW")
        tblPr.append(tblW)
    tblW.set(qn("w:type"), "dxa")
    tblW.set(qn("w:w"), str(int(sum(w.twips for w in widths))))
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)
    for gc, w in zip(t._tbl.tblGrid.findall(qn("w:gridCol")), widths):
        gc.set(qn("w:w"), str(int(w.twips)))
    size = Pt(9.5) if ncols >= 4 else Pt(10)
    for ri, row in enumerate(rows):
        tr = t.rows[ri]
        if ri == 0:
            repeat_header(tr)
        else:
            no_split(tr)
        for ci in range(ncols):
            cell = tr.cells[ci]
            cell.width = widths[ci]
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            text = row[ci] if ci < len(row) else ""
            if ri == 0:
                set_cell_shading(cell, "1E3A8A")
                add_inline(p, text.replace("**", ""), size=size, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
            else:
                if ri % 2 == 0:
                    set_cell_shading(cell, "F1F5F9")
                add_inline(p, text, size=size)
    d.add_paragraph().paragraph_format.space_after = Pt(2)


def parse_row(line):
    cells = line.strip().strip("|").split("|")
    return [c.strip() for c in cells]


# ---------------------------------------------------------------- markdown -> docx
def render_markdown(d, md_text, numbering, first_section):
    lines = md_text.splitlines()
    i = 0
    list_state = None  # (bullet?, numId)
    while i < len(lines):
        line = lines[i].rstrip()
        stripped = line.strip()

        if not stripped:
            list_state = None
            i += 1
            continue

        # tablas
        if stripped.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                row = parse_row(lines[i])
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in row if c):
                    rows.append(row)
                i += 1
            add_table(d, rows)
            list_state = None
            continue

        # encabezados
        m = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m:
            level, text = len(m.group(1)), m.group(2)
            if level == 1:
                h = d.add_heading(level=1)
                if not first_section:
                    h.paragraph_format.page_break_before = True
                add_inline(h, text)
            elif level in (2, 3):
                h = d.add_heading(level=level)
                add_inline(h, text)
            else:
                h = d.add_paragraph(style="Encabezado 4 DIP")
                add_inline(h, text)
            list_state = None
            i += 1
            continue

        # imágenes
        m = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", stripped)
        if m:
            path = (SECCIONES / m.group(2)).resolve()
            if path.suffix.lower() == ".svg":
                path = path.with_suffix(".png")
            p = d.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            p.add_run().add_picture(str(path), width=Cm(CONTENT_WIDTH_CM))
            i += 1
            continue

        # pie de figura
        if re.match(r"^\*Figura", stripped):
            p = d.add_paragraph(style="Caption")
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_inline(p, stripped.strip("*"))
            i += 1
            continue

        # citas
        if stripped.startswith(">"):
            p = d.add_paragraph()
            p.paragraph_format.left_indent = Cm(1)
            p.paragraph_format.right_indent = Cm(1)
            r_text = stripped.lstrip("> ").strip()
            add_inline(p, r_text, color=NAVY)
            for r in p.runs:
                r.italic = True
            i += 1
            continue

        # listas
        mb = re.match(r"^[-*]\s+(.*)$", stripped)
        mn = re.match(r"^\d+\.\s+(.*)$", stripped)
        if mb or mn:
            bullet = bool(mb)
            indent_sub = len(line) - len(line.lstrip()) >= 2
            if list_state is None or list_state[0] != bullet:
                list_state = (bullet, numbering.new_num(bullet))
            p = d.add_paragraph()
            p.paragraph_format.space_after = Pt(3)
            if indent_sub and bullet:
                apply_num(p, list_state[1])
                p.paragraph_format.left_indent = Cm(2)
            else:
                apply_num(p, list_state[1])
            add_inline(p, (mb or mn).group(1))
            i += 1
            continue

        # párrafo normal (bibliografía con sangría francesa)
        p = d.add_paragraph()
        if "Referencias" in getattr(render_markdown, "current", "") and re.match(r"^[A-ZÁÉÍÓÚ]", stripped) and "(" in stripped[:200]:
            p.paragraph_format.left_indent = Cm(1.25)
            p.paragraph_format.first_line_indent = Cm(-1.25)
        add_inline(p, stripped)
        list_state = None
        i += 1


# ---------------------------------------------------------------- portada
def fill_cover(d, cover_end_index):
    body = d.element.body
    cover_elems = list(body)[: cover_end_index + 1]
    W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    MC_CHOICE = "{http://schemas.openxmlformats.org/markup-compatibility/2006}Choice"
    for root in cover_elems:
        for p in list(root.iter(W + "p")):
            if next(p.iter(W + "txbxContent"), None) is not None:
                continue  # párrafo contenedor de cuadros de texto
            text ="".join(t.text or "" for t in p.iter(W + "t")).strip()
            in_choice = any(a.tag == MC_CHOICE for a in p.iterancestors())
            if text.startswith("RA1.3"):
                set_para_text(p, COVER["title"])
            elif re.fullmatch(r"\d{2}/\d{2}/\d{4}", text):
                set_para_text(p, COVER["date"])
                anchor = p
                for line in COVER["extra"]:
                    new = copy.deepcopy(p)
                    set_para_text(new, line)
                    for sz in new.iter(W + "sz"):
                        sz.set(W + "val", "18")
                    anchor.addnext(new)
                    anchor = new
                if in_choice:
                    logo_p = copy.deepcopy(p)
                    set_para_text(logo_p, "")
                    anchor.addnext(logo_p)
                    para = Paragraph(logo_p, d._body)
                    para.paragraph_format.space_before = Pt(18)
                    para.add_run().add_picture(str(ROOT / "assets" / "logo.png"), width=Cm(6.5))


def set_para_text(p, text):
    W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    runs = [r for r in p.iter(W + "r") if r.find(W + "t") is not None]
    for r in runs[1:]:
        r.getparent().remove(r)
    if runs:
        t = runs[0].find(W + "t")
        t.text = text
        t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")


# ---------------------------------------------------------------- cabecera y pie
def setup_header_footer(section):
    section.different_first_page_header_footer = False
    for part in (section.header, section.footer):
        part.is_linked_to_previous = False
        for p in part.paragraphs[1:]:
            p._p.getparent().remove(p._p)
        for t in part.tables:
            t._tbl.getparent().remove(t._tbl)
        p0 = part.paragraphs[0]
        for r in list(p0.runs):
            r._r.getparent().remove(r._r)

    hp = section.header.paragraphs[0]
    hp.paragraph_format.tab_stops.add_tab_stop(Cm(CONTENT_WIDTH_CM), alignment=2)
    r = hp.add_run("Contratack")
    r.bold = True
    r.font.color.rgb = NAVY
    r.font.size = Pt(9)
    r = hp.add_run("\tDocumento de Inicio de Proyecto · v1.0")
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
    pPr = hp._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    b = OxmlElement("w:bottom")
    for k, v in (("w:val", "single"), ("w:sz", "6"), ("w:space", "4"), ("w:color", "1E3A8A")):
        b.set(qn(k), v)
    bdr.append(b)
    pPr.append(bdr)

    fp = section.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run("Página ")
    r.font.size = Pt(9)
    r = fp.add_run()
    r.font.size = Pt(9)
    add_field(r, "PAGE")
    r = fp.add_run(" de ")
    r.font.size = Pt(9)
    r = fp.add_run()
    r.font.size = Pt(9)
    add_field(r, "NUMPAGES")


def set_margins(section):
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(section, side, Cm(2.5))
    section.header_distance = Cm(1.25)
    section.footer_distance = Cm(1.25)


# ---------------------------------------------------------------- principal
def main(template, output):
    d = docx.Document(template)
    body = d.element.body
    children = list(body)
    # fin de la portada = primer párrafo que contiene un salto de sección
    sect_idx = next(i for i, el in enumerate(children) if el.find(".//" + qn("w:sectPr")) is not None)
    # la portada termina en el primer salto de página (top-level, fuera de cuadros de texto)
    cover_end = next(
        i for i, el in enumerate(children)
        if any(br.get(qn("w:type")) == "page" for br in el.findall(qn("w:r") + "/" + qn("w:br")))
    )
    if cover_end < sect_idx:
        cover_p = children[cover_end]
        for r in cover_p.findall(qn("w:r")):
            for br in r.findall(qn("w:br")):
                if br.get(qn("w:type")) == "page":
                    r.remove(br)
        sectPr = children[sect_idx].find(".//" + qn("w:sectPr"))
        cover_p.get_or_add_pPr().append(sectPr)
        for el in children[cover_end + 1 : sect_idx + 1]:
            body.remove(el)
    else:
        cover_end = sect_idx
    for el in list(body)[cover_end + 1 :]:
        if el.tag != qn("w:sectPr"):
            body.remove(el)

    fill_cover(d, cover_end)
    setup_styles(d)
    numbering = Numbering(d)

    content = d.sections[-1]
    set_margins(content)
    content.different_first_page_header_footer = False
    setup_header_footer(content)
    # la portada no lleva cabecera
    cover = d.sections[0]
    cover.different_first_page_header_footer = True

    # índice
    h = d.add_paragraph("Índice", style="TOC Heading")
    p = d.add_paragraph()
    add_field(p.add_run(), 'TOC \\o "1-2" \\h \\z \\u')

    first = False
    for md in sorted(SECCIONES.glob("*.md")):
        if md.name.startswith("00-"):
            continue
        render_markdown.current = md.read_text(encoding="utf-8").splitlines()[0]
        render_markdown(d, md.read_text(encoding="utf-8"), numbering, first)

    d.core_properties.title = "Contratack — Documento de Inicio de Proyecto"
    d.core_properties.author = "Joaquín Salvador Martín"
    d.save(output)
    print("ok", output)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
