# -*- coding: utf-8 -*-
"""为论文DOCX添加页码，不修改其他内容"""
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
from lxml import etree
from copy import deepcopy

def find_paragraph_index(doc, keyword):
    """查找包含关键词的段落索引"""
    for i, para in enumerate(doc.paragraphs):
        text = para.text.strip()
        if keyword in text:
            return i
    return -1

def insert_section_break_before(paragraph):
    """在段落前插入分节符（下一页）"""
    # 获取段落的pPr，设置分节符
    pPr = paragraph._element.get_or_add_pPr()
    sectPr = pPr.find(qn('w:sectPr'))
    if sectPr is not None:
        pPr.remove(sectPr)
    # 创建分节符，类型为下一页
    sectPr = parse_xml(
        f'<w:sectPr {nsdecls("w")}>'
        f'  <w:type w:val="nextPage"/>'
        f'</w:sectPr>'
    )
    pPr.append(sectPr)

def add_page_number_to_footer(section, font_name='Times New Roman', font_size=10.5, fmt='decimal', start=None):
    """为节设置页脚页码"""
    # 取消与前一节链接
    footer = section.footer
    footer.is_linked_to_previous = False
    
    # 清空页脚内容
    for p in footer.paragraphs:
        for r in p.runs:
            r.text = ''
    
    # 如果页脚没有段落，添加一个
    if len(footer.paragraphs) == 0:
        footer.add_paragraph()
    
    para = footer.paragraphs[0]
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # 清空已有内容
    for child in list(para._element):
        if child.tag == qn('w:r'):
            para._element.remove(child)
    
    # 添加页码域代码
    run = para.add_run()
    run.font.name = font_name
    run.font.size = Pt(font_size)
    r_elem = run._element
    rPr = r_elem.get_or_add_rPr()
    rFonts = parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="{font_name}" w:hAnsi="{font_name}" w:eastAsia="宋体"/>')
    rPr.insert(0, rFonts)
    sz = parse_xml(f'<w:sz {nsdecls("w")} w:val="{int(font_size * 2)}"/>')
    rPr.append(sz)
    szCs = parse_xml(f'<w:szCs {nsdecls("w")} w:val="{int(font_size * 2)}"/>')
    rPr.append(szCs)
    
    # 添加 PAGE 域
    fldChar_begin = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>')
    r1 = parse_xml(f'<w:r {nsdecls("w")}><w:rPr>{rPr.xml.split(">", 1)[1].rsplit("<", 1)[0]}</w:rPr></w:r>')
    
    # 更简洁的方式：直接构建域代码
    # begin
    run_begin = parse_xml(
        f'<w:r {nsdecls("w")}>'
        f'  <w:rPr><w:rFonts w:ascii="{font_name}" w:hAnsi="{font_name}" w:eastAsia="宋体"/>'
        f'  <w:sz w:val="{int(font_size * 2)}"/><w:szCs w:val="{int(font_size * 2)}"/></w:rPr>'
        f'  <w:fldChar w:fldCharType="begin"/>'
        f'</w:r>'
    )
    # instrText
    run_instr = parse_xml(
        f'<w:r {nsdecls("w")}>'
        f'  <w:rPr><w:rFonts w:ascii="{font_name}" w:hAnsi="{font_name}" w:eastAsia="宋体"/>'
        f'  <w:sz w:val="{int(font_size * 2)}"/><w:szCs w:val="{int(font_size * 2)}"/></w:rPr>'
        f'  <w:instrText xml:space="preserve"> PAGE </w:instrText>'
        f'</w:r>'
    )
    # separate
    run_sep = parse_xml(
        f'<w:r {nsdecls("w")}>'
        f'  <w:rPr><w:rFonts w:ascii="{font_name}" w:hAnsi="{font_name}" w:eastAsia="宋体"/>'
        f'  <w:sz w:val="{int(font_size * 2)}"/><w:szCs w:val="{int(font_size * 2)}"/></w:rPr>'
        f'  <w:fldChar w:fldCharType="separate"/>'
        f'</w:r>'
    )
    # page number placeholder
    run_num = parse_xml(
        f'<w:r {nsdecls("w")}>'
        f'  <w:rPr><w:rFonts w:ascii="{font_name}" w:hAnsi="{font_name}" w:eastAsia="宋体"/>'
        f'  <w:sz w:val="{int(font_size * 2)}"/><w:szCs w:val="{int(font_size * 2)}"/></w:rPr>'
        f'  <w:t>1</w:t>'
        f'</w:r>'
    )
    # end
    run_end = parse_xml(
        f'<w:r {nsdecls("w")}>'
        f'  <w:rPr><w:rFonts w:ascii="{font_name}" w:hAnsi="{font_name}" w:eastAsia="宋体"/>'
        f'  <w:sz w:val="{int(font_size * 2)}"/><w:szCs w:val="{int(font_size * 2)}"/></w:rPr>'
        f'  <w:fldChar w:fldCharType="end"/>'
        f'</w:r>'
    )
    
    # 移除之前添加的空run
    para._element.remove(r_elem)
    
    para._element.append(run_begin)
    para._element.append(run_instr)
    para._element.append(run_sep)
    para._element.append(run_num)
    para._element.append(run_end)
    
    # 设置页码格式和起始页码
    sectPr = section._sectPr
    pgNumType = sectPr.find(qn('w:pgNumType'))
    if pgNumType is not None:
        sectPr.remove(pgNumType)
    
    attrs = f'w:fmt="{fmt}"'
    if start is not None:
        attrs += f' w:start="{start}"'
    pgNumType = parse_xml(f'<w:pgNumType {nsdecls("w")} {attrs}/>')
    sectPr.append(pgNumType)

def clear_footer(section):
    """清空页脚，不显示页码"""
    footer = section.footer
    footer.is_linked_to_previous = False
    for p in footer.paragraphs:
        for child in list(p._element):
            if child.tag == qn('w:r'):
                p._element.remove(child)
        for run in p.runs:
            run.text = ''

def main():
    filepath = r'f:\26毕设单\基于Java的文学兴趣社区平台的设计与实现\基于Java的文学兴趣社区平台的设计与实现_论文.docx'
    
    print(f'正在读取: {filepath}')
    doc = Document(filepath)
    
    # 查找各部分起始段落
    abstract_cn_idx = -1
    abstract_en_idx = -1
    toc_idx = -1
    body_idx = -1
    
    for i, para in enumerate(doc.paragraphs):
        text = para.text.strip()
        if abstract_cn_idx == -1 and text == '摘要' or (text.startswith('摘') and text.endswith('要') and len(text) <= 4):
            # 找中文摘要标题（排除"摘要："这类内容段落）
            if para.style and 'Heading' in str(para.style.name):
                abstract_cn_idx = i
            elif len(text) <= 4:
                abstract_cn_idx = i
        if abstract_en_idx == -1 and ('Abstract' in text or 'ABSTRACT' in text) and len(text) < 20:
            abstract_en_idx = i
        if toc_idx == -1 and (text == '目录' or text == '目  录' or text == '目 录'):
            toc_idx = i
        if body_idx == -1 and text.startswith('1') and '绪论' in text:
            body_idx = i
    
    print(f'中文摘要位置: 段落{abstract_cn_idx}')
    print(f'英文摘要位置: 段落{abstract_en_idx}')
    print(f'目录位置: 段落{toc_idx}')
    print(f'正文位置: 段落{body_idx}')
    
    # 方案：使用分节符把文档分为4个节
    # 节1: 封面+声明（无页码）
    # 节2: 中英文摘要（阿拉伯数字，从1开始）
    # 节3: 目录（罗马数字，从Ⅰ开始）
    # 节4: 正文到致谢（阿拉伯数字，从1开始）
    
    # 需要在摘要、目录、正文前各插入分节符
    # 但python-docx中，分节符是在前一段的sectPr中设置的
    # 即：在摘要段落的前一个段落末尾设置sectPr，表示前面内容属于上一节
    
    # 找到需要分节的段落
    targets = []
    if abstract_cn_idx > 0:
        targets.append(('摘要', abstract_cn_idx))
    if toc_idx > 0:
        targets.append(('目录', toc_idx))
    if body_idx > 0:
        targets.append(('正文', body_idx))
    
    # 在目标段落的前一个段落设置分节符
    # 注意：要从后往前处理，避免索引偏移
    body_elem = doc.element.body
    all_paragraphs = body_elem.findall(qn('w:p'))
    
    for label, idx in sorted(targets, reverse=True):
        if idx > 0 and idx < len(all_paragraphs):
            prev_para = all_paragraphs[idx - 1]
            # 在前一段落末尾添加分节符属性
            pPr = prev_para.find(qn('w:pPr'))
            if pPr is None:
                pPr = parse_xml(f'<w:pPr {nsdecls("w")}/>')
                prev_para.insert(0, pPr)
            
            # 移除已有的sectPr
            existing_sectPr = pPr.find(qn('w:sectPr'))
            if existing_sectPr is not None:
                pPr.remove(existing_sectPr)
            
            # 复制当前文档节的页面设置
            last_sectPr = body_elem.find(qn('w:sectPr'))
            new_sectPr = deepcopy(last_sectPr)
            
            # 设置分节类型为下一页
            sect_type = new_sectPr.find(qn('w:type'))
            if sect_type is not None:
                new_sectPr.remove(sect_type)
            sect_type = parse_xml(f'<w:type {nsdecls("w")} w:val="nextPage"/>')
            new_sectPr.append(sect_type)
            
            # 移除页码类型（稍后单独设置）
            pgNum = new_sectPr.find(qn('w:pgNumType'))
            if pgNum is not None:
                new_sectPr.remove(pgNum)
            
            # 移除页眉页脚引用（稍后重新设置）
            for ref_tag in ['w:headerReference', 'w:footerReference']:
                for ref in new_sectPr.findall(qn(ref_tag)):
                    pass  # 保留页眉引用
            
            pPr.append(new_sectPr)
            print(f'在段落{idx-1}后插入分节符（{label}前）')
    
    # 重新加载节信息
    # python-docx的sections会自动识别分节符
    # 保存并重新打开以刷新节信息
    import tempfile, os
    tmp = os.path.join(os.path.dirname(filepath), '_tmp_thesis.docx')
    doc.save(tmp)
    doc = Document(tmp)
    
    print(f'\n文档共 {len(doc.sections)} 个节')
    for i, sec in enumerate(doc.sections):
        print(f'  节{i+1}: start_type={sec.start_type}')
    
    num_sections = len(doc.sections)
    
    if num_sections >= 4:
        # 节1: 封面/声明 - 无页码
        print('\n设置节1（封面）：无页码')
        clear_footer(doc.sections[0])
        
        # 节2: 摘要 - 阿拉伯数字从1开始
        print('设置节2（摘要）：阿拉伯数字，从1开始')
        add_page_number_to_footer(doc.sections[1], fmt='decimal', start=1)
        
        # 节3: 目录 - 罗马数字从I开始
        print('设置节3（目录）：罗马数字，从Ⅰ开始')
        add_page_number_to_footer(doc.sections[2], fmt='upperRoman', start=1)
        
        # 节4: 正文 - 阿拉伯数字从1开始
        print('设置节4（正文）：阿拉伯数字，从1开始')
        add_page_number_to_footer(doc.sections[3], fmt='decimal', start=1)
        
        # 如果有更多节，继续设置阿拉伯数字
        for i in range(4, num_sections):
            print(f'设置节{i+1}：阿拉伯数字（续）')
            sec = doc.sections[i]
            footer = sec.footer
            footer.is_linked_to_previous = True
    elif num_sections == 3:
        # 可能封面和摘要合在一起了
        print('\n设置节1（封面）：无页码')
        clear_footer(doc.sections[0])
        print('设置节2（目录/摘要）：罗马数字')
        add_page_number_to_footer(doc.sections[1], fmt='upperRoman', start=1)
        print('设置节3（正文）：阿拉伯数字，从1开始')
        add_page_number_to_footer(doc.sections[2], fmt='decimal', start=1)
    elif num_sections == 2:
        print('\n设置节1（封面）：无页码')
        clear_footer(doc.sections[0])
        print('设置节2（正文）：阿拉伯数字，从1开始')
        add_page_number_to_footer(doc.sections[1], fmt='decimal', start=1)
    else:
        # 只有一个节，整体添加页码
        print('只有1个节，添加阿拉伯数字页码')
        add_page_number_to_footer(doc.sections[0], fmt='decimal', start=1)
    
    # 保存
    doc.save(filepath)
    print(f'\n完成！已保存到: {filepath}')
    
    # 清理临时文件
    if os.path.exists(tmp):
        os.remove(tmp)

if __name__ == '__main__':
    main()
