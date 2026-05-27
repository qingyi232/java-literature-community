# -*- coding: utf-8 -*-
"""修改论文DOCX中目录的格式为模板要求的格式
文档结构: P38=目录标题, P39=分节符空段, P40=正文开始
需在P38和P39之间插入目录条目
"""
from docx import Document
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml

SONG = '宋体'
HEI = '黑体'
TNR = 'Times New Roman'

# (级别, 标题文字, 估算页码)
TOC_ITEMS = [
    (0, '1 绪论', 1),
    (1, '1.1 研究背景与意义', 1),
    (1, '1.2 国内外研究现状', 2),
    (1, '1.3 研究内容与方法', 3),
    (1, '1.4 论文组织结构', 4),
    (0, '2 相关技术介绍', 5),
    (1, '2.1 Java语言概述', 5),
    (1, '2.2 Spring Boot框架', 6),
    (1, '2.3 MyBatis-Plus框架', 6),
    (1, '2.4 Vue.js前端框架', 7),
    (1, '2.5 MySQL数据库', 7),
    (1, '2.6 前后端分离架构', 8),
    (0, '3 系统需求分析', 9),
    (1, '3.1 可行性分析', 9),
    (2, '3.1.1 技术可行性', 9),
    (2, '3.1.2 经济可行性', 10),
    (2, '3.1.3 操作可行性', 10),
    (1, '3.2 功能需求分析', 11),
    (1, '3.3 非功能需求分析', 12),
    (1, '3.4 用例分析', 13),
    (0, '4 系统设计', 14),
    (1, '4.1 系统架构设计', 14),
    (1, '4.2 功能模块设计', 15),
    (1, '4.3 数据库设计', 16),
    (2, '4.3.1 概念结构设计', 16),
    (2, '4.3.2 逻辑结构设计', 17),
    (1, '4.4 接口设计', 19),
    (0, '5 系统实现', 21),
    (1, '5.1 开发环境', 21),
    (1, '5.2 用户模块实现', 22),
    (1, '5.3 文章模块实现', 24),
    (1, '5.4 圈子模块实现', 26),
    (1, '5.5 互动功能实现', 27),
    (1, '5.6 管理后台实现', 28),
    (0, '6 系统测试', 30),
    (1, '6.1 测试环境', 30),
    (1, '6.2 功能测试', 31),
    (1, '6.3 性能测试', 34),
    (1, '6.4 兼容性测试', 35),
    (1, '6.5 测试结论', 35),
    (0, '7 总结与展望', 36),
    (1, '7.1 总结', 36),
    (1, '7.2 展望', 37),
    (0, '参考文献', 38),
    (0, '致谢', 39),
]


def make_run_xml(text, font_cn, font_en, size_pt, bold=False):
    sz = int(size_pt * 2)
    b = '<w:b/><w:bCs/>' if bold else ''
    return (
        f'<w:r {nsdecls("w")}>'
        f'<w:rPr>'
        f'<w:rFonts w:ascii="{font_en}" w:hAnsi="{font_en}" w:eastAsia="{font_cn}"/>'
        f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>'
        f'{b}'
        f'</w:rPr>'
        f'<w:t xml:space="preserve">{text}</w:t>'
        f'</w:r>'
    )


def make_tab_run_xml(font_cn, font_en, size_pt):
    sz = int(size_pt * 2)
    return (
        f'<w:r {nsdecls("w")}>'
        f'<w:rPr>'
        f'<w:rFonts w:ascii="{font_en}" w:hAnsi="{font_en}" w:eastAsia="{font_cn}"/>'
        f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>'
        f'</w:rPr>'
        f'<w:tab/>'
        f'</w:r>'
    )


def main():
    filepath = r'f:\26毕设单\基于Java的文学兴趣社区平台的设计与实现\基于Java的文学兴趣社区平台的设计与实现_论文.docx'
    print(f'读取: {filepath}')
    doc = Document(filepath)

    # 计算tab stop位置（页面文本宽度）
    sec = doc.sections[0]
    text_width_emu = int(sec.page_width) - int(sec.left_margin) - int(sec.right_margin)
    tab_pos = int(text_width_emu / 914400 * 1440)  # EMU -> twips
    print(f'文本宽度: {text_width_emu/360000:.1f}cm, tab位置: {tab_pos} twips')

    # 查找目录标题段落
    toc_idx = -1
    for i, p in enumerate(doc.paragraphs):
        clean = p.text.replace(' ', '').replace('\u3000', '').replace('\u25a1', '').strip()
        if clean == '目录':
            toc_idx = i
            print(f'目录标题: 段落{i} = "{p.text}"')
            break

    if toc_idx < 0:
        print('错误: 未找到目录标题!')
        return

    # 确认下一个段落是分节符段落（P39）
    sect_para = doc.paragraphs[toc_idx + 1]
    sect_elem = sect_para._element
    sect_pPr = sect_elem.find(qn('w:pPr'))
    has_sect = sect_pPr is not None and sect_pPr.find(qn('w:sectPr')) is not None
    print(f'段落{toc_idx+1}: 分节符={has_sect}, text="{sect_para.text}"')

    # === 1. 格式化目录标题 ===
    title_elem = doc.paragraphs[toc_idx]._element

    # 清除现有runs
    for r in list(title_elem.findall(qn('w:r'))):
        title_elem.remove(r)

    # 设置段落格式
    pPr = title_elem.find(qn('w:pPr'))
    if pPr is None:
        pPr = parse_xml(f'<w:pPr {nsdecls("w")}/>')
        title_elem.insert(0, pPr)

    for tag in ['w:jc', 'w:spacing', 'w:ind', 'w:tabs', 'w:pStyle']:
        el = pPr.find(qn(tag))
        if el is not None:
            pPr.remove(el)

    pPr.append(parse_xml(f'<w:jc {nsdecls("w")} w:val="center"/>'))
    # 段前12pt=240, 段后12pt=240, 行距1.5倍=360
    pPr.append(parse_xml(
        f'<w:spacing {nsdecls("w")} w:before="240" w:after="240" '
        f'w:line="360" w:lineRule="auto"/>'
    ))
    pPr.append(parse_xml(f'<w:ind {nsdecls("w")} w:left="0" w:firstLine="0"/>'))

    # 添加标题文字
    title_elem.append(parse_xml(make_run_xml('目\u3000\u3000录', HEI, TNR, 18, bold=True)))
    print('  标题: 黑体三号(18pt)加粗, 居中')

    # === 2. 在标题和分节符段落之间插入目录条目 ===
    insert_after = title_elem

    for level, text, page_num in TOC_ITEMS:
        font_cn = HEI if level == 0 else SONG
        bold = (level == 0)
        indent = level * 2 * 240  # 每级缩进2字符(1字符≈12pt=240半磅twips)
        sp_before = 120 if level == 0 else 0  # 一级标题段前6pt

        para_xml = (
            f'<w:p {nsdecls("w")}>'
            f'<w:pPr>'
            f'<w:spacing w:before="{sp_before}" w:after="0" '
            f'w:line="400" w:lineRule="exact"/>'
            f'<w:ind w:left="{indent}" w:firstLine="0"/>'
            f'<w:tabs>'
            f'<w:tab w:val="right" w:leader="dot" w:pos="{tab_pos}"/>'
            f'</w:tabs>'
            f'</w:pPr>'
            f'</w:p>'
        )
        new_p = parse_xml(para_xml)

        # 文字
        new_p.append(parse_xml(make_run_xml(text, font_cn, TNR, 12, bold)))
        # tab（产生点线）
        new_p.append(parse_xml(make_tab_run_xml(font_cn, TNR, 12)))
        # 页码
        new_p.append(parse_xml(make_run_xml(str(page_num), TNR, TNR, 12)))

        insert_after.addnext(new_p)
        insert_after = new_p

    print(f'  插入 {len(TOC_ITEMS)} 个目录条目')
    print('  一级: 黑体小四(12pt)加粗, 段前6pt')
    print('  二/三级: 宋体小四(12pt), 每级缩进2字符')
    print('  点状前导符 + 右对齐页码')

    doc.save(filepath)
    print(f'\n保存完成: {filepath}')
    print('注意: 页码为估算值，请在Word中核对并修正。')


if __name__ == '__main__':
    main()
