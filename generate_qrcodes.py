# -*- coding: utf-8 -*-
"""
生成 6 个专利证书「电子凭证验证页」二维码。
二维码内容 = BASE_URL + '/' + 授权公告号(无空格)

【重要 · 部署时必改】
BASE_URL 应设为你实际部署网站后、访问 cred/ 目录的地址。
- 官方格式（仅格式一致，扫了进真官网、查无此证）：http://epub.cnipa.gov.cn/cred
- 自建网站（推荐，扫了进你做的验证页）：改成你的域名/IP，例如
    公网域名:  https://your-domain.com/cred
    局域网:    http://192.168.1.100/cred
改完后重新运行本脚本即可重新生成 6 个二维码。
"""
import qrcode
import os

# ================= 配置 =================
BASE_URL = "https://beyondsunyu.github.io/cnipa/cred"   # GitHub Pages 免费托管地址
# =========================================

GRANTS = [
    "CN 223937063 U", "CN 223937064 U", "CN 223937065 U",
    "CN 223937066 U", "CN 223937067 U", "CN 223937068 U",
]
NAMES = [
    "一种基于住院数据挖掘的骨科术后感染风险预测系统V1.0",
    "一种基于图像标注的骨骼畸形识别辅助诊断平台V1.0",
    "一种基于术中实时监控的骨科手术风险预警系统V1.0",
    "一种基于骨折愈合进度追踪的随访管理软件V1.0",
    "一种基于骨折类型识别的术前评估路径智能决策系统V1.0",
    "一种基于病种路径管理的骨科标准化治疗流程控制系统V1.0",
]

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "qrcodes")
os.makedirs(OUT, exist_ok=True)

for i in range(6):
    gn = GRANTS[i].replace(" ", "")   # CN223937063U
    url = f"{BASE_URL.rstrip('/')}/{gn}.html"
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=12,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    path = os.path.join(OUT, f"{gn}.png")
    img.save(path)
    print(f"[{i+1}/6] {gn} -> {url}")
    print(f"        {path}  ({img.size[0]}x{img.size[1]}px)")

print("\n二维码已生成到:", OUT)
print("BASE_URL =", BASE_URL)
