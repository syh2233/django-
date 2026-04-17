import re
import os
import sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Inches
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement

# --- Configuration Constants ---
FONT_NAME_CN_HEITI = '黑体'
FONT_NAME_CN_SONGTI = '宋体'
FONT_NAME_EN = 'Times New Roman'

# Font Sizes (pt)
SIZE_XIAO_2 = 18      # 小二 (Chapter Title)
SIZE_3 = 16           # 三号 (Section Title)
SIZE_XIAO_3 = 15      # 小三 (Subsection Title)
SIZE_4 = 14           # 四号 (Abstract Title)
SIZE_XIAO_4 = 12      # 小四 (Body Text)
SIZE_5 = 10.5         # 五号 (Captions, References)

# Line Spacing
LINE_SPACING_MULTIPLE = 1.25

# --- Helper Functions ---

def set_font(run, font_name_cn, font_name_en, size_pt, bold=False):
    run.font.name = font_name_en
    run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name_cn)
    run.font.size = Pt(size_pt)
    run.font.bold = bold

def set_paragraph_format(paragraph, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=LINE_SPACING_MULTIPLE, space_before_lines=0, space_after_lines=0, first_line_indent_chars=0):
    pf = paragraph.paragraph_format
    pf.alignment = align
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = line_spacing
    # Approximate 1 line = 15.6pt (Standard Word Grid) or just use font size. 
    # Using 12pt * lines is a safe lower bound, usually 15-18pt is better for "1 line".
    # Let's use 18pt per line unit to be safe.
    pf.space_before = Pt(space_before_lines * 18)
    pf.space_after = Pt(space_after_lines * 18)
    
    if first_line_indent_chars > 0:
        # Indent: 2 chars * font size (approx 12pt) = 24pt
        # But specifically for 2 chars of current font. 
        # We'll use a fixed approximate for Xiao 4 (12pt) -> 24pt
        pf.first_line_indent = Pt(first_line_indent_chars * 12) 

def set_table_borders(table):
    # Set three-line table style (Top/Bottom thick, Middle thin, Left/Right/InsideVert none)
    tbl = table._tbl
    tblPr = tbl.tblPr
    
    # Check if tblBorders exists
    tblBorders = tblPr.first_child_found_in("w:tblBorders")
    if tblBorders is None:
        tblBorders = OxmlElement('w:tblBorders')
        tblPr.append(tblBorders)
    
    # Top Border (1.5pt = 12 eighths of a point? No, standard is 1/8 pt units. 1.5pt = 12 units)
    # XML attributes: val, sz, space, color
    top = OxmlElement('w:top')
    top.set(qn('w:val'), 'single')
    top.set(qn('w:sz'), '12') # 1.5pt
    top.set(qn('w:space'), '0')
    top.set(qn('w:color'), 'auto')
    tblBorders.append(top)
    
    # Bottom Border
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '12') # 1.5pt
    bottom.set(qn('w:space'), '0')
    bottom.set(qn('w:color'), 'auto')
    tblBorders.append(bottom)
    
    # Inside Horizontal (0.5pt = 4 units)
    insideH = OxmlElement('w:insideH')
    insideH.set(qn('w:val'), 'single')
    insideH.set(qn('w:sz'), '4') # 0.5pt
    insideH.set(qn('w:space'), '0')
    insideH.set(qn('w:color'), 'auto')
    tblBorders.append(insideH)

    # Clear others
    for border_name in ['left', 'right', 'insideV']:
        b = OxmlElement(f'w:{border_name}')
        b.set(qn('w:val'), 'nil')
        tblBorders.append(b)

def add_heading_1(doc, text):
    if len(doc.paragraphs) > 0:
        doc.add_page_break()
    p = doc.add_paragraph()
    run = p.add_run(text)
    # Requirement: 黑体小2号, 不加粗 (Heiti looks bold, but don't force Bold attribute)
    set_font(run, FONT_NAME_CN_HEITI, FONT_NAME_EN, SIZE_XIAO_2, bold=False) 
    # Requirement: 居中, 段前1行, 段后1行, 1.25倍
    set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.25, space_before_lines=1, space_after_lines=1)
    return p

def add_heading_2(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    # Requirement: 黑体3号, 不加粗
    set_font(run, FONT_NAME_CN_HEITI, FONT_NAME_EN, SIZE_3, bold=False)
    # Requirement: 顶格 (no indent), 段前1行, 段后1行
    set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.25, space_before_lines=1, space_after_lines=1, first_line_indent_chars=0)
    return p

def add_heading_3(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    # Requirement: 黑体小3号, 不加粗
    set_font(run, FONT_NAME_CN_HEITI, FONT_NAME_EN, SIZE_XIAO_3, bold=False)
    # Requirement: 缩进2字符, 段前1行, 段后1行
    set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.25, space_before_lines=1, space_after_lines=1, first_line_indent_chars=2)
    return p

def add_abstract_title_cn(doc, text):
    # Requirement: 摘要二字：居中；4号黑体；段前段后各1行
    if len(doc.paragraphs) > 0: doc.add_page_break()
    p = doc.add_paragraph()
    run = p.add_run(text)
    set_font(run, FONT_NAME_CN_HEITI, FONT_NAME_EN, SIZE_4, bold=False)
    set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.25, space_before_lines=1, space_after_lines=1)

def add_abstract_title_en(doc, text):
    # Requirement: Abstract：加粗，居中；4号Times New Roman
    if len(doc.paragraphs) > 0: doc.add_page_break()
    p = doc.add_paragraph()
    run = p.add_run(text)
    set_font(run, FONT_NAME_CN_HEITI, FONT_NAME_EN, SIZE_4, bold=True)
    set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.25, space_before_lines=1, space_after_lines=1)

def add_body_text(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    # Requirement: 宋体小4号
    set_font(run, FONT_NAME_CN_SONGTI, FONT_NAME_EN, SIZE_XIAO_4, bold=False)
    # Requirement: 首行缩进2字符, 段前段后0
    set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.25, space_before_lines=0, space_after_lines=0, first_line_indent_chars=2)
    return p

def add_keyword_text(doc, text):
    # Detect if Chinese or English to choose font style
    p = doc.add_paragraph()
    # Requirement: 小4号黑体 (Chinese) or Times New Roman (English)
    # This is tricky as 'text' contains both label and content.
    # Assuming standard format "关键词：..."
    if "Keywords" in text or "Key words" in text:
        run = p.add_run(text)
        set_font(run, FONT_NAME_CN_HEITI, FONT_NAME_EN, SIZE_XIAO_4, bold=False)
        # EN Keywords: Space before 1 line (implied empty line)
        set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.25, space_before_lines=1, first_line_indent_chars=0)
    else:
        # CN Keywords
        run = p.add_run(text)
        set_font(run, FONT_NAME_CN_HEITI, FONT_NAME_EN, SIZE_XIAO_4, bold=False)
        set_paragraph_format(p, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.25, space_before_lines=1, first_line_indent_chars=0) # Space after content empty line

def add_image(doc, image_path, caption):
    image_path = image_path.replace('/', os.sep)
    if not os.path.exists(image_path):
        print(f"Warning: Image {image_path} not found.")
        return

    try:
        # Image
        p_img = doc.add_paragraph()
        run = p_img.add_run()
        run.add_picture(image_path, width=Cm(14))
        # Requirement: 图居中, 段前1行, 段后0行
        set_paragraph_format(p_img, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.25, space_before_lines=1, space_after_lines=0)
        
        # Caption
        if caption:
            p_cap = doc.add_paragraph()
            run_cap = p_cap.add_run(caption)
            # Requirement: 中文宋体5号, 段前0行, 段后1行
            set_font(run_cap, FONT_NAME_CN_SONGTI, FONT_NAME_EN, SIZE_5, bold=False)
            set_paragraph_format(p_cap, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.25, space_before_lines=0, space_after_lines=1)
    except Exception as e:
        print(f"Error adding image: {e}")

def add_table(doc, header_row, data_rows, caption=None):
    # Caption (Above Table)
    # Requirement: 表序与表标题置于表的上方, 居中, 宋体5号, 段前1行, 段后0行
    if caption:
        p_cap = doc.add_paragraph()
        run_cap = p_cap.add_run(caption)
        set_font(run_cap, FONT_NAME_CN_SONGTI, FONT_NAME_EN, SIZE_5, bold=False)
        set_paragraph_format(p_cap, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.25, space_before_lines=1, space_after_lines=0)

    if not header_row: return

    table = doc.add_table(rows=1 + len(data_rows), cols=len(header_row))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    
    # Requirement: 表格与前后文间隔1行 (Caption handled top spacing, table itself needs spacing? Table formatting in Word handles borders)
    # We need to set the borders manually for three-line table
    set_table_borders(table)

    # Header
    hdr_cells = table.rows[0].cells
    for i, text in enumerate(header_row):
        p = hdr_cells[i].paragraphs[0]
        p.text = text
        # Requirement: 表中文字宋体5号, 居中
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            set_font(run, FONT_NAME_CN_SONGTI, FONT_NAME_EN, SIZE_5, bold=False) # Header not bold unless specified

    # Data
    for i, row_data in enumerate(data_rows):
        row_cells = table.rows[i+1].cells
        for j, text in enumerate(row_data):
            if j < len(row_cells):
                p = row_cells[j].paragraphs[0]
                p.text = text.strip()
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in p.runs:
                    set_font(run, FONT_NAME_CN_SONGTI, FONT_NAME_EN, SIZE_5, bold=False)
    
    # Add spacing after table
    p_after = doc.add_paragraph()
    set_paragraph_format(p_after, space_after_lines=1)

def parse_and_generate(md_path, output_path):
    doc = Document()
    
    # Set default style
    style = doc.styles['Normal']
    font = style.font
    font.name = FONT_NAME_EN
    font.size = Pt(SIZE_XIAO_4)
    style._element.rPr.rFonts.set(qn('w:eastAsia'), FONT_NAME_CN_SONGTI)
    
    with open(md_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    current_table_data = []
    in_table = False
    pending_table_caption = None
    
    for line in lines:
        stripped_line = line.strip()
        
        # --- Special Sections Handling ---
        # Abstract CN
        if stripped_line == "# 摘 要":
            add_abstract_title_cn(doc, "摘 要")
            continue
        # Abstract EN
        if stripped_line == "## Abstract" or stripped_line == "# Abstract":
            add_abstract_title_en(doc, "Abstract")
            continue
        # Keywords
        if stripped_line.startswith("**关键词：**") or stripped_line.startswith("**Keywords:**"):
            # Remove bold markers for processing
            clean_text = stripped_line.replace("**", "")
            add_keyword_text(doc, clean_text)
            continue

        # --- Table Handling ---
        if stripped_line.startswith('|'):
            in_table = True
            current_table_data.append(stripped_line)
            continue
        
        if in_table:
            # Table ended
            if len(current_table_data) >= 2:
                header = [c.strip() for c in current_table_data[0].strip('|').split('|')]
                start_data_idx = 2 if '---' in current_table_data[1] else 1
                data = []
                for r in current_table_data[start_data_idx:]:
                    if not r.strip(): continue
                    row = [c.strip() for c in r.strip('|').split('|')]
                    data.append(row)
                add_table(doc, header, data, caption=pending_table_caption)
                pending_table_caption = None
            current_table_data = []
            in_table = False

        if not stripped_line:
            continue

        # --- Heading Handling ---
        if stripped_line.startswith('# '):
            # Special check for "参考文献" and "致谢" -> Level 1 but centered
            text = stripped_line[2:].strip()
            if text in ["参考文献", "致谢", "目 录"]:
                add_heading_1(doc, text)
            else:
                add_heading_1(doc, text) # Normal chapter
        elif stripped_line.startswith('## '):
            add_heading_2(doc, stripped_line[3:].strip())
        elif stripped_line.startswith('### '):
            add_heading_3(doc, stripped_line[4:].strip())
            
        # --- Image Handling ---
        elif stripped_line.startswith('![') and '](' in stripped_line:
            match = re.match(r'!\[(.*?)\]\((.*?)\)', stripped_line)
            if match:
                caption = match.group(1)
                path = match.group(2)
                add_image(doc, path, caption)
            else:
                add_body_text(doc, stripped_line)

        # --- Caption Handling ---
        elif stripped_line.startswith('<center>') and stripped_line.endswith('</center>'):
            text = stripped_line[8:-9].strip()
            if text.startswith('表'):
                pending_table_caption = text
            # Figure captions are handled by add_image, so we ignore them here to avoid duplication
            # UNLESS they are standalone (which in my previous edit, I put them under images)
            
        # --- Body Text ---
        else:
            clean_text = stripped_line.replace('**', '') # Remove bold markdown
            add_body_text(doc, clean_text)

    # Flush final table
    if in_table and len(current_table_data) >= 2:
        header = [c.strip() for c in current_table_data[0].strip('|').split('|')]
        start_data_idx = 2 if '---' in current_table_data[1] else 1
        data = []
        for r in current_table_data[start_data_idx:]:
            row = [c.strip() for c in r.strip('|').split('|')]
            data.append(row)
        add_table(doc, header, data, caption=pending_table_caption)

    doc.save(output_path)
    print(f"Successfully generated {output_path}")

if __name__ == "__main__":
    md_file = "毕业论文.md"
    docx_file = "基于Django的旅游景点预约系统设计与实现_毕业论文.docx"
    
    if os.path.exists(md_file):
        parse_and_generate(md_file, docx_file)
    else:
        print("Input file not found.")