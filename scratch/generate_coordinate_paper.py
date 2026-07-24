import os
from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

def draw_coordinate_grid(filename):
    size = 1200
    margin = 80
    grid_area = size - 2 * margin
    grid_count = 14  # -7 to 7
    step = grid_area / grid_count
    center = size / 2
    
    img = Image.new('RGB', (size, size), color='white')
    draw = ImageDraw.Draw(img)
    
    grid_color = (215, 220, 228)
    axis_color = (20, 20, 20)
    text_color = (40, 40, 40)
    
    # 1. Draw Grid Lines
    for i in range(grid_count + 1):
        pos = margin + i * step
        # Vertical grid line
        draw.line([(pos, margin), (pos, size - margin)], fill=grid_color, width=2)
        # Horizontal grid line
        draw.line([(margin, pos), (size - margin, pos)], fill=grid_color, width=2)
        
    # 2. Draw Main X and Y Axes
    draw.line([(margin - 20, center), (size - margin + 20, center)], fill=axis_color, width=4)
    draw.line([(center, size - margin + 20), (center, margin - 20)], fill=axis_color, width=4)
    
    # Arrows for X axis
    x_end = size - margin + 20
    draw.polygon([(x_end + 15, center), (x_end - 10, center - 12), (x_end - 10, center + 12)], fill=axis_color)
    
    # Arrows for Y axis
    y_end = margin - 20
    draw.polygon([(center, y_end - 15), (center - 12, y_end + 10), (center + 12, y_end + 10)], fill=axis_color)
    
    # Try loading default font or PIL basic font
    try:
        font_large = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 36)
        font_small = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
    except:
        font_large = ImageFont.load_default()
        font_small = ImageFont.load_default()
        
    # Labels x, y, O
    draw.text((x_end + 25, center - 25), "x", fill=axis_color, font=font_large)
    draw.text((center - 35, y_end - 45), "y", fill=axis_color, font=font_large)
    draw.text((center - 35, center + 10), "O", fill=axis_color, font=font_large)
    
    # Tick numbers (-5 to 5)
    for val in range(-6, 7):
        if val == 0:
            continue
        # X axis ticks
        x_pos = center + val * step
        draw.line([(x_pos, center - 6), (x_pos, center + 6)], fill=axis_color, width=3)
        draw.text((x_pos - 10, center + 12), str(val), fill=text_color, font=font_small)
        
        # Y axis ticks
        y_pos = center - val * step
        draw.line([(center - 6, y_pos), (center + 6, y_pos)], fill=axis_color, width=3)
        draw.text((center - 40, y_pos - 12), str(val), fill=text_color, font=font_small)
        
    img.save(filename, 'PNG')

# 3. Create Word Document
output_dir = '/Users/libo/Mathematics/k12-teaching/output_linear_functions'
os.makedirs(output_dir, exist_ok=True)
img_path = os.path.join(output_dir, 'grid_image.png')
docx_path = os.path.join(output_dir, 'coordinate_grid_paper.docx')

draw_coordinate_grid(img_path)

doc = Document()

# Set standard margins (0.4 inch)
sections = doc.sections
for section in sections:
    section.top_margin = Inches(0.4)
    section.bottom_margin = Inches(0.4)
    section.left_margin = Inches(0.4)
    section.right_margin = Inches(0.4)

# Set Normal CJK Font to SimSun
s = doc.styles
s["Normal"].font.name = "SimSun"
rPr = s["Normal"]._element.get_or_add_rPr()
rFonts = rPr.get_or_add_rFonts()
rFonts.set(qn("w:ascii"), "SimSun")
rFonts.set(qn("w:hAnsi"), "SimSun")
rFonts.set(qn("w:eastAsia"), "SimSun")

# Header Title
title_p = doc.add_paragraph()
title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title_p.add_run("八年级数学课堂探究专用——平面直角坐标系网格纸")
run.font.size = Pt(15)
run.bold = True

meta_p = doc.add_paragraph()
meta_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run_meta = meta_p.add_run("班级：_________________    姓名：_________________    日期：_________________")
run_meta.font.size = Pt(10)

# Add 2x2 grid table of coordinate planes
table = doc.add_table(rows=2, cols=2)
table.autofit = False

for row in table.rows:
    for cell in row.cells:
        cell.width = Inches(3.6)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run_img = p.add_run()
        run_img.add_picture(img_path, width=Inches(3.3))
        
        # Add prompt line
        p_sub = cell.add_paragraph()
        p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_sub.paragraph_format.space_before = Pt(2)
        p_sub.paragraph_format.space_after = Pt(8)
        r_sub = p_sub.add_run("作图解析式：y = _______________________")
        r_sub.font.size = Pt(9)

doc.save(docx_path)

# Clean up temporary PNG
if os.path.exists(img_path):
    os.remove(img_path)

print(f"Successfully generated {docx_path}")
