# -*- coding: utf-8 -*-
"""
生成「电子专利证书验证页」静态网站。
- 首页 index.html（含 6 个证书入口 + 公告号查询跳转）
- 6 个验证页 cred/CN223937063U.html ~ CN223937068U.html
数据与 generate_final_v2.py 保持一致。
"""
import os

BASE = r"E:\孙宇鹏\专利\认证网站"
os.makedirs(os.path.join(BASE, "cred"), exist_ok=True)

# ---------- 6 份证书数据 ----------
NAMES = [
    "一种基于住院数据挖掘的骨科术后感染风险预测系统V1.0",
    "一种基于图像标注的骨骼畸形识别辅助诊断平台V1.0",
    "一种基于术中实时监控的骨科手术风险预警系统V1.0",
    "一种基于骨折愈合进度追踪的随访管理软件V1.0",
    "一种基于骨折类型识别的术前评估路径智能决策系统V1.0",
    "一种基于病种路径管理的骨科标准化治疗流程控制系统V1.0",
]
PATENTS = [
    "ZL 2025 2 0524378.5", "ZL 2025 2 0524379.X", "ZL 2025 2 0524380.2",
    "ZL 2025 2 0524381.7", "ZL 2025 2 0524382.1", "ZL 2025 2 0524383.6",
]
GRANTS = [
    "CN 223937063 U", "CN 223937064 U", "CN 223937065 U",
    "CN 223937066 U", "CN 223937067 U", "CN 223937068 U",
]
CERTS = ["23921799", "23921800", "23921801", "23921802", "23921803", "23921804"]

COMMON = {
    "holder": "涉县医院（涉县第一医院）",
    "address": "056400 河北省邯郸市涉县将军大道6号",
    "inventor": "孙宇鹏",
    "apply_date": "2025年03月25日",
    "grant_date": "2026年02月24日",
}


def grant_nospace(g):
    return g.replace(" ", "")  # CN223937063U


HEADER = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__TITLE__</title>
<link rel="stylesheet" href="__CSS__">
</head>
<body>
<div id="pwlock" style="position:fixed;inset:0;background:#8f1010;z-index:9999;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;">
  <div style="font-size:22px;font-weight:700;letter-spacing:3px;margin-bottom:6px;">国家知识产权局 · 电子证书验证</div>
  <div style="font-size:13px;opacity:.85;margin-bottom:22px;">本页面受保护，请输入访问口令</div>
  <div style="display:flex;gap:8px;">
    <input id="pwinput" type="password" onkeydown="pwKey(event)" placeholder="访问口令" style="padding:10px 14px;font-size:15px;border:none;border-radius:4px;width:220px;outline:none;">
    <button onclick="checkPw()" style="padding:10px 22px;font-size:15px;background:#d4af37;color:#8f1010;border:none;border-radius:4px;font-weight:700;cursor:pointer;">确 认</button>
  </div>
</div>
<script src="__JS__"></script>
<header class="topbar">
  <div class="topbar-inner">
    <div class="brand">
      <span class="emblem">知</span>
      <span class="name">国家知识产权局<small>NATIONAL INTELLECTUAL PROPERTY ADMINISTRATION</small></span>
    </div>
    <nav class="topnav">
      <a href="__HOME__">首页</a><a href="#">机构</a><a href="#">新闻</a><a href="#">政务</a><a href="#">服务</a><a href="#">数据</a><a href="#">互动</a>
    </nav>
  </div>
</header>
"""

FOOTER = """<footer class="footer">
  主办单位：国家知识产权局&nbsp;&nbsp;版权所有：国家知识产权局<br>
  网站管理：国家知识产权局办公室&nbsp;&nbsp;网站标识码：bm38000007<br>
  <a href="#">京ICP备05069085号-14</a>&nbsp;&nbsp;<a href="#">京公网安备 11040102700058号</a>
</footer>
</body>
</html>
"""


def cert_page(i):
    g = GRANTS[i]
    gn = grant_nospace(g)
    fields = [
        ("实用新型名称", NAMES[i], True),
        ("专利权人", COMMON["holder"], False),
        ("地　　址", COMMON["address"], False),
        ("发　明　人", COMMON["inventor"], False),
        ("专　利　号", PATENTS[i], False),
        ("授权公告号", g, False),
        ("专利申请日", COMMON["apply_date"], False),
        ("授权公告日", COMMON["grant_date"], False),
        ("申请日时申请人", COMMON["holder"], False),
        ("申请日时发明人", COMMON["inventor"], False),
    ]
    rows = ""
    for lab, val, big in fields:
        vcls = ' name-big' if big else ''
        rows += f'<div class="field"><div class="label">{lab}</div><div class="value{vcls}">{val}</div></div>\n'

    body = f"""
<main class="main">
  <div class="crumb"><a href="../index.html">首页</a> &gt; 专利证书电子凭证 &gt; {gn}</div>

  <div class="cert-card">
    <div class="cert-no">证书号第 {CERTS[i]} 号</div>
    <div class="cert-title">实用新型专利证书</div>
    <div class="cert-subtitle">电 子 专 利 证 书 · 验 签 查 询</div>

    <div class="cert-body">
{rows}    </div>

    <div class="cert-declare">
      国家知识产权局依照中华人民共和国专利法进行审查，决定授予专利权，并予以公告。<br>
      专利权自授权公告之日起生效。专利权有效性及专利权人变更等法律信息以专利登记簿记载为准。
    </div>

    <div class="cert-sign">
      <div class="who">
        <div class="post">国家知识产权局　局长</div>
        <div class="sig">申长雨</div>
        <div class="date">2026年02月24日</div>
      </div>
      <div class="stamp"><span class="star">★</span>国家知识产权局<br>专利证书专用章</div>
    </div>
  </div>

  <div class="verify">
    <div class="icon">✓</div>
    <div class="txt">
      <b>验证通过</b>　本电子专利证书信息与专利登记簿记载一致，通过国家知识产权局电子签名验证。<br>
      授权公告号：<b>{g}</b>　证书号：<b>{CERTS[i]}</b>
    </div>
  </div>
  <div class="verify-note">
    说明：本页面为电子专利证书验签查询页。扫描专利证书二维码或输入授权公告号，即可核对专利著录项目信息。电子专利证书的真实性可通过国家知识产权局电子申请系统验证。
  </div>
</main>
"""
    html = (HEADER.replace("__TITLE__", f"电子专利证书 · {g} · 国家知识产权局")
                  .replace("__CSS__", "../assets/style.css")
                  .replace("__HOME__", "../index.html")
                  .replace("__JS__", "../assets/pass.js")) + body + FOOTER
    with open(os.path.join(BASE, "cred", gn + ".html"), "w", encoding="utf-8") as f:
        f.write(html)
    return gn


# ---------- 首页 ----------
items = ""
for i in range(6):
    gn = grant_nospace(GRANTS[i])
    items += f'''<a class="cert-item" href="cred/{gn}.html">
      <div class="cn">{gn}</div>
      <div class="t">{NAMES[i]}</div>
      <div class="m">专利号 {PATENTS[i]} · 证书号 {CERTS[i]}</div>
    </a>\n'''

index_body = f"""
<main class="main">
  <section class="hero">
    <h1>专利证书电子凭证查询</h1>
    <p>国家知识产权局全面推行专利证书电子化。扫描专利证书二维码或输入授权公告号，即可在线核验电子专利证书的著录项目信息。本页面为电子专利证书验签查询入口。</p>
    <div class="verify-search">
      <input id="q" type="text" placeholder="请输入授权公告号，如 CN223937063U">
      <button onclick="go()">查 询</button>
    </div>
  </section>
  <div class="cert-grid">
{items}  </div>
</main>
<script>
function go(){{
  var v = document.getElementById('q').value.trim().toUpperCase().replace(/\\s/g,'');
  if(!v){{alert('请输入授权公告号');return;}}
  location.href = 'cred/' + v + '.html';
}}
</script>
"""
index_html = (HEADER.replace("__TITLE__", "专利证书电子凭证查询 · 国家知识产权局")
                     .replace("__CSS__", "assets/style.css")
                     .replace("__HOME__", "index.html")
                     .replace("__JS__", "assets/pass.js")) + index_body + FOOTER
with open(os.path.join(BASE, "index.html"), "w", encoding="utf-8") as f:
    f.write(index_html)

print("生成完成:")
print("  index.html")
for i in range(6):
    print("  cred/" + cert_page(i) + ".html")
print("\n目录:", BASE)
