from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_DIR = ROOT / "templates"
OUTPUT = TEMPLATE_DIR / "xinjian-shuyu-template.docx"


def set_east_asia_font(style, font_name: str) -> None:
    style.font.name = font_name
    style._element.rPr.rFonts.set(qn("w:eastAsia"), font_name)


def set_paragraph_defaults(paragraph, *, first_line_cm=None, line_spacing=1.5):
    fmt = paragraph.paragraph_format
    fmt.space_before = Pt(0)
    fmt.space_after = Pt(0)
    if first_line_cm is not None:
        fmt.first_line_indent = Cm(first_line_cm)
    fmt.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    fmt.line_spacing = line_spacing


def add_style(document: Document, name: str, font_name: str, size_pt: int, *, bold=False):
    style = document.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    set_east_asia_font(style, font_name)
    style.font.size = Pt(size_pt)
    style.font.bold = bold
    style.font.color.rgb = RGBColor(0, 0, 0)
    pf = style.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    return style


def set_doc_language(document: Document, lang: str = "zh-CN") -> None:
    styles = document.styles
    for style in styles:
        if style.type != WD_STYLE_TYPE.PARAGRAPH:
            continue
        rpr = style.element.get_or_add_rPr()
        lang_el = rpr.find(qn("w:lang"))
        if lang_el is None:
            lang_el = OxmlElement("w:lang")
            rpr.append(lang_el)
        lang_el.set(qn("w:val"), lang)
        lang_el.set(qn("w:eastAsia"), lang)
        lang_el.set(qn("w:bidi"), lang)


def main():
    TEMPLATE_DIR.mkdir(parents=True, exist_ok=True)

    document = Document()
    section = document.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.17)
    section.right_margin = Cm(3.17)
    section.header_distance = Cm(1.5)
    section.footer_distance = Cm(1.5)

    normal = document.styles["Normal"]
    set_east_asia_font(normal, "微软雅黑")
    normal.font.size = Pt(14)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.first_line_indent = Cm(0.99)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(0)
    normal.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE

    title_style = add_style(document, "XJSY Title", "微软雅黑", 16, bold=False)
    title_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_style.paragraph_format.space_after = Pt(6)

    brand_style = add_style(document, "XJSY Brand", "微软雅黑", 14, bold=False)
    brand_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    brand_style.paragraph_format.space_after = Pt(6)

    subtitle_style = add_style(document, "XJSY Subtitle", "微软雅黑", 14, bold=False)
    subtitle_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle_style.paragraph_format.space_after = Pt(6)

    section_style = add_style(document, "XJSY Section", "微软雅黑", 14, bold=True)
    section_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    section_style.paragraph_format.space_before = Pt(6)
    section_style.paragraph_format.space_after = Pt(6)

    subhead_style = add_style(document, "XJSY Subhead", "微软雅黑", 14, bold=False)
    subhead_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subhead_style.paragraph_format.space_before = Pt(6)
    subhead_style.paragraph_format.space_after = Pt(6)

    meta_style = add_style(document, "XJSY Meta", "微软雅黑", 14, bold=False)
    meta_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    quote_style = add_style(document, "XJSY Quote", "微软雅黑", 14, bold=False)
    quote_style.paragraph_format.first_line_indent = Cm(0.99)

    image_hint_style = add_style(document, "XJSY Image Line", "微软雅黑", 14, bold=False)
    image_hint_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    signature_style = add_style(document, "XJSY Signature", "微软雅黑", 14, bold=False)
    signature_style.paragraph_format.first_line_indent = Cm(0)
    signature_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.RIGHT

    reader_title_style = add_style(document, "XJSY Reader Title", "微软雅黑", 14, bold=False)
    reader_title_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    set_doc_language(document)

    p = document.add_paragraph("心笺书语Vol.?丨主题句——《待补充书名》", style="XJSY Title")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = document.add_paragraph("心笺书语", style="XJSY Brand")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = document.add_paragraph("一句凝练的主题副标题", style="XJSY Subtitle")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    document.add_paragraph("本期阅读：《待补充书名》", style="XJSY Meta")
    document.add_paragraph("[在此插入书籍封面图片，建议约 9.3cm x 9.3cm]", style="XJSY Image Line")

    document.add_paragraph("导语", style="XJSY Section")
    document.add_paragraph("导语小标题", style="XJSY Subhead")
    document.add_paragraph("很多时候，我们不是不知道该做什么，而是在等责任先落到别人身上。", style="XJSY Quote")
    document.add_paragraph("从贴近大学生体感的校园痛点切入，先接住情绪，再引出本期主题与本期书籍。")
    document.add_paragraph("继续把本期图书与核心心理主题连起来，强调这本书如何帮助读者理解校园中的某种困境。")

    document.add_paragraph("作者专栏", style="XJSY Section")
    document.add_paragraph("[在此插入作者头像，建议约 4.0cm x 5.7cm]", style="XJSY Image Line")
    document.add_paragraph("作者简介：真实、简洁、可信，强调其写作视角与本书价值。")

    document.add_paragraph("理论落地", style="XJSY Section")
    document.add_paragraph("用生活化语言解释理论，不要写成实验复盘。重点是这个心理机制在校园里长什么样。")
    document.add_paragraph("[在此插入理论配图或保留为空]", style="XJSY Image Line")
    document.add_paragraph("继续说明这种心理机制为何会在大学生活中反复出现，以及它如何影响关系、行动或自我感受。")

    document.add_paragraph("现实回响", style="XJSY Section")
    document.add_paragraph("【1】", style="XJSY Reader Title")
    document.add_paragraph("校园场景小标题一", style="XJSY Subhead")
    document.add_paragraph("案例一：必须强关联大学校园生活。")
    document.add_paragraph("解释与启发：克制、温柔、准确。")
    document.add_paragraph("【2】", style="XJSY Reader Title")
    document.add_paragraph("校园场景小标题二", style="XJSY Subhead")
    document.add_paragraph("案例二：必须强关联大学校园生活。")
    document.add_paragraph("解释与启发：克制、温柔、准确。")
    document.add_paragraph("【3】", style="XJSY Reader Title")
    document.add_paragraph("校园场景小标题三", style="XJSY Subhead")
    document.add_paragraph("案例三：必须强关联大学校园生活。")
    document.add_paragraph("解释与启发：克制、温柔、准确。")

    document.add_paragraph("心笺结语", style="XJSY Section")
    document.add_paragraph("成长也许不是一下子变得勇敢，而是在没有人点名你的时候，慢慢学会对自己的那一部分负责。", style="XJSY Quote")
    document.add_paragraph("回到大学生成长处境，收住全文，不煽情，不拔高。")

    document.add_paragraph("延伸阅读", style="XJSY Section")
    document.add_paragraph("[1] 补充一个与正文强相关、且已核实无误的理论或效应。")

    document.add_paragraph("留言互动", style="XJSY Section")
    document.add_paragraph("用 1 到 2 段提问式互动，引导大学生回望自己在校园中的类似经历。")
    document.add_paragraph("欢迎分享你的经历和感悟，投稿至邮箱：24630303@sus.edu.cn。我们将精选部分投稿，在下一期专栏中展示。投稿并得到展示的同学可以获得第四栏的蓝本分。期待你的故事，为他人带来启发。")
    document.add_paragraph("文案丨学术部 {署名姓名}", style="XJSY Signature")
    document.add_paragraph("本版编辑丨媒体部 {署名姓名}", style="XJSY Signature")
    document.add_paragraph("责任编辑丨张立兵 谢宗翰", style="XJSY Signature")

    for paragraph in document.paragraphs:
        if paragraph.style.name == "Normal":
            set_paragraph_defaults(paragraph, first_line_cm=0.99, line_spacing=1.0)

    document.save(OUTPUT)
    print(str(OUTPUT))


if __name__ == "__main__":
    main()
