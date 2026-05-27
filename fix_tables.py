# -*- coding: utf-8 -*-
"""修改论文DOCX中所有表格为三线表格式，不动其他内容"""
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
from lxml import etree
import copy

SONG = '宋体'
HEI = '黑体'

def set_cell_border(cell, **kwargs):
    """设置单元格边框"""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = tcPr.find(qn('w:tcBorders'))
    if tcBorders is None:
        tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}></w:tcBorders>')
        tcPr.append(tcBorders)
    for edge, val in kwargs.items():
        el = tcBorders.find(qn(f'w:{edge}'))
        if el is not None:
            tcBorders.remove(el)
        if val is None:
            # 设置为无边框
            el = parse_xml(f'<w:{edge} {nsdecls("w")} w:val="none" w:sz="0" w:space="0" w:color="auto"/>')
        else:
            sz, color = val
            el = parse_xml(f'<w:{edge} {nsdecls("w")} w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>')
        tcBorders.append(el)

def clear_table_borders(table):
    """清除表格级别的边框设置"""
    tbl = table._tbl
    tblPr = tbl.tblPr
    if tblPr is not None:
        tblBorders = tblPr.find(qn('w:tblBorders'))
        if tblBorders is not None:
            tblPr.remove(tblBorders)

def format_cell_text(cell, font_name=SONG, font_size=Pt(11)):
    """格式化单元格内文字：宋体11pt居中，单倍行距，段前后3pt"""
    for paragraph in cell.paragraphs:
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf = paragraph.paragraph_format
        pf.space_before = Pt(3)
        pf.space_after = Pt(3)
        pf.line_spacing = 1.0
        # 清除段落缩进
        pf.first_line_indent = Pt(0)
        pf.left_indent = Pt(0)
        for run in paragraph.runs:
            run.font.name = font_name
            run.font.size = font_size
            r = run._element
            rPr = r.get_or_add_rPr()
            rFonts = rPr.find(qn('w:rFonts'))
            if rFonts is None:
                rFonts = parse_xml(f'<w:rFonts {nsdecls("w")}/>')
                rPr.insert(0, rFonts)
            rFonts.set(qn('w:eastAsia'), font_name)
            rFonts.set(qn('w:ascii'), 'Times New Roman')
            rFonts.set(qn('w:hAnsi'), 'Times New Roman')

def apply_three_line_table(table):
    """将表格改为三线表格式"""
    num_rows = len(table.rows)
    num_cols = len(table.columns)
    
    # 先清除表格级别边框
    clear_table_borders(table)
    
    for i, row in enumerate(table.rows):
        for j, cell in enumerate(row.cells):
            if i == 0:
                # 第一行（表头）：顶部1.5pt，底部1pt，左右无
                set_cell_border(cell,
                    top=(12, '000000'),      # 1.5pt = 12 (单位是1/8pt)
                    bottom=(8, '000000'),     # 1pt = 8
                    left=None,
                    right=None)
            elif i == num_rows - 1:
                # 最后一行：顶部无，底部1.5pt，左右无
                set_cell_border(cell,
                    top=None,
                    bottom=(12, '000000'),    # 1.5pt
                    left=None,
                    right=None)
            else:
                # 中间行：全部无边框
                set_cell_border(cell,
                    top=None,
                    bottom=None,
                    left=None,
                    right=None)
            
            # 格式化单元格文字
            format_cell_text(cell)
            
            # 设置单元格垂直居中
            tc = cell._tc
            tcPr = tc.get_or_add_tcPr()
            vAlign = tcPr.find(qn('w:vAlign'))
            if vAlign is not None:
                tcPr.remove(vAlign)
            vAlign = parse_xml(f'<w:vAlign {nsdecls("w")} w:val="center"/>')
            tcPr.append(vAlign)

def format_table_titles(doc):
    """找到表格标题段落（以"表"开头的居中段落），设置为黑体11pt"""
    for i, para in enumerate(doc.paragraphs):
        text = para.text.strip()
        # 匹配表格标题：以"表"开头且包含"-"编号
        if text and (text.startswith('表') and '-' in text[:6]):
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pf = para.paragraph_format
            pf.space_before = Pt(6)
            pf.space_after = Pt(3)
            pf.line_spacing = 1.0
            pf.first_line_indent = Pt(0)
            for run in para.runs:
                run.font.name = HEI
                run.font.size = Pt(11)
                run.font.bold = False
                r = run._element
                rPr = r.get_or_add_rPr()
                rFonts = rPr.find(qn('w:rFonts'))
                if rFonts is None:
                    rFonts = parse_xml(f'<w:rFonts {nsdecls("w")}/>')
                    rPr.insert(0, rFonts)
                rFonts.set(qn('w:eastAsia'), HEI)
                rFonts.set(qn('w:ascii'), 'Times New Roman')
                rFonts.set(qn('w:hAnsi'), 'Times New Roman')

def main():
    filepath = r'f:\26毕设单\基于Java的文学兴趣社区平台的设计与实现\基于Java的文学兴趣社区平台的设计与实现_论文.docx'
    
    print(f'正在读取: {filepath}')
    doc = Document(filepath)
    
    # 格式化所有表格为三线表
    table_count = len(doc.tables)
    print(f'共找到 {table_count} 个表格，开始格式化...')
    
    for idx, table in enumerate(doc.tables):
        print(f'  处理表格 {idx+1}/{table_count}...')
        apply_three_line_table(table)
    
    # 格式化表格标题
    print('格式化表格标题...')
    format_table_titles(doc)
    
    # 保存到原文件
    doc.save(filepath)
    print(f'完成！已保存到: {filepath}')

if __name__ == '__main__':
    main()
