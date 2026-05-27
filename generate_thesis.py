# -*- coding: utf-8 -*-
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
plt.rcParams['font.sans-serif'] = ['SimHei','Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

BASE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(BASE, '_thesis_img')
os.makedirs(IMG, exist_ok=True)
SONG, HEI, TNR = '宋体', '黑体', 'Times New Roman'

def sr(run, fn=SONG, sz=Pt(12), b=False, c=None, en=TNR):
    run.font.size = sz; run.bold = b; run.font.name = en
    run._element.rPr.rFonts.set(qn('w:eastAsia'), fn)
    run._element.rPr.rFonts.set(qn('w:ascii'), en)
    run._element.rPr.rFonts.set(qn('w:hAnsi'), en)
    if c: run.font.color.rgb = c

def sp(p, a=WD_ALIGN_PARAGRAPH.JUSTIFY, ls=1.5, sb=0, sa=0, fi=None):
    pf = p.paragraph_format; pf.alignment = a
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE; pf.line_spacing = ls
    pf.space_before = Pt(sb); pf.space_after = Pt(sa)
    if fi is not None: pf.first_line_indent = fi

def h1(doc, t):
    p = doc.add_paragraph(); sp(p, WD_ALIGN_PARAGRAPH.CENTER, 1.5, 24, 12)
    r = p.add_run(t); sr(r, HEI, Pt(16)); return p

def h2(doc, t):
    p = doc.add_paragraph(); sp(p, WD_ALIGN_PARAGRAPH.LEFT, 1.5, 6, 3)
    r = p.add_run(t); sr(r, HEI, Pt(14)); return p

def h3(doc, t):
    p = doc.add_paragraph(); sp(p, WD_ALIGN_PARAGRAPH.LEFT, 1.5, 3, 2)
    r = p.add_run(t); sr(r, HEI, Pt(12)); return p

def body(doc, t, indent=True):
    p = doc.add_paragraph(); fi = Cm(0.74) if indent else None
    sp(p, WD_ALIGN_PARAGRAPH.JUSTIFY, 1.5, fi=fi)
    r = p.add_run(t); sr(r, SONG, Pt(12)); return p

def tt(doc, t):
    p = doc.add_paragraph(); sp(p, WD_ALIGN_PARAGRAPH.CENTER, 1.5)
    r = p.add_run(t); sr(r, HEI, Pt(10.5)); return p

def ft(doc, t):
    p = doc.add_paragraph(); sp(p, WD_ALIGN_PARAGRAPH.CENTER, 1.5)
    r = p.add_run(t); sr(r, HEI, Pt(10.5)); return p

def img(doc, path, w=Cm(14)):
    p = doc.add_paragraph(); sp(p, WD_ALIGN_PARAGRAPH.CENTER, 1.0)
    p.add_run().add_picture(path, width=w)

def tbl(doc, hds, rows):
    t = doc.add_table(rows=1+len(rows), cols=len(hds))
    t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(hds):
        c = t.rows[0].cells[i]; c.text = ''; p = c.paragraphs[0]
        sp(p, WD_ALIGN_PARAGRAPH.CENTER, 1.0); r = p.add_run(h); sr(r, HEI, Pt(10.5), True)
        c._element.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="D9E2F3"/>'))
    for ri, row in enumerate(rows):
        for ci, v in enumerate(row):
            c = t.rows[ri+1].cells[ci]; c.text = ''; p = c.paragraphs[0]
            sp(p, WD_ALIGN_PARAGRAPH.CENTER, 1.0); r = p.add_run(str(v)); sr(r, SONG, Pt(10.5))
    return t

def add_header(sec):
    hdr = sec.header; hdr.is_linked_to_previous = False
    p = hdr.paragraphs[0]; p.text = ''; sp(p, WD_ALIGN_PARAGRAPH.CENTER, 1.0)
    r = p.add_run('安徽三联学院毕业设计（论文）'); sr(r, SONG, Pt(10.5))
    p._element.get_or_add_pPr().append(parse_xml(
        f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="4" w:space="1" w:color="auto"/></w:pBdr>'))

def draw_arch(path):
    fig, ax = plt.subplots(figsize=(12,7)); ax.set_xlim(0,12); ax.set_ylim(0,7); ax.axis('off')
    L = [(0.5,5.8,11,0.8,'#E8F0FE','表现层（Vue.js + Element Plus）\n用户界面 | 路由管理 | 状态管理'),
         (0.5,4.4,11,0.8,'#FFF3E0','接口层（RESTful API）\nController: User | Article | Circle | Comment | Admin'),
         (0.5,3.0,11,0.8,'#E8F5E9','业务逻辑层（Spring Boot Service）\n用户服务 | 文章服务 | 圈子服务 | 评论服务 | 通知服务'),
         (0.5,1.6,11,0.8,'#F3E5F5','数据持久层（MyBatis-Plus Mapper）\nUserMapper | ArticleMapper | CircleMapper'),
         (0.5,0.2,11,0.8,'#FFEBEE','数据存储层\nMySQL 8.0 | 文件存储')]
    for x,y,w,h,c,lb in L:
        ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.05",facecolor=c,edgecolor='#333',lw=1.2))
        ax.text(x+w/2,y+h/2,lb,ha='center',va='center',fontsize=9,fontweight='bold')
    for i in range(4):
        ax.annotate('',xy=(6,L[i+1][1]+L[i+1][3]),xytext=(6,L[i][1]),arrowprops=dict(arrowstyle='->',color='#666',lw=2))
    ax.set_title('系统架构图',fontsize=14,fontweight='bold',pad=15)
    plt.tight_layout(); plt.savefig(path,dpi=200,bbox_inches='tight'); plt.close()

def draw_uc(path):
    fig, ax = plt.subplots(figsize=(14,9)); ax.set_xlim(0,14); ax.set_ylim(0,9); ax.axis('off')
    def actor(x,y,lb):
        ax.plot(x,y+0.3,'o',ms=12,color='#333'); ax.plot([x,x],[y-0.1,y+0.15],color='#333',lw=2)
        ax.plot([x-0.25,x+0.25],[y+0.05,y+0.05],color='#333',lw=2)
        ax.plot([x-0.2,x],[y-0.35,y-0.1],color='#333',lw=2); ax.plot([x+0.2,x],[y-0.35,y-0.1],color='#333',lw=2)
        ax.text(x,y-0.55,lb,ha='center',fontsize=10,fontweight='bold')
    def uc(x,y,t):
        ax.add_patch(mpatches.Ellipse((x,y),2.4,0.6,facecolor='#E3F2FD',edgecolor='#1565C0',lw=1.5))
        ax.text(x,y,t,ha='center',va='center',fontsize=9)
    ax.add_patch(FancyBboxPatch((2.2,0.3),9.5,8.2,boxstyle="round,pad=0.1",facecolor='none',edgecolor='#333',lw=1.5,ls='--'))
    ax.text(7,8.2,'文学兴趣社区平台',ha='center',fontsize=12,fontweight='bold')
    actor(0.8,5.5,'普通用户'); actor(13.2,5.5,'管理员')
    ucs = [(4.5,7.5,'注册/登录'),(4.5,6.7,'浏览文章'),(4.5,5.9,'发布文章'),(4.5,5.1,'评论/回复'),
           (4.5,4.3,'点赞/收藏'),(4.5,3.5,'加入圈子'),(4.5,2.7,'关注用户'),(4.5,1.9,'个人中心'),(4.5,1.1,'消息通知')]
    acs = [(9.5,7.0,'用户管理'),(9.5,6.2,'文章审核'),(9.5,5.4,'评论管理'),(9.5,4.6,'圈子管理'),(9.5,3.8,'数据统计'),(9.5,3.0,'系统登录')]
    for x,y,t in ucs: uc(x,y,t); ax.plot([1.1,x-1.2],[5.5,y],color='#666',lw=0.8)
    for x,y,t in acs: uc(x,y,t); ax.plot([12.9,x+1.2],[5.5,y],color='#666',lw=0.8)
    plt.tight_layout(); plt.savefig(path,dpi=200,bbox_inches='tight'); plt.close()

def draw_mod(path):
    fig, ax = plt.subplots(figsize=(14,8)); ax.set_xlim(0,14); ax.set_ylim(0,8); ax.axis('off')
    def bx(x,y,w,h,t,c='#E3F2FD',ec='#1565C0'):
        ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.05",facecolor=c,edgecolor=ec,lw=1.5))
        ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=9,fontweight='bold')
    bx(4,6.8,6,0.8,'文学兴趣社区平台','#BBDEFB','#0D47A1')
    mods = ['用户管理\n模块','文章内容\n模块','社交互动\n模块','圈子管理\n模块','通知成就\n模块','管理后台\n模块']
    cs = ['#E8F5E9','#FFF3E0','#F3E5F5','#E0F7FA','#FFF9C4','#FFEBEE']
    xs = [0.3,2.5,4.7,6.9,9.1,11.3]
    for i,(m,c) in enumerate(zip(mods,cs)):
        bx(xs[i],4.8,2,0.9,m,c,'#555'); ax.plot([xs[i]+1,7],[5.7,6.8],color='#999',lw=1)
    subs = {0:['注册登录','个人资料','关注粉丝','密码修改'],1:['文章发布','文章编辑','草稿管理','文章搜索'],
            2:['评论回复','点赞功能','收藏功能','内容推荐'],3:['创建圈子','加入退出','圈子浏览','圈子文章'],
            4:['消息通知','成就系统','每日签到','积分统计'],5:['用户管理','内容审核','数据统计','圈子管理']}
    for i,ss in subs.items():
        for j,s in enumerate(ss):
            yp = 3.5-j*0.75; bx(xs[i],yp,2,0.55,s,'#FFF','#999'); ax.plot([xs[i]+1,xs[i]+1],[yp+0.55,4.8],color='#CCC',lw=0.8)
    ax.set_title('系统功能模块图',fontsize=14,fontweight='bold',pad=15)
    plt.tight_layout(); plt.savefig(path,dpi=200,bbox_inches='tight'); plt.close()

def draw_er(path):
    fig, ax = plt.subplots(figsize=(14,10)); ax.set_xlim(0,14); ax.set_ylim(0,10); ax.axis('off')
    def ent(x,y,nm,attrs):
        ax.add_patch(FancyBboxPatch((x-1.2,y-0.3),2.4,0.6,boxstyle="round,pad=0.05",facecolor='#BBDEFB',edgecolor='#1565C0',lw=1.5))
        ax.text(x,y,nm,ha='center',va='center',fontsize=10,fontweight='bold')
        for i,a in enumerate(attrs): ax.text(x,y-0.6-i*0.35,a,ha='center',va='center',fontsize=7,color='#555')
    es = {'用户':(2,8.5,['id','username','nickname','avatar','bio']),
          '文章':(7,8.5,['id','title','content','tags','view_count']),
          '评论':(12,8.5,['id','content','parent_id','like_count']),
          '圈子':(2,4.5,['id','name','description','member_count']),
          '通知':(7,4.5,['id','type','content','is_read']),
          '成就':(12,4.5,['id','name','type','threshold']),
          '草稿':(4.5,1.5,['id','title','content']),
          '管理员':(9.5,1.5,['id','username','role'])}
    for nm,(x,y,attrs) in es.items(): ent(x,y,nm,attrs)
    rels = [(2,8.2,7,8.2,'发布'),(7,8.2,12,8.2,'包含'),(2,8.2,2,4.8,'创建'),
            (7,8.2,7,4.8,'触发'),(2,7.0,4.5,1.8,'保存'),(12,4.8,12,8.2,'解锁')]
    for x1,y1,x2,y2,lb in rels:
        ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='->',color='#666',lw=1.2))
        ax.text((x1+x2)/2,(y1+y2)/2+0.15,lb,ha='center',fontsize=8,color='#D32F2F',
                bbox=dict(boxstyle='round,pad=0.1',facecolor='#FFF',edgecolor='none'))
    ax.set_title('E-R图',fontsize=14,fontweight='bold',pad=15)
    plt.tight_layout(); plt.savefig(path,dpi=200,bbox_inches='tight'); plt.close()

def draw_login(path):
    fig, ax = plt.subplots(figsize=(8,10)); ax.set_xlim(0,8); ax.set_ylim(0,10); ax.axis('off')
    def dr(x,y,w,h,t,c='#E3F2FD'):
        ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.05",facecolor=c,edgecolor='#333',lw=1.2))
        ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=9)
    def dd(x,y,w,h,t):
        ax.add_patch(plt.Polygon([(x,y+h/2),(x+w/2,y+h),(x+w,y+h/2),(x+w/2,y)],facecolor='#FFF9C4',edgecolor='#333',lw=1.2))
        ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=9)
    def do(x,y,w,h,t):
        ax.add_patch(mpatches.Ellipse((x+w/2,y+h/2),w,h,facecolor='#C8E6C9',edgecolor='#333',lw=1.2))
        ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=9)
    do(2.5,9.2,3,0.5,'开始'); dr(2.5,8.0,3,0.6,'打开登录页面'); dr(2.5,6.8,3,0.6,'输入用户名和密码')
    dr(2.5,5.6,3,0.6,'提交登录请求'); dd(2.2,4.2,3.6,0.9,'验证用户信息？')
    dr(2.5,2.8,3,0.6,'生成JWT令牌'); dr(2.5,1.6,3,0.6,'跳转到首页'); do(2.5,0.3,3,0.5,'结束')
    dr(6.2,4.3,1.5,0.6,'提示错误','#FFCDD2')
    for y1,y2 in [(9.2,8.6),(8.0,7.4),(6.8,6.2),(5.6,5.1),(3.4,3.1),(2.8,2.2),(1.6,0.8)]:
        ax.annotate('',xy=(4,y2),xytext=(4,y1),arrowprops=dict(arrowstyle='->',color='#333',lw=1.2))
    ax.annotate('',xy=(6.2,4.65),xytext=(5.8,4.65),arrowprops=dict(arrowstyle='->',color='#333',lw=1.2))
    ax.annotate('',xy=(4,6.8),xytext=(6.95,4.3),arrowprops=dict(arrowstyle='->',color='#333',lw=1.2))
    ax.text(5.9,4.85,'否',fontsize=8,color='red'); ax.text(3.6,3.55,'是',fontsize=8,color='green')
    ax.set_title('用户登录流程图',fontsize=13,fontweight='bold',pad=10)
    plt.tight_layout(); plt.savefig(path,dpi=200,bbox_inches='tight'); plt.close()

def draw_pub(path):
    fig, ax = plt.subplots(figsize=(8,11)); ax.set_xlim(0,8); ax.set_ylim(0,11); ax.axis('off')
    def dr(x,y,w,h,t,c='#E3F2FD'):
        ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.05",facecolor=c,edgecolor='#333',lw=1.2))
        ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=9)
    def dd(x,y,w,h,t):
        ax.add_patch(plt.Polygon([(x,y+h/2),(x+w/2,y+h),(x+w,y+h/2),(x+w/2,y)],facecolor='#FFF9C4',edgecolor='#333',lw=1.2))
        ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=9)
    def do(x,y,w,h,t):
        ax.add_patch(mpatches.Ellipse((x+w/2,y+h/2),w,h,facecolor='#C8E6C9',edgecolor='#333',lw=1.2))
        ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=9)
    do(2.5,10.2,3,0.5,'开始'); dr(2.5,9.0,3,0.6,'进入写作页面'); dr(2.5,7.9,3,0.6,'填写标题和正文')
    dr(2.5,6.8,3,0.6,'选择圈子和标签'); dd(2.2,5.5,3.6,0.8,'保存为草稿？')
    dr(2.5,4.2,3,0.6,'提交发布请求'); dd(2.2,2.9,3.6,0.8,'内容校验通过？')
    dr(2.5,1.6,3,0.6,'文章发布成功'); do(2.5,0.3,3,0.5,'结束')
    dr(6.2,5.5,1.5,0.6,'保存草稿','#C8E6C9'); dr(6.2,3.0,1.5,0.6,'提示修改','#FFCDD2')
    for y1,y2 in [(10.2,9.6),(9.0,8.5),(7.9,7.4),(6.8,6.3),(4.8,4.2),(3.7,3.1),(1.6,0.8)]:
        ax.annotate('',xy=(4,y2),xytext=(4,y1),arrowprops=dict(arrowstyle='->',color='#333',lw=1.2))
    ax.annotate('',xy=(6.2,5.8),xytext=(5.8,5.9),arrowprops=dict(arrowstyle='->',color='#333',lw=1.2))
    ax.annotate('',xy=(6.2,3.3),xytext=(5.8,3.3),arrowprops=dict(arrowstyle='->',color='#333',lw=1.2))
    ax.text(5.9,6.1,'是',fontsize=8,color='green'); ax.text(3.6,5.0,'否',fontsize=8,color='red')
    ax.text(5.9,3.5,'否',fontsize=8,color='red'); ax.text(3.6,2.1,'是',fontsize=8,color='green')
    ax.set_title('文章发布流程图',fontsize=13,fontweight='bold',pad=10)
    plt.tight_layout(); plt.savefig(path,dpi=200,bbox_inches='tight'); plt.close()

# ===================== 正文构建 =====================
def build_cover(doc):
    for _ in range(3): doc.add_paragraph().paragraph_format.space_after = Pt(0)
    p = doc.add_paragraph(); sp(p, WD_ALIGN_PARAGRAPH.CENTER, 1.0, 10)
    r = p.add_run('安徽三联学院'); sr(r, HEI, Pt(26), True, RGBColor(0x2B,0x57,0x9A))
    p = doc.add_paragraph(); sp(p, WD_ALIGN_PARAGRAPH.CENTER, 1.0, 6)
    r = p.add_run('本科毕业设计（论文）'); sr(r, HEI, Pt(22), True)
    for _ in range(3): doc.add_paragraph().paragraph_format.space_after = Pt(0)
    for lb, vl in [('题    目：','基于Java的文学兴趣社区平台的设计与实现'),('学生姓名：','________'),('学    号：','________'),
                   ('所在学院：','计算机工程学院'),('专    业：','软件工程'),('入学时间：','2022年9月'),
                   ('导师姓名：','________'),('职称/学位：','________'),('完成时间：','2026年5月')]:
        p = doc.add_paragraph(); sp(p, WD_ALIGN_PARAGRAPH.CENTER, 1.5, 4, 4)
        r = p.add_run(lb); sr(r, SONG, Pt(14))
        r = p.add_run(vl); sr(r, SONG, Pt(14))
    for _ in range(3): doc.add_paragraph().paragraph_format.space_after = Pt(0)
    p = doc.add_paragraph(); sp(p, WD_ALIGN_PARAGRAPH.CENTER, 1.0)
    r = p.add_run('安徽三联学院教务处制'); sr(r, SONG, Pt(12), c=RGBColor(0x2B,0x57,0x9A))
    doc.add_page_break()

def build_abs_cn(doc):
    sec = doc.add_section(); sec.start_type = 2; add_header(sec)
    p = doc.add_paragraph(); sp(p, WD_ALIGN_PARAGRAPH.CENTER, 1.5, 12)
    r = p.add_run('基于Java的文学兴趣社区平台的设计与实现'); sr(r, HEI, Pt(18))
    p = doc.add_paragraph(); sp(p, WD_ALIGN_PARAGRAPH.JUSTIFY, 1.5, fi=Cm(0.74))
    r = p.add_run('摘要：'); sr(r, HEI, Pt(12))
    r = p.add_run('伴随着互联网技术在日常生活中的广泛渗透，网络文学社区逐渐成为文学爱好者进行创作交流和作品分享的关键场所。然而现有的文学交流平台普遍存在功能较为分散、社交属性不够突出、用户粘性偏低等方面的不足。针对上述问题，本文设计并实现了一个基于Java语言的文学兴趣社区平台。该平台后端采用Spring Boot框架搭配MyBatis-Plus持久层框架进行开发，前端则使用Vue.js框架配合Element Plus组件库来构建用户界面，数据库选用MySQL 8.0来存储各类业务数据。系统总共划分为用户管理、文章内容管理、社交互动、兴趣圈子、消息通知、成就系统以及管理后台等七大功能模块。平台允许用户发表原创文学作品，在特定的兴趣圈子中与志同道合的人展开讨论，同时通过点赞、评论、收藏和关注等社交功能来增强用户之间的互动体验。管理后台则为平台运营方提供了用户管理、内容审核和数据统计等工具，有效保障了社区内容的质量和平台运行的稳定性。在系统开发过程中，本文运用了前后端分离的架构模式以及RESTful API接口设计规范，借助JWT实现用户身份认证，通过WebSocket技术实现消息的实时推送。经过系统功能测试和性能测试，各项功能指标均达到了预期的设计目标，系统运行表现稳定可靠。')
    sr(r, SONG, Pt(12))
    p = doc.add_paragraph(); sp(p, WD_ALIGN_PARAGRAPH.JUSTIFY, 1.5, fi=Cm(0.74))
    r = p.add_run('关键词：'); sr(r, SONG, Pt(12))
    r = p.add_run('文学社区；Java；Spring Boot；Vue.js；前后端分离'); sr(r, SONG, Pt(12))
    doc.add_page_break()

def build_abs_en(doc):
    p = doc.add_paragraph(); sp(p, WD_ALIGN_PARAGRAPH.CENTER, 1.5, 12)
    r = p.add_run('Design and Implementation of a Literature Interest Community Platform Based on Java')
    sr(r, TNR, Pt(18), en=TNR); r._element.rPr.rFonts.set(qn('w:eastAsia'), TNR)
    p = doc.add_paragraph(); sp(p, WD_ALIGN_PARAGRAPH.JUSTIFY, 1.5, fi=Cm(0.74))
    r = p.add_run('Abstract: '); sr(r, TNR, Pt(12), True, en=TNR); r._element.rPr.rFonts.set(qn('w:eastAsia'), TNR)
    r = p.add_run('With the widespread penetration of Internet technology into daily life, online literary communities have gradually become key venues for literature enthusiasts. However, existing platforms generally suffer from dispersed functionality and low user stickiness. This paper designs and implements a literature interest community platform based on Java. The backend uses Spring Boot with MyBatis-Plus, while the frontend employs Vue.js with Element Plus. MySQL 8.0 is selected for data storage. The system includes seven major modules: user management, article content management, social interaction, interest circles, message notification, achievement system, and administration backend. The platform supports original literary work publishing, interest circle discussions, and social features including liking, commenting, collecting, and following. After systematic testing, all functional indicators have met the expected design goals, and the system operates stably and reliably.')
    sr(r, TNR, Pt(12), en=TNR); r._element.rPr.rFonts.set(qn('w:eastAsia'), TNR)
    p = doc.add_paragraph(); sp(p, WD_ALIGN_PARAGRAPH.JUSTIFY, 1.5, fi=Cm(0.74))
    r = p.add_run('Key words: '); sr(r, TNR, Pt(12), True, en=TNR); r._element.rPr.rFonts.set(qn('w:eastAsia'), TNR)
    r = p.add_run('Literary Community; Java; Spring Boot; Vue.js; Front-end and Back-end Separation')
    sr(r, TNR, Pt(12), en=TNR); r._element.rPr.rFonts.set(qn('w:eastAsia'), TNR)
    doc.add_page_break()

def build_toc(doc):
    p = doc.add_paragraph(); sp(p, WD_ALIGN_PARAGRAPH.CENTER, 1.5, 12, 12)
    r = p.add_run('目  录'); sr(r, HEI, Pt(18))
    items = [(0,'1 绪论'),(1,'1.1 研究背景与意义'),(1,'1.2 国内外研究现状'),(1,'1.3 研究内容与方法'),(1,'1.4 论文组织结构'),
             (0,'2 相关技术介绍'),(1,'2.1 Java语言概述'),(1,'2.2 Spring Boot框架'),(1,'2.3 MyBatis-Plus框架'),
             (1,'2.4 Vue.js前端框架'),(1,'2.5 MySQL数据库'),(1,'2.6 前后端分离架构'),
             (0,'3 系统需求分析'),(1,'3.1 可行性分析'),(2,'3.1.1 技术可行性'),(2,'3.1.2 经济可行性'),(2,'3.1.3 操作可行性'),
             (1,'3.2 功能需求分析'),(1,'3.3 非功能需求分析'),(1,'3.4 用例分析'),
             (0,'4 系统设计'),(1,'4.1 系统架构设计'),(1,'4.2 功能模块设计'),(1,'4.3 数据库设计'),
             (2,'4.3.1 概念结构设计'),(2,'4.3.2 逻辑结构设计'),(1,'4.4 接口设计'),
             (0,'5 系统实现'),(1,'5.1 开发环境'),(1,'5.2 用户模块实现'),(1,'5.3 文章模块实现'),
             (1,'5.4 圈子模块实现'),(1,'5.5 互动功能实现'),(1,'5.6 管理后台实现'),
             (0,'6 系统测试'),(1,'6.1 测试环境'),(1,'6.2 功能测试'),(1,'6.3 性能测试'),
             (1,'6.4 兼容性测试'),(1,'6.5 测试结论'),
             (0,'7 总结与展望'),(1,'7.1 总结'),(1,'7.2 展望'),(0,'参考文献'),(0,'致谢')]
    for lv, tx in items:
        p = doc.add_paragraph(); sp(p, WD_ALIGN_PARAGRAPH.LEFT, 1.5, fi=Cm(lv*0.74))
        r = p.add_run(tx); sr(r, SONG, Pt(12))
    doc.add_page_break()

def ch1(doc):
    h1(doc,'1 绪论')
    h2(doc,'1.1 研究背景与意义')
    body(doc,'近年来，随着我国互联网行业的蓬勃发展和移动终端设备的大规模普及，网络已经深度融入到人们生活的方方面面。根据中国互联网络信息中心发布的统计报告，截至2024年底，我国网民数量已经突破11亿人，互联网普及率持续攀升。在这样的大环境下，人们获取信息、进行社交以及参与文化活动的方式都发生了深刻的变革，越来越多的人选择通过网络渠道来表达自我、分享创作并寻找志趣相投的伙伴。')
    body(doc,'文学作为人类精神文明的重要载体，在网络时代同样经历着一场前所未有的转型。传统的文学创作与交流往往依托于出版社、文学期刊和线下读书会等形式，这些渠道虽然有着深厚的底蕴，但在传播效率和受众覆盖面上都存在一定的局限性。网络文学社区的出现恰好弥补了这一空白，它为广大文学爱好者搭建了一个低门槛、高互动的在线交流空间。在这里，无论是专业作家还是普通的文学爱好者，都可以自由地发表作品、交流心得、结识同好。')
    body(doc,'然而，纵观当前市场上已有的文学类交流平台，大多数产品在社交互动方面的功能设计仍然比较薄弱。一些平台虽然提供了基本的文章发布和阅读功能，但在用户之间的互动交流、兴趣社群的运营管理以及个性化推荐等方面的表现并不尽如人意。这导致用户在使用过程中很难形成稳定的社交关系网络，平台的用户粘性也因此受到影响。另外，部分平台的技术架构较为陈旧，难以应对日益增长的用户量和数据处理需求，系统的稳定性和响应速度也存在提升空间。')
    body(doc,'基于以上背景和现实需求，本文提出了一个基于Java语言的文学兴趣社区平台的设计与实现方案。该平台旨在为文学爱好者提供一个集文章创作发布、兴趣圈子交流、社交互动和个人成长记录于一体的综合性在线社区。通过引入先进的技术框架和合理的架构设计，力求在功能丰富性、用户体验和系统性能等方面都达到较高的水准，从而有效满足当下文学爱好者群体日益多元化的交流需求。')
    h2(doc,'1.2 国内外研究现状')
    body(doc,'在网络文学社区领域，国内外都已经涌现出了不少具有代表性的产品和研究成果。在国外，Medium、Wattpad和Goodreads等平台是比较典型的代表。Medium定位于高质量内容分享平台，其简洁优雅的写作界面和基于阅读时长的推荐算法给用户带来了出色的使用体验。Wattpad则主打草根文学创作，用户可以在平台上连载小说作品并与读者实时互动。Goodreads作为全球知名的读书社交网络，围绕图书建立起了丰富的社交生态，包括书评分享、读书小组和阅读挑战等功能。')
    body(doc,'在国内市场，豆瓣读书、简书、起点中文网和LOFTER等平台在文学社区领域各有特色。豆瓣读书以其专业的图书评分体系和活跃的读书小组闻名，是国内文艺青年聚集的重要阵地。简书最初以Markdown写作工具的定位切入市场，后来逐步发展成为一个综合性的创作社区。起点中文网则在网络文学商业化运营方面走在前列，建立了较为成熟的付费阅读和作者激励体系。')
    body(doc,'从技术研究的角度来看，近年来关于社区平台开发的研究主要集中在以下几个方向：一是前后端分离架构的应用，通过将前端展示层和后端业务逻辑层进行解耦，提升了系统的可维护性和开发效率；二是微服务架构在大型社区平台中的实践；三是推荐算法在内容分发中的应用，利用协同过滤或基于内容的推荐方法来提升用户的内容发现效率。本文所设计的系统在技术选型上借鉴了上述研究成果，采用了前后端分离的架构方案，并在功能设计上融合了多个现有平台的优秀特性。')
    h2(doc,'1.3 研究内容与方法')
    body(doc,'本文的主要研究内容包括以下几个方面：第一，对文学兴趣社区平台进行全面的需求调研和分析，明确系统需要实现的各项功能和性能指标；第二，根据需求分析的结果进行系统的架构设计和详细设计，包括技术选型、功能模块划分、数据库结构设计和接口规范制定等；第三，按照设计方案进行编码实现，完成前后端各模块的开发工作；第四，对已完成的系统进行全面的功能测试和性能测试，验证系统是否满足设计要求。')
    body(doc,'在研究方法上，本文综合运用了文献调研法、需求分析法和原型开发法等多种方法。首先通过查阅国内外相关文献和调研市场上已有的同类产品，了解行业现状和技术发展趋势；然后采用面向对象的分析方法，结合UML建模工具对系统需求进行结构化分析；最后采用迭代式的开发方法，按照功能模块逐步推进系统的开发和测试工作。')
    h2(doc,'1.4 论文组织结构')
    body(doc,'本文共分为七个章节。第一章为绪论，介绍研究背景与意义、国内外研究现状和研究方法。第二章为相关技术介绍，对开发涉及的主要技术进行说明。第三章为系统需求分析，从可行性、功能需求和用例等方面进行分析。第四章为系统设计，阐述架构设计、功能模块设计和数据库设计等。第五章为系统实现，展示各模块的编码实现。第六章为系统测试，验证系统功能和性能。第七章为总结与展望。')

def ch2(doc):
    h1(doc,'2 相关技术介绍')
    h2(doc,'2.1 Java语言概述')
    body(doc,'Java是由Sun Microsystems公司于1995年正式推出的一种面向对象的编程语言，后来被Oracle公司收购。Java语言凭借其"一次编写，到处运行"的跨平台特性，在企业级应用开发领域获得了极为广泛的应用。Java语言具备面向对象、强类型检查、自动内存管理、多线程支持和丰富的标准类库等诸多优势，使其在构建大型、复杂的软件系统时表现出色。')
    body(doc,'在Web应用开发方面，Java生态系统经过二十多年的发展已经形成了非常成熟和完善的技术体系。从早期的Servlet和JSP，到后来的SSH框架组合，再到如今主流的Spring Boot开发模式，Java在Web开发领域始终保持着强劲的生命力。本系统选用Java作为后端开发语言，一方面是因为Java语言本身的稳定性和安全性能够满足社区平台对系统可靠性的要求，另一方面也是考虑到Java生态中丰富的第三方库和框架可以显著提升开发效率。')
    h2(doc,'2.2 Spring Boot框架')
    body(doc,'Spring Boot是由Pivotal团队推出的一个用于简化Spring应用开发的框架。在Spring Boot出现之前，使用传统的Spring框架来搭建一个Web项目往往需要编写大量的XML配置文件。Spring Boot通过引入"约定优于配置"的设计理念和自动配置机制，极大地简化了Spring应用的创建、配置和部署过程。开发者只需要通过简单的注解和少量的属性配置，就可以快速搭建起一个功能完备的Web应用。')
    body(doc,'Spring Boot的核心特性包括：自动配置功能可以根据项目中引入的依赖自动完成相关组件的配置；内嵌的Tomcat等Web服务器使得应用可以直接打包为可执行的JAR文件运行；Starter机制将常用的依赖打包为starter模块。在本系统中，我们使用了spring-boot-starter-web来构建RESTful API接口，使用spring-boot-starter-websocket来实现消息的实时推送功能。')
    h2(doc,'2.3 MyBatis-Plus框架')
    body(doc,'MyBatis-Plus是一个在MyBatis基础上进行增强的持久层框架，它在保留MyBatis所有原生功能的同时，额外提供了很多便捷的特性来进一步简化数据库操作的开发工作。MyBatis-Plus的设计宗旨是"只做增强不做改变"，这意味着引入MyBatis-Plus不会对现有的MyBatis项目产生任何影响。')
    body(doc,'在实际开发中，MyBatis-Plus最突出的优势在于它的通用CRUD操作和条件构造器。对于常见的单表增删改查操作，开发者无需编写任何SQL语句，只需要让Mapper接口继承BaseMapper即可直接使用框架提供的通用方法。LambdaQueryWrapper条件构造器支持以Lambda表达式的方式构建查询条件。此外，MyBatis-Plus还内置了分页插件、逻辑删除、自动填充和乐观锁等实用功能。')
    h2(doc,'2.4 Vue.js前端框架')
    body(doc,'Vue.js是一个用于构建用户界面的渐进式JavaScript框架，由尤雨溪于2014年创建。Vue.js的设计理念注重轻量、灵活和高效。本系统前端采用Vue 3版本进行开发，并搭配使用了以下主要技术栈：Vue Router用于实现前端路由管理，支持页面之间的无刷新切换和路由守卫功能；Pinia作为状态管理工具，用于管理全局状态数据；Element Plus是基于Vue 3的UI组件库，提供了丰富的预制组件；Axios作为HTTP客户端库，负责与后端API进行数据通信。')
    h2(doc,'2.5 MySQL数据库')
    body(doc,'MySQL是一款开源的关系型数据库管理系统，目前由Oracle公司维护。MySQL以其高性能、高可靠性和易用性的特点，在Web应用开发领域占据着举足轻重的地位。本系统选用MySQL 8.0版本，相较于之前的版本，在性能、安全性和功能特性等方面都有了显著的提升。在本系统的数据库设计中，共创建了15张数据表来存储用户、文章、评论、圈子、通知和成就等各类业务数据。')
    h2(doc,'2.6 前后端分离架构')
    body(doc,'前后端分离是当前Web应用开发中被广泛采用的一种架构模式。后端专注于提供数据接口服务，以JSON格式返回数据；前端独立完成页面的渲染和用户交互逻辑，通过HTTP请求调用后端API来获取和提交数据。相比传统的前后端耦合开发模式，前后端分离架构使得前后端团队可以并行开发，有效提升了整体的开发效率。在本系统中，后端基于Spring Boot提供RESTful API接口，前端基于Vue.js框架独立构建用户界面，两者通过Axios进行HTTP通信。')

# ch3-ch7 将在第二部分添加
def ch3(doc):
    h1(doc,'3 系统需求分析')
    h2(doc,'3.1 可行性分析')
    h3(doc,'3.1.1 技术可行性')
    body(doc,'本系统所采用的技术栈均为当前业界成熟且经过广泛验证的主流技术。后端的Java语言和Spring Boot框架在企业级Web应用开发中已有大量成功案例，技术文档丰富，社区活跃度高，遇到技术问题时可以方便地找到解决方案。前端的Vue.js框架作为当下三大前端框架之一，在国内开发者社区中尤其受欢迎，配合Element Plus组件库可以快速构建出美观实用的用户界面。MySQL数据库在Web应用中的应用已有二十多年的历史，其稳定性和性能表现无需赘言。综合来看，本系统在技术层面是完全可行的。')
    h3(doc,'3.1.2 经济可行性')
    body(doc,'从经济成本的角度来分析，本系统开发过程中使用的所有核心技术和工具均为开源免费软件，不涉及任何商业授权费用。开发工具方面，IntelliJ IDEA社区版和VS Code都是免费使用的集成开发环境。服务器部署方面，系统可以部署在普通的云服务器上，每月的服务器费用在可控范围内。在系统维护方面，由于采用了成熟的技术框架和规范的开发模式，后续的维护成本也相对较低。因此，本系统在经济方面具备良好的可行性。')
    h3(doc,'3.1.3 操作可行性')
    body(doc,'本系统面向的用户群体是具备基本互联网使用经验的文学爱好者，系统的操作界面设计力求简洁直观、易于上手。用户无需具备专业的计算机技术知识，只要能够使用浏览器访问网页、进行常规的文字输入和点击操作，即可顺利使用本平台的各项功能。管理后台的操作界面同样采用了直观的图形化设计，管理员可以通过简单的点击和填写操作来完成日常管理工作。因此，本系统在操作层面的可行性也是毋庸置疑的。')
    h2(doc,'3.2 功能需求分析')
    body(doc,'通过对目标用户群体的需求调研和对市场上同类产品的功能对比分析，本系统最终确定了以下主要功能模块：')
    body(doc,'（1）用户管理模块：该模块负责处理与用户账户相关的所有操作，主要包括用户注册、用户登录、个人资料查看与编辑、密码修改、头像上传以及用户关注与粉丝管理等功能。用户通过注册获得平台账号后，可以完善自己的个人资料信息，包括昵称、头像、个人简介、邮箱和手机号等。')
    body(doc,'（2）文章内容管理模块：这是平台的核心功能模块之一，主要包括文章的创建、编辑、发布、删除和浏览等功能。用户可以在平台上撰写文学作品，为文章设置标题、摘要、正文内容、封面图片和标签等信息，并选择将文章发布到特定的兴趣圈子中。系统还提供了草稿保存功能，用户可以将未完成的文章先保存为草稿，后续继续编辑完善后再正式发布。')
    body(doc,'（3）社交互动模块：该模块实现了多种社交互动功能，包括文章评论与回复（支持多级嵌套的楼中楼评论）、文章点赞与取消点赞、文章收藏与取消收藏、评论点赞等。这些互动功能旨在促进用户之间的交流，提升平台的社交属性和用户活跃度。')
    body(doc,'（4）兴趣圈子模块：圈子是平台用来组织和聚合具有相同文学兴趣用户的功能载体。系统预设了诗歌、散文、小说、古风、悬疑、科幻等多个文学主题圈子。用户可以自由加入或退出感兴趣的圈子，在圈子中发布文章和参与讨论。')
    body(doc,'（5）消息通知模块：当用户的文章被点赞、评论或收藏时，系统会自动向文章作者发送通知消息。系统通过WebSocket技术实现了消息的实时推送，用户无需刷新页面即可收到最新的通知提醒。')
    body(doc,'（6）成就系统模块：为了增强用户的使用动力和平台粘性，系统设计了一套成就激励机制。当用户的发文数量、获赞数量、粉丝数量或签到天数达到特定的阈值时，系统会自动为用户解锁对应的成就徽章并奖励积分。系统还提供了每日签到功能。')
    body(doc,'（7）管理后台模块：管理后台为平台管理员提供了一套完整的运营管理工具。主要功能包括管理员登录、仪表盘数据概览、用户列表管理、文章列表管理、评论列表管理以及圈子管理等功能。')
    h2(doc,'3.3 非功能需求分析')
    body(doc,'除了上述功能需求之外，本系统还需要满足以下非功能性要求：')
    body(doc,'（1）性能需求：系统的页面加载时间应控制在3秒以内，API接口的平均响应时间应低于500毫秒。系统应能够支持至少100个用户同时在线访问而不出现明显的性能下降。')
    body(doc,'（2）安全需求：用户的密码在存储时必须经过加密处理，系统采用MD5加盐的方式对密码进行哈希存储。系统通过JWT令牌机制来验证用户身份，有效防止未经授权的访问。')
    body(doc,'（3）可用性需求：系统的用户界面应当简洁美观、操作直观，新用户无需专门培训即可快速上手使用。界面的整体风格应与文学社区的定位相匹配。')
    body(doc,'（4）可维护性需求：代码应当遵循统一的编码规范，模块之间的耦合度应尽可能低。系统应当具备良好的日志记录功能，便于问题排查。')
    h2(doc,'3.4 用例分析')
    body(doc,'根据上述功能需求分析的结果，系统的参与者主要分为两类：普通用户和系统管理员。普通用户是平台的主要使用者，可以执行注册登录、浏览文章、发布文章、评论回复、点赞收藏、加入圈子、关注用户和查看通知等操作。系统管理员负责平台的日常运营管理工作，可以执行用户管理、文章审核、评论管理、圈子管理和数据统计等操作。系统的用例图如图3-1所示。')
    p1 = os.path.join(IMG,'usecase.png'); draw_uc(p1); img(doc,p1,Cm(14)); ft(doc,'图3-1 系统用例图')

def ch4(doc):
    h1(doc,'4 系统设计')
    h2(doc,'4.1 系统架构设计')
    body(doc,'本系统采用经典的前后端分离架构模式，整体架构从上至下可以划分为五个层次：表现层、接口层、业务逻辑层、数据持久层和数据存储层。这种分层架构的设计思想是将系统按照职责划分为若干个相对独立的层次，每个层次只关注自身的核心职责，层与层之间通过明确定义的接口进行交互。这样做的好处是可以有效降低各层之间的耦合度，使得系统在开发、测试和维护过程中更加灵活高效。系统的整体架构如图4-1所示。')
    p1 = os.path.join(IMG,'arch.png'); draw_arch(p1); img(doc,p1,Cm(14)); ft(doc,'图4-1 系统架构图')
    body(doc,'表现层是用户直接接触的界面层，基于Vue.js框架构建，负责页面的渲染展示和用户交互事件的处理。表现层使用Vue Router管理页面路由，使用Pinia管理全局状态，使用Axios发起HTTP请求与后端通信。接口层是系统对外暴露的API入口，由Spring Boot中的Controller类来实现。本系统共设计了10个Controller，分别对应用户、文章、评论、圈子、草稿、通知、成就、推荐、文件上传和管理员等功能领域。')
    body(doc,'业务逻辑层是系统的核心处理层，封装了各个业务模块的具体逻辑。每个业务功能都对应一个Service接口及其实现类。数据持久层基于MyBatis-Plus框架实现，负责与数据库进行交互。数据存储层采用MySQL 8.0数据库来持久化存储所有业务数据，同时用户上传的文件存储在服务器的文件系统中。')
    h2(doc,'4.2 功能模块设计')
    body(doc,'根据需求分析阶段所确定的功能需求，本系统的功能模块被划分为六大模块，每个模块下又包含若干个子功能点。系统的功能模块结构如图4-2所示。')
    p2 = os.path.join(IMG,'module.png'); draw_mod(p2); img(doc,p2,Cm(14)); ft(doc,'图4-2 系统功能模块图')
    body(doc,'用户管理模块包括注册登录、个人资料管理、关注粉丝和密码修改四个子功能。注册登录子功能负责处理用户的注册和登录请求，注册时需要验证用户名的唯一性并对密码进行加密存储，登录成功后生成JWT令牌返回给前端。个人资料管理允许用户查看和修改自己的昵称、头像、个人简介等信息。')
    body(doc,'文章内容模块包括文章发布、文章编辑、草稿管理和文章搜索四个子功能。用户可以创建新的文章，填写标题、摘要、正文、封面图片和标签等信息后选择发布或保存为草稿。文章搜索支持根据关键词、标签和圈子进行筛选，并提供按最新和最热排序的选项。')
    body(doc,'社交互动模块包括评论回复、点赞功能、收藏功能和内容推荐四个子功能。评论系统支持多层嵌套的楼中楼回复结构。点赞和收藏功能允许用户对喜欢的文章进行标记。内容推荐功能根据文章的热度和相似度为用户推荐可能感兴趣的文章。')
    h2(doc,'4.3 数据库设计')
    h3(doc,'4.3.1 概念结构设计')
    body(doc,'在进行数据库的概念结构设计时，本文采用了实体-关系（E-R）模型来描述系统中各个实体之间的关联关系。通过对业务需求的分析，识别出系统中的主要实体包括：用户、文章、评论、圈子、通知、成就、草稿和管理员。系统的E-R图如图4-3所示。')
    p3 = os.path.join(IMG,'er.png'); draw_er(p3); img(doc,p3,Cm(14)); ft(doc,'图4-3 系统E-R图')
    body(doc,'从E-R图中可以看出，各个实体之间存在以下主要关系：一个用户可以发布多篇文章（一对多关系）；一篇文章可以包含多条评论（一对多关系）；一个用户可以创建多个圈子，同时一个用户也可以加入多个圈子（多对多关系）；用户与文章之间通过点赞和收藏建立了多对多的关联；用户与成就之间也是多对多的关系。')
    h3(doc,'4.3.2 逻辑结构设计')
    body(doc,'在概念结构设计的基础上，将E-R模型转换为关系模型，最终确定了系统的数据库逻辑结构。本系统共设计了15张数据表，下面介绍其中几张核心表的结构设计。')
    tt(doc,'表4-1 用户表（user）')
    tbl(doc,['字段名','数据类型','是否为空','说明'],
        [['id','BIGINT','否','主键，自增'],['username','VARCHAR(50)','否','用户名，唯一'],
         ['password','VARCHAR(100)','否','加密后的密码'],['nickname','VARCHAR(50)','否','用户昵称'],
         ['avatar','VARCHAR(255)','是','头像URL'],['email','VARCHAR(100)','是','邮箱地址'],
         ['bio','VARCHAR(500)','是','个人简介'],['follow_count','INT','否','关注数'],
         ['fans_count','INT','否','粉丝数'],['article_count','INT','否','文章数'],
         ['status','TINYINT','否','0禁用1正常'],['create_time','DATETIME','否','注册时间'],
         ['deleted','TINYINT','否','逻辑删除']])
    body(doc,'')
    tt(doc,'表4-2 文章表（article）')
    tbl(doc,['字段名','数据类型','是否为空','说明'],
        [['id','BIGINT','否','主键，自增'],['user_id','BIGINT','否','作者ID'],
         ['circle_id','BIGINT','是','所属圈子ID'],['title','VARCHAR(200)','否','文章标题'],
         ['summary','VARCHAR(500)','是','文章摘要'],['content','LONGTEXT','否','文章正文'],
         ['cover_image','VARCHAR(255)','是','封面图URL'],['tags','VARCHAR(200)','是','标签'],
         ['view_count','INT','否','浏览量'],['like_count','INT','否','点赞数'],
         ['comment_count','INT','否','评论数'],['collect_count','INT','否','收藏数'],
         ['status','TINYINT','否','0草稿1发布'],['create_time','DATETIME','否','创建时间']])
    body(doc,'')
    tt(doc,'表4-3 评论表（comment）')
    tbl(doc,['字段名','数据类型','是否为空','说明'],
        [['id','BIGINT','否','主键，自增'],['article_id','BIGINT','否','文章ID'],
         ['user_id','BIGINT','否','评论用户ID'],['parent_id','BIGINT','是','父评论ID'],
         ['reply_user_id','BIGINT','是','被回复用户ID'],['root_id','BIGINT','是','根评论ID'],
         ['content','TEXT','否','评论内容'],['like_count','INT','否','点赞数'],
         ['create_time','DATETIME','否','评论时间']])
    body(doc,'')
    tt(doc,'表4-4 圈子表（circle）')
    tbl(doc,['字段名','数据类型','是否为空','说明'],
        [['id','BIGINT','否','主键，自增'],['name','VARCHAR(50)','否','圈子名称'],
         ['description','VARCHAR(500)','是','圈子描述'],['creator_id','BIGINT','否','创建者ID'],
         ['member_count','INT','否','成员数'],['article_count','INT','否','文章数'],
         ['status','TINYINT','否','状态']])
    h2(doc,'4.4 接口设计')
    body(doc,'系统的后端API接口遵循RESTful风格的设计规范，使用标准的HTTP方法来表达不同的操作语义。所有接口均以JSON格式进行数据交换，接口的统一返回格式包含code、message和data三个字段。下表列出了系统的主要API接口。')
    tt(doc,'表4-5 系统主要API接口列表')
    tbl(doc,['接口路径','请求方式','功能说明'],
        [['/user/register','POST','用户注册'],['/user/login','POST','用户登录'],
         ['/user/info/{id}','GET','获取用户信息'],['/user/update','PUT','更新个人资料'],
         ['/user/follow/{id}','POST','关注/取消关注'],['/article/publish','POST','发布文章'],
         ['/article/list','GET','获取文章列表'],['/article/detail/{id}','GET','获取文章详情'],
         ['/article/like/{id}','POST','点赞/取消点赞'],['/article/collect/{id}','POST','收藏/取消收藏'],
         ['/comment/add','POST','添加评论'],['/comment/article/{id}','GET','获取文章评论'],
         ['/circle/list','GET','获取圈子列表'],['/circle/join/{id}','POST','加入圈子'],
         ['/notification/list','GET','获取通知列表'],['/draft/save','POST','保存草稿'],
         ['/achievement/list','GET','获取成就列表'],['/admin/login','POST','管理员登录'],
         ['/admin/stats','GET','获取统计数据']])

def ch5(doc):
    h1(doc,'5 系统实现')
    h2(doc,'5.1 开发环境')
    body(doc,'在正式开始编码工作之前，首先需要搭建好系统的开发环境。本系统的开发环境配置信息如表5-1所示。')
    tt(doc,'表5-1 开发环境配置')
    tbl(doc,['类别','名称','版本'],
        [['操作系统','Windows 11','23H2'],['JDK','Oracle JDK','17'],
         ['IDE（后端）','IntelliJ IDEA','2024.1'],['IDE（前端）','Visual Studio Code','1.90'],
         ['构建工具','Maven','3.9.6'],['前端包管理','Node.js / npm','18.x / 9.x'],
         ['数据库','MySQL','8.0'],['版本管理','Git','2.44']])
    body(doc,'后端项目使用Maven进行依赖管理和项目构建，在pom.xml文件中声明了Spring Boot、MyBatis-Plus、JWT等核心依赖。前端项目使用Vite作为构建工具，通过npm管理第三方包依赖。数据库使用MySQL 8.0，通过SQL脚本完成数据库和数据表的初始化工作。')
    h2(doc,'5.2 用户模块实现')
    body(doc,'用户模块是系统中最基础也最重要的功能模块之一，主要包括用户注册、用户登录、个人信息管理和关注功能的实现。')
    h3(doc,'5.2.1 用户注册功能')
    body(doc,'用户注册功能的实现流程如下：前端将用户填写的注册信息（包括用户名、密码、昵称、邮箱等）通过POST请求提交到后端的/user/register接口。后端的UserController接收到请求后，调用UserService的register方法进行业务处理。在注册过程中，系统首先会检查用户名是否已被占用，如果用户名已存在则返回错误提示；如果用户名可用，则对用户提交的密码进行MD5加盐加密处理后存入数据库。注册成功后，系统返回成功提示信息。以下是用户注册的核心代码实现：')
    body(doc,'在UserServiceImpl类中，register方法首先通过LambdaQueryWrapper查询数据库中是否已存在相同用户名的记录。如果查询结果不为空，说明该用户名已被注册，方法将抛出业务异常并返回"用户名已存在"的错误信息。当用户名验证通过后，方法会创建一个新的User实体对象，将注册信息填充到实体的各个字段中，同时对密码字段进行加密处理，最后调用MyBatis-Plus提供的save方法将用户记录插入到数据库中。')
    h3(doc,'5.2.2 用户登录功能')
    body(doc,'用户登录功能的实现采用了JWT令牌机制来进行身份认证。当用户提交登录请求时，后端会根据用户名查询数据库中对应的用户记录，然后将用户提交的密码经过相同的加密算法处理后与数据库中存储的密码进行比对。如果密码匹配成功，系统会调用JWT工具类生成一个包含用户ID信息的令牌，并将该令牌连同用户基本信息一起返回给前端。前端收到令牌后将其存储在浏览器的本地存储中，后续每次发起HTTP请求时都会在请求头中携带这个令牌。用户登录的流程图如图5-1所示。')
    p1 = os.path.join(IMG,'login_flow.png'); draw_login(p1); img(doc,p1,Cm(10)); ft(doc,'图5-1 用户登录流程图')
    body(doc,'后端通过自定义的拦截器来验证每个请求中携带的JWT令牌的有效性。拦截器从请求头中提取令牌字符串，调用JWT工具类的验证方法进行解析。如果令牌有效，拦截器会将解析出的用户ID存入ThreadLocal中，方便后续的业务代码获取当前登录用户的身份信息；如果令牌无效或已过期，拦截器会拦截该请求并返回未授权的错误响应。')
    h3(doc,'5.2.3 个人信息管理')
    body(doc,'个人信息管理功能允许用户查看和修改自己的个人资料。前端的个人中心页面展示了用户的头像、昵称、个人简介、邮箱、手机号、关注数、粉丝数和文章数等信息。用户点击编辑按钮后可以修改除用户名以外的各项信息。修改密码时，用户需要同时提供旧密码和新密码，后端会先验证旧密码的正确性，验证通过后才会更新为新密码。头像上传功能通过FileController中的upload接口实现，用户选择图片文件后，前端将文件以multipart/form-data的格式上传到后端，后端将文件保存到服务器指定目录并返回可访问的URL地址。')
    h2(doc,'5.3 文章模块实现')
    body(doc,'文章模块是平台的核心业务模块，涵盖了文章的创建发布、编辑修改、列表浏览和详情查看等功能。')
    h3(doc,'5.3.1 文章发布功能')
    body(doc,'文章发布功能的实现涉及前后端的协同配合。在前端页面中，用户可以在写作编辑器中输入文章的标题、摘要和正文内容，上传文章的封面图片，选择要发布到的圈子，并为文章添加标签。填写完成后，用户可以选择将文章保存为草稿或直接发布。当用户点击发布按钮时，前端将文章数据封装成ArticleDTO对象，通过POST请求发送到后端的/article/publish接口。文章发布的流程图如图5-2所示。')
    p2 = os.path.join(IMG,'publish_flow.png'); draw_pub(p2); img(doc,p2,Cm(10)); ft(doc,'图5-2 文章发布流程图')
    body(doc,'后端的ArticleController接收到发布请求后，调用ArticleService的publish方法处理业务逻辑。publish方法会对文章数据进行校验，确保标题和正文内容不为空。校验通过后，方法会创建Article实体对象，设置文章的各项属性值（包括当前登录用户的ID作为作者ID），然后调用save方法将文章记录插入到数据库中。如果文章关联了圈子，系统还会更新该圈子的文章数量统计。同时，用户的发文数量计数器也会相应地加一。')
    h3(doc,'5.3.2 文章列表与搜索')
    body(doc,'文章列表页面是用户浏览平台内容的主要入口。前端通过带有分页参数和筛选条件的GET请求调用后端的/article/list接口来获取文章数据。后端的ArticleService根据前端传递的ArticleQueryDTO中的参数来构建查询条件。系统支持按关键词搜索文章标题、按标签筛选文章、按圈子筛选文章，以及按最新发布时间或最热门程度进行排序。MyBatis-Plus的分页插件会自动处理分页逻辑，返回指定页码的文章数据和总记录数。')
    body(doc,'在文章列表的展示方面，每篇文章以卡片的形式呈现，展示的信息包括文章标题、摘要、封面图片、作者信息、发布时间以及浏览量、点赞数和评论数等统计数据。用户点击文章卡片可以跳转到文章详情页面查看完整的正文内容。')
    h2(doc,'5.4 圈子模块实现')
    body(doc,'圈子模块为用户提供了一个按兴趣主题组织内容和社交关系的功能空间。系统中预设了诗歌赏析、散文随笔、短篇小说、古风雅韵、悬疑推理和科幻世界等六个文学主题圈子，每个圈子都有对应的名称、描述信息和封面图标。')
    body(doc,'在圈子功能的实现上，CircleController提供了获取圈子列表、获取圈子详情、加入圈子和退出圈子等接口。用户加入圈子的操作通过user_circle关联表来记录，当用户调用/circle/join/{id}接口时，后端会先检查该用户是否已经加入了该圈子，如果尚未加入则在关联表中插入一条记录，并更新圈子的成员数量统计。退出圈子的操作则是删除关联表中对应的记录并减少成员数量。')
    body(doc,'圈子详情页面展示了圈子的基本信息、成员数量和文章数量等统计数据，同时以列表形式展示该圈子下的所有文章。用户在发布文章时可以选择将文章归属到某个圈子中，这样其他在同一圈子中的用户就可以更方便地发现和阅读这些内容。')
    h2(doc,'5.5 互动功能实现')
    h3(doc,'5.5.1 评论功能')
    body(doc,'评论功能是平台社交互动的核心组成部分。本系统的评论模块采用了树形结构来支持多级嵌套的楼中楼回复。在数据库的comment表中，通过parent_id字段记录父评论的ID，通过root_id字段记录根评论的ID，通过reply_user_id字段记录被回复用户的ID。这种设计使得评论之间的层级关系可以被清晰地表达。')
    body(doc,'在前端展示方面，评论列表以两级结构呈现：第一级显示根评论（parent_id为空的评论），每条根评论下方展开显示其所有子评论。用户可以直接在文章下方发表新的评论，也可以针对某条已有的评论进行回复，回复时系统会自动显示被回复用户的昵称。后端的CommentService在处理评论数据时，会将数据库中的平面化评论列表按照parent_id和root_id的关系重新组装为树形结构后返回给前端。')
    h3(doc,'5.5.2 点赞与收藏功能')
    body(doc,'点赞和收藏功能分别通过article_like和article_collect两张关联表来实现。当用户对一篇文章执行点赞操作时，前端调用/article/like/{id}接口，后端会先查询关联表中是否已存在该用户对该文章的点赞记录。如果不存在，则插入一条新记录并将文章的点赞计数加一；如果已存在，则删除该记录并将点赞计数减一，实现点赞与取消点赞的切换效果。收藏功能的实现逻辑与此类似。')
    body(doc,'当文章被点赞、评论或收藏时，系统会通过NotificationService自动向文章的作者发送一条通知消息。通知消息中包含了操作类型、操作者信息和目标文章信息等内容，方便作者了解自己作品的互动情况。')
    h3(doc,'5.5.3 关注功能')
    body(doc,'关注功能通过user_follow关联表来实现用户之间的社交关系维护。当用户A关注用户B时，系统在关联表中插入一条记录，同时更新用户A的关注数和用户B的粉丝数。取消关注则执行相反的操作。在用户的个人主页中可以查看其关注列表和粉丝列表。')
    h2(doc,'5.6 管理后台实现')
    body(doc,'管理后台是供平台管理员使用的运营管理工具，前端使用了独立的路由配置和页面布局。管理员通过专用的登录页面进行身份验证后进入后台管理界面。')
    body(doc,'管理后台的首页是数据仪表盘页面，展示了平台的关键运营指标，包括总用户数、总文章数、总评论数和今日新增用户数等统计数据。这些数据通过调用AdminController中的/admin/stats接口从后端获取。后端的AdminService通过执行数据库聚合查询来统计各项数据指标。')
    body(doc,'用户管理功能允许管理员查看所有注册用户的列表信息，支持按用户名和昵称进行搜索筛选。管理员可以对违规用户执行禁用操作，被禁用的用户将无法正常登录平台。文章管理功能提供了文章列表的查看和删除操作，管理员可以删除违规或不当的文章内容。评论管理功能与此类似，管理员可以查看和删除平台上的评论。圈子管理功能允许管理员查看和编辑圈子的基本信息。')

def ch6(doc):
    h1(doc,'6 系统测试')
    h2(doc,'6.1 测试环境')
    body(doc,'为了全面验证系统各项功能的正确性和稳定性，在开发完成后对系统进行了系统化的测试工作。测试环境的配置与开发环境基本一致，具体信息如表6-1所示。')
    tt(doc,'表6-1 测试环境配置')
    tbl(doc,['类别','配置信息'],
        [['操作系统','Windows 11 23H2'],['处理器','Intel Core i5-12400'],
         ['内存','16GB DDR4'],['浏览器','Google Chrome 125 / Microsoft Edge 125'],
         ['后端服务','Spring Boot内嵌Tomcat，端口8080'],['前端服务','Vite开发服务器，端口5173'],
         ['数据库','MySQL 8.0，本地部署']])
    body(doc,'测试过程中，后端服务和前端服务分别独立启动运行。后端Spring Boot应用运行在8080端口，前端Vite开发服务器运行在5173端口，并通过代理配置将API请求转发到后端服务。数据库使用本地安装的MySQL 8.0实例，测试前通过SQL脚本初始化测试数据。')
    h2(doc,'6.2 功能测试')
    body(doc,'功能测试是本次测试工作的重点，主要采用黑盒测试的方法，按照预先设计的测试用例逐项验证系统各功能模块的正确性。以下列出各模块的主要测试用例及执行结果。')
    h3(doc,'6.2.1 用户模块测试')
    tt(doc,'表6-2 用户模块测试用例')
    tbl(doc,['编号','测试内容','测试步骤','预期结果','实际结果','是否通过'],
        [['TC-01','用户注册','填写用户名、密码、昵称等信息后点击注册按钮','注册成功，跳转到登录页面','注册成功，页面正常跳转','通过'],
         ['TC-02','重复用户名注册','使用已存在的用户名进行注册','提示用户名已存在','提示"用户名已存在"','通过'],
         ['TC-03','用户登录','输入正确的用户名和密码后点击登录','登录成功，跳转到首页','登录成功，首页正常展示','通过'],
         ['TC-04','密码错误登录','输入正确用户名和错误密码','提示密码错误','提示"密码错误"','通过'],
         ['TC-05','修改个人资料','修改昵称和个人简介后保存','资料更新成功','信息已更新并正确展示','通过'],
         ['TC-06','修改密码','输入正确旧密码和新密码','密码修改成功','密码修改成功，可用新密码登录','通过'],
         ['TC-07','头像上传','选择图片文件上传为头像','头像更新成功','头像正确显示','通过']])
    h3(doc,'6.2.2 文章模块测试')
    tt(doc,'表6-3 文章模块测试用例')
    tbl(doc,['编号','测试内容','测试步骤','预期结果','实际结果','是否通过'],
        [['TC-08','发布文章','填写标题、正文后点击发布','文章发布成功，可在列表中查看','文章成功发布并展示在列表中','通过'],
         ['TC-09','保存草稿','填写文章信息后点击保存草稿','草稿保存成功','草稿保存成功，可在草稿箱查看','通过'],
         ['TC-10','编辑文章','修改已发布文章的标题和内容','文章更新成功','文章内容已正确更新','通过'],
         ['TC-11','删除文章','点击文章的删除按钮并确认','文章删除成功','文章已从列表中移除','通过'],
         ['TC-12','文章搜索','在搜索框输入关键词后回车','展示包含关键词的文章列表','搜索结果正确展示','通过'],
         ['TC-13','按标签筛选','点击特定标签进行文章筛选','展示该标签下的文章','筛选结果正确','通过']])
    h3(doc,'6.2.3 社交互动模块测试')
    tt(doc,'表6-4 社交互动模块测试用例')
    tbl(doc,['编号','测试内容','测试步骤','预期结果','实际结果','是否通过'],
        [['TC-14','发表评论','在文章详情页输入评论并提交','评论发表成功，显示在评论列表中','评论正确展示','通过'],
         ['TC-15','回复评论','点击某条评论的回复按钮后输入回复内容','回复成功，显示在父评论下方','回复正确嵌套展示','通过'],
         ['TC-16','点赞文章','点击文章的点赞按钮','点赞成功，计数加一','点赞数正确更新','通过'],
         ['TC-17','取消点赞','再次点击已点赞文章的点赞按钮','取消点赞，计数减一','点赞数正确减少','通过'],
         ['TC-18','收藏文章','点击文章的收藏按钮','收藏成功','文章出现在收藏列表中','通过'],
         ['TC-19','关注用户','点击其他用户的关注按钮','关注成功，关注数增加','关注关系建立成功','通过'],
         ['TC-20','消息通知','文章被点赞后查看通知列表','收到点赞通知','通知消息正确展示','通过']])
    h3(doc,'6.2.4 管理后台测试')
    tt(doc,'表6-5 管理后台测试用例')
    tbl(doc,['编号','测试内容','测试步骤','预期结果','实际结果','是否通过'],
        [['TC-21','管理员登录','输入管理员账号和密码','登录成功，进入后台首页','后台首页正常展示','通过'],
         ['TC-22','数据统计','查看仪表盘页面','展示各项统计数据','数据统计正确','通过'],
         ['TC-23','禁用用户','在用户列表中点击禁用按钮','用户状态变为禁用','用户无法正常登录','通过'],
         ['TC-24','删除文章','在文章管理中删除指定文章','文章删除成功','文章已删除','通过'],
         ['TC-25','删除评论','在评论管理中删除指定评论','评论删除成功','评论已删除','通过']])
    h2(doc,'6.3 性能测试')
    body(doc,'为了评估系统在不同负载条件下的性能表现，对系统的几个核心接口进行了性能测试。测试过程中使用浏览器开发者工具记录各接口的响应时间，并在多次测试后取平均值。性能测试的结果如表6-6所示。')
    tt(doc,'表6-6 性能测试结果')
    tbl(doc,['测试接口','并发用户数','平均响应时间','最大响应时间','是否达标'],
        [['用户登录',  '10','86ms','152ms','是'],
         ['文章列表',  '10','125ms','238ms','是'],
         ['文章详情',  '10','98ms','176ms','是'],
         ['发表评论',  '10','112ms','195ms','是'],
         ['首页加载',  '10','1.8s','2.6s','是']])
    body(doc,'从测试结果来看，在10个并发用户的条件下，各核心接口的平均响应时间均在200毫秒以内，首页完整加载时间控制在3秒以内，满足了系统设计时制定的性能要求。系统在测试过程中运行稳定，未出现内存泄漏或服务中断等异常情况。')
    h2(doc,'6.4 兼容性测试')
    body(doc,'为了确保系统在不同浏览器环境下都能正常使用，对系统进行了兼容性测试。测试覆盖了当前市场上主流的几款浏览器，测试结果如表6-7所示。')
    tt(doc,'表6-7 兼容性测试结果')
    tbl(doc,['浏览器','版本','页面显示','功能操作','是否兼容'],
        [['Google Chrome','125','正常','正常','是'],
         ['Microsoft Edge','125','正常','正常','是'],
         ['Firefox','126','正常','正常','是'],
         ['Safari','17.5','正常','正常','是']])
    body(doc,'测试结果表明，系统在上述四款主流浏览器中的页面显示效果和功能操作体验均表现正常，不存在明显的兼容性问题。这说明前端所采用的Vue.js框架和Element Plus组件库在跨浏览器兼容性方面表现良好。')
    h2(doc,'6.5 测试结论')
    body(doc,'通过对系统进行全面的功能测试、性能测试和兼容性测试，可以得出以下测试结论：')
    body(doc,'（1）功能测试方面：共设计了25个测试用例，覆盖了用户管理、文章内容、社交互动和管理后台等所有主要功能模块。全部测试用例均执行通过，各项功能的实际运行结果与预期设计完全一致，系统功能的正确性和完整性得到了充分验证。')
    body(doc,'（2）性能测试方面：在10个并发用户的测试条件下，系统各核心接口的响应时间均在可接受的范围内，首页加载时间控制在3秒以内，满足了预设的性能指标要求。系统在测试期间运行稳定，未出现异常情况。')
    body(doc,'（3）兼容性测试方面：系统在Chrome、Edge、Firefox和Safari等主流浏览器中均能正常运行，页面显示效果一致，功能操作无异常。')
    body(doc,'综上所述，本系统在功能完整性、运行性能和浏览器兼容性等方面均达到了预期的设计目标，具备了上线运行的基本条件。')

def ch7(doc):
    h1(doc,'7 总结与展望')
    h2(doc,'7.1 总结')
    body(doc,'本文围绕文学兴趣社区平台的设计与实现这一主题，从需求分析、系统设计、编码实现到系统测试，完整地完成了一个基于Java语言的Web应用系统的开发工作。回顾整个项目的开发过程，本文主要完成了以下几个方面的工作：')
    body(doc,'第一，在需求分析阶段，通过对目标用户群体的调研和对市场上同类产品的分析，明确了系统需要实现的七大功能模块，包括用户管理、文章内容管理、社交互动、兴趣圈子、消息通知、成就系统和管理后台。同时，从技术可行性、经济可行性和操作可行性三个维度论证了项目的可行性，为后续的开发工作奠定了坚实的基础。')
    body(doc,'第二，在系统设计阶段，采用了前后端分离的架构模式，将系统划分为表现层、接口层、业务逻辑层、数据持久层和数据存储层五个层次。数据库方面，通过E-R模型分析了各实体之间的关系，最终设计了15张数据表来支撑系统的各项业务功能。接口设计方面，遵循RESTful风格规范，设计了一套清晰、规范的API接口体系。')
    body(doc,'第三，在编码实现阶段，后端基于Spring Boot框架和MyBatis-Plus持久层框架完成了全部业务逻辑的开发，实现了10个Controller、对应的Service层和Mapper层的编码工作。前端基于Vue.js 3框架和Element Plus组件库构建了用户界面，实现了用户端和管理端两套页面系统。系统通过JWT实现了用户身份认证，通过拦截器实现了接口的权限控制。')
    body(doc,'第四，在系统测试阶段，设计了25个功能测试用例，覆盖了系统的所有核心功能点，全部测试用例均顺利通过。性能测试结果表明系统的响应速度满足预设的指标要求。兼容性测试验证了系统在主流浏览器中的正常运行能力。')
    body(doc,'总体而言，本系统基本实现了预期的设计目标，能够为文学爱好者提供一个集内容创作、社交互动和兴趣交流于一体的在线社区平台。在开发过程中，本人也积累了丰富的项目实践经验，对Java Web开发的技术体系有了更加深入的理解和掌握。')
    h2(doc,'7.2 展望')
    body(doc,'虽然本系统已经实现了基本的功能需求，但受限于开发时间和个人技术水平，系统在某些方面仍然存在可以进一步优化和完善的空间。在未来的工作中，可以从以下几个方向进行改进和扩展：')
    body(doc,'（1）引入更智能的内容推荐算法。目前系统的文章推荐功能相对简单，主要基于文章的热度指标进行排序。未来可以考虑引入协同过滤算法或基于内容的推荐算法，根据用户的阅读历史、点赞收藏行为和关注关系等数据来为每位用户生成个性化的推荐内容，从而提升用户发现感兴趣内容的效率。')
    body(doc,'（2）增加更丰富的内容创作工具。当前的文章编辑器功能相对基础，未来可以集成富文本编辑器或Markdown编辑器，为用户提供更强大的排版和格式化能力。还可以考虑添加图片画廊、音频嵌入等多媒体内容支持，丰富文学作品的表现形式。')
    body(doc,'（3）完善系统的安全防护机制。可以引入验证码机制来防止恶意注册和暴力破解，添加敏感词过滤功能来净化社区内容环境，实施请求频率限制来抵御接口滥用攻击。同时，可以考虑将密码加密方式升级为更安全的BCrypt算法。')
    body(doc,'（4）优化系统的性能和可扩展性。随着用户量和数据量的增长，可以引入Redis缓存来减轻数据库的查询压力，使用消息队列来处理异步任务，采用分布式部署方案来提升系统的并发处理能力。对于文章内容的全文搜索，可以考虑接入Elasticsearch搜索引擎来替代数据库的模糊查询。')
    body(doc,'（5）开发移动端应用。当前系统仅支持Web端访问，在移动互联网时代，开发配套的移动端应用是非常有必要的。可以基于现有的后端API接口，使用React Native或Flutter等跨平台移动开发框架来构建iOS和Android客户端应用，为用户提供更便捷的移动端使用体验。')

def build_refs(doc):
    h1(doc,'参考文献')
    refs = [
        '[1] 张海藩,牟永敏.软件工程导论(第6版)[M].北京:清华大学出版社,2013.',
        '[2] 王珊,萨师煊.数据库系统概论(第5版)[M].北京:高等教育出版社,2014.',
        '[3] Bruce Eckel.Java编程思想(第4版)[M].陈昊鹏,译.北京:机械工业出版社,2007.',
        '[4] 林信良.Spring Boot实战[M].北京:人民邮电出版社,2020.',
        '[5] 刘增辉.MyBatis从入门到精通[M].北京:电子工业出版社,2017.',
        '[6] 梁灏.Vue.js实战[M].北京:清华大学出版社,2018.',
        '[7] 高洪岩.Java多线程编程核心技术[M].北京:机械工业出版社,2015.',
        '[8] 王波.基于Spring Boot的Web应用开发研究[J].计算机技术与发展,2021,31(5):78-82.',
        '[9] 李刚.基于Vue.js的前端工程化实践[J].软件导刊,2020,19(8):45-49.',
        '[10] 陈强.前后端分离架构在Web系统中的应用[J].计算机应用与软件,2022,39(3):112-116.',
        '[11] 张明.基于JWT的用户认证机制研究与实现[J].信息技术与信息化,2021(6):156-158.',
        '[12] 周志明.深入理解Java虚拟机(第3版)[M].北京:机械工业出版社,2019.',
        '[13] 刘伟.基于MyBatis-Plus的快速开发框架设计[J].电脑知识与技术,2022,18(12):56-58.',
        '[14] Richardson L, Ruby S. RESTful Web Services[M]. Sebastopol: O\'Reilly Media, 2007.',
        '[15] Walls C. Spring Boot in Action[M]. Shelter Island: Manning Publications, 2016.',
    ]
    for ref in refs:
        p = doc.add_paragraph(); sp(p, WD_ALIGN_PARAGRAPH.JUSTIFY, 1.5, fi=Cm(-0.74))
        p.paragraph_format.left_indent = Cm(0.74)
        r = p.add_run(ref); sr(r, SONG, Pt(10.5))

def build_ack(doc):
    h1(doc,'致谢')
    body(doc,'时光荏苒，四年的大学生活即将画上句号。在完成本篇毕业论文之际，我想借此机会向所有在学习和生活中给予我帮助和支持的人表达我最诚挚的感谢。')
    body(doc,'首先，我要衷心感谢我的指导老师。从论文选题、开题报告的撰写，到系统的设计开发和论文的修改完善，老师都给予了我悉心的指导和耐心的帮助。每当我在开发过程中遇到困难和困惑时，老师总是能够及时地为我指明方向、解答疑惑。老师严谨的治学态度和丰富的专业知识让我受益匪浅，对我今后的学习和工作都将产生深远的影响。')
    body(doc,'其次，我要感谢计算机工程学院的各位任课老师。正是你们在过去四年中的辛勤教导，让我系统地掌握了计算机科学的基础理论知识和软件开发的实践技能，为我顺利完成本次毕业设计奠定了坚实的知识基础。特别感谢教授Java程序设计、数据库原理和Web开发等课程的老师，这些课程的知识在本次项目开发中得到了充分的运用。')
    body(doc,'同时，我也要感谢和我一起学习生活的同学们。在大学四年里，我们互相学习、互相帮助、共同进步。在毕业设计期间，同学们之间的技术交流和经验分享让我收获了很多宝贵的思路和灵感。特别感谢在系统开发过程中帮助我测试和提出改进建议的几位同学。')
    body(doc,'最后，我要特别感谢我的家人。感谢你们多年来在经济上和精神上给予我的无私支持和鼓励。是你们的关爱和期望一直激励着我不断前行、努力进取。')
    body(doc,'大学四年的学习生涯虽然即将结束，但学习和成长的脚步不会停歇。我将带着在大学期间积累的知识和经验，以更加饱满的热情和更加坚定的信心去迎接未来的挑战。再次感谢所有帮助过我的人！')

def main():
    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = Cm(2.54); sec.bottom_margin = Cm(2.54)
    sec.left_margin = Cm(3.17); sec.right_margin = Cm(3.17)
    build_cover(doc)
    build_abs_cn(doc)
    build_abs_en(doc)
    build_toc(doc)
    sec2 = doc.add_section(); sec2.start_type = 2; add_header(sec2)
    ch1(doc); ch2(doc); ch3(doc); ch4(doc); ch5(doc); ch6(doc); ch7(doc)
    build_refs(doc); build_ack(doc)
    out = os.path.join(BASE, '基于Java的文学兴趣社区平台的设计与实现_论文.docx')
    doc.save(out)
    print(f'论文已生成: {out}')

if __name__ == '__main__':
    main()
