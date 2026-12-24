#!/usr/bin/env python3
"""Generate the bilingual static site into site/."""

from __future__ import annotations

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
ASSET_SRC = ROOT / "assets"

# Confirmed high-voltage rated operating voltage. Keep in sync with site/js/config.js.
HV_VOLTAGE_ZH = "350V-900V"
HV_VOLTAGE_EN = "350V–900V"

# Set True and rebuild to restore 企业文化 / Culture on the published site.
PUBLISH_CULTURE = False

NAV_ALL = {
    "zh": [
        ("index.html", "首页"),
        ("about.html", "关于我们"),
        ("products.html", "产品"),
        ("culture.html", "企业文化"),
        ("contact.html", "联系我们"),
    ],
    "en": [
        ("index.html", "Home"),
        ("about.html", "About"),
        ("products.html", "Products"),
        ("culture.html", "Culture"),
        ("contact.html", "Contact"),
    ],
}


def nav_items(lang: str) -> list[tuple[str, str]]:
    items = NAV_ALL[lang]
    if PUBLISH_CULTURE:
        return items
    return [item for item in items if item[0] != "culture.html"]

COPY = {
    "zh": {
        "lang": "zh-CN",
        "skip": "跳到主要内容",
        "menu": "打开导航",
        "company": "南京致佑源科技有限公司",
        "brand_cn": "致佑源",
        "footer_nav": "导航",
        "footer_contact": "联系",
        "address": "江苏省南京市江宁区谷和工业园1幢510室",
        "email": "penglong@lostech.cn",
        "phone": "17302508923",
        "person": "彭龙",
        "rights": "南京致佑源科技有限公司",
        "draft": "内部审阅稿 · 内容待市场负责人确认",
        "home_title": "致佑源 LOSTECH｜电机控制器与汽车电子软件",
        "home_desc": "南京致佑源科技有限公司提供电动压缩机、电动泵电机控制器，以及定制软件与 AUTOSAR 基础软件开发。",
    },
    "en": {
        "lang": "en",
        "skip": "Skip to content",
        "menu": "Open navigation",
        "company": "Nanjing LOSTECH Technology Co., Ltd.",
        "brand_cn": "致佑源",
        "footer_nav": "Navigate",
        "footer_contact": "Contact",
        "address": "Room 510, Building 1, Guhe Industrial Park, Jiangning District, Nanjing, Jiangsu, China",
        "email": "penglong@lostech.cn",
        "phone": "17302508923",
        "person": "Peng Long",
        "rights": "Nanjing LOSTECH Technology Co., Ltd.",
        "draft": "Internal review draft · Content pending marketing confirmation",
        "home_title": "LOSTECH | Motor controllers and automotive software",
        "home_desc": "Nanjing LOSTECH develops motor controllers for e-compressors and e-pumps, plus custom software and AUTOSAR basic software.",
    },
}


def prefix(lang: str) -> str:
    return "" if lang == "zh" else "../"


def other_lang(lang: str) -> str:
    return "en" if lang == "zh" else "zh"


def page_href(lang: str, filename: str, target_lang: str) -> str:
    if lang == target_lang:
        return filename
    if lang == "zh" and target_lang == "en":
        return f"en/{filename}"
    return f"../{filename}"


def header(lang: str, current: str) -> str:
    t = COPY[lang]
    p = prefix(lang)
    nav_links = []
    for href, label in nav_items(lang):
        nav_current = "products.html" if current == "software.html" else current
        current_attr = ' aria-current="page"' if href == nav_current else ""
        nav_links.append(f'<a href="{href}"{current_attr}>{label}</a>')
    zh_href = page_href(lang, current, "zh")
    en_href = page_href(lang, current, "en")
    zh_cur = ' aria-current="true"' if lang == "zh" else ""
    en_cur = ' aria-current="true"' if lang == "en" else ""
    return f"""  <a class="skip-link" href="#main">{t["skip"]}</a>
  <div class="draft-banner">{t["draft"]}</div>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="index.html">
        <img class="brand-mark" src="{p}assets/img/logo-light.svg" width="48" height="48" alt="">
        <span class="brand-text">
          <span class="brand-cn">{t["brand_cn"]}</span>
          <span class="brand-en">LOSTECH</span>
        </span>
      </a>
      <button class="nav-toggle" type="button" data-nav-toggle aria-expanded="false" aria-controls="site-nav" aria-label="{t["menu"]}">
        <span></span>
      </button>
      <nav class="site-nav" id="site-nav" data-nav>
        {"".join(nav_links)}
        <div class="lang-switch">
          <a href="{zh_href}"{zh_cur} hreflang="zh-CN">中文</a>
          <a href="{en_href}"{en_cur} hreflang="en">EN</a>
        </div>
      </nav>
    </div>
  </header>"""


def footer(lang: str) -> str:
    t = COPY[lang]
    p = prefix(lang)
    nav_links = "".join(f'<a href="{href}">{label}</a>' for href, label in nav_items(lang))
    return f"""  <footer class="site-footer">
    <div class="wrap footer-grid">
      <div class="footer-brand">
        <img src="{p}assets/img/logo-dark.svg" width="56" height="56" alt="">
        <div class="brand-text">
          <span class="brand-cn">{t["brand_cn"]}</span>
          <span class="brand-en">LOSTECH</span>
        </div>
      </div>
      <div>
        <h2>{t["footer_nav"]}</h2>
        <p class="footer-links">{nav_links}</p>
      </div>
      <div>
        <h2>{t["footer_contact"]}</h2>
        <p>{t["address"]}<br>
        <a href="mailto:{t["email"]}">{t["email"]}</a> {pending_mark(lang)}<br>
        <a href="tel:{t["phone"]}">{t["phone"]}</a> {pending_mark(lang)}</p>
      </div>
    </div>
    <div class="wrap footer-meta">© {t["rights"]}</div>
  </footer>"""


def layout(lang: str, current: str, title: str, description: str, body: str) -> str:
    t = COPY[lang]
    p = prefix(lang)
    alt_lang = other_lang(lang)
    alt_href = page_href(lang, current, alt_lang)
    canonical_lang = "zh-CN" if lang == "zh" else "en"
    return f"""<!DOCTYPE html>
<html lang="{t["lang"]}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="{"zh_CN" if lang == "zh" else "en_US"}">
  <link rel="canonical" href="{current}">
  <link rel="alternate" hreflang="{canonical_lang}" href="{current}">
  <link rel="alternate" hreflang="{"en" if lang == "zh" else "zh-CN"}" href="{alt_href}">
  <link rel="icon" href="{p}assets/img/favicon-32.png" type="image/png" sizes="32x32">
  <link rel="icon" href="{p}assets/img/favicon.ico" sizes="any">
  <link rel="apple-touch-icon" href="{p}assets/img/apple-touch-icon.png">
  <link rel="stylesheet" href="{p}css/fonts.css">
  <link rel="stylesheet" href="{p}css/styles.css">
</head>
<body>
{header(lang, current)}
  <main id="main">
{body}
  </main>
{footer(lang)}
  <script src="{p}js/config.js"></script>
  <script src="{p}js/main.js"></script>
</body>
</html>
"""


def pending_mark(lang: str) -> str:
    label = "待确认" if lang == "zh" else "pending confirmation"
    return f'<span class="pending-mark">{label}</span>'


def hv_voltage(lang: str) -> str:
    value = HV_VOLTAGE_ZH if lang == "zh" else HV_VOLTAGE_EN
    return f'<span data-hv-voltage>{value}</span>'


def contact_dl(lang: str) -> str:
    t = COPY[lang]
    mark = pending_mark(lang)
    if lang == "zh":
        return f"""          <p class="pending-note">联系渠道 {mark}：线索承接方式尚未确定，以下电话与邮箱仍按公司介绍材料列出。</p>
          <dl>
            <dt>公司</dt>
            <dd>南京致佑源科技有限公司</dd>
            <dt>地址</dt>
            <dd>{t["address"]}</dd>
            <dt>邮箱</dt>
            <dd><a href="mailto:{t["email"]}">{t["email"]}</a> {mark}</dd>
            <dt>电话</dt>
            <dd><a href="tel:{t["phone"]}">{t["phone"]}</a> {mark}</dd>
            <dt>联系人</dt>
            <dd>{t["person"]}</dd>
          </dl>"""
    return f"""          <p class="pending-note">Contact channel {mark}: the lead-capture method is not decided. The phone number and email below remain as listed in the company brochure.</p>
          <dl>
            <dt>Company</dt>
            <dd>Nanjing LOSTECH Technology Co., Ltd.</dd>
            <dt>Address</dt>
            <dd>{t["address"]}</dd>
            <dt>Email</dt>
            <dd><a href="mailto:{t["email"]}">{t["email"]}</a> {mark}</dd>
            <dt>Phone</dt>
            <dd><a href="tel:{t["phone"]}">{t["phone"]}</a> {mark}</dd>
            <dt>Contact</dt>
            <dd>{t["person"]}</dd>
          </dl>"""


def home(lang: str) -> str:
    t = COPY[lang]
    p = prefix(lang)
    if lang == "zh":
        slides = [
            ("hero-01-company.jpg", "专注电机控制器与汽车软件服务", "about.html", "关于我们", "电动压缩机与控制器示意图"),
            ("hero-02-hv.jpg", "高压压缩机控制器", "products.html#compressor", "查看产品", "高压压缩机控制器示意图"),
            ("hero-03-lv.jpg", "低压双电机驱动", "products.html#epump", "查看产品", "低压控制器示意图"),
            ("hero-04-software.jpg", "软件定制开发与 AUTOSAR 基础软件", "products.html#software", "查看软件服务", "汽车电子软件服务示意图"),
        ]
        intro_eyebrow = "公司简介"
        intro_title = "关于致佑源"
        intro = "南京致佑源科技有限公司位于南京市江宁区，成立于 2020 年。公司提供电动压缩机与电动泵电机控制器，以及软件定制开发与 AUTOSAR 基础软件服务。"
        intro_link = "阅读公司简介"
        video_title = "产品视频"
        videos = [
            ("高压压缩机控制器", "video-hv.mp4", "video-hv-poster.png", "高压压缩机控制器视频封面"),
            ("低压双电机驱动", "video-lv.mp4", "video-lv-poster.png", "低压双电机驱动视频封面"),
            ("无刷电机控制", "video-motor.mp4", "video-motor-poster.png", "无刷电机控制视频封面"),
        ]
        play = "播放"
        cards_title = "产品与服务"
        cards = [
            ("card-hv.jpg", "高压压缩机控制器", "products.html#compressor", "查看产品", "高压压缩机与控制器示意图"),
            ("card-lv.jpg", "低压电动泵与电机控制器", "products.html#epump", "查看产品", "低压控制器示意图"),
            ("card-software.jpg", "软件定制开发与 AUTOSAR 基础软件", "products.html#software", "查看软件服务", "软件服务示意图"),
        ]
        contact_title = "联系我们"
        contact_more = "前往联系页"
        pause = "暂停轮播"
        play_carousel = "继续轮播"
        prev = "上一张"
        next_ = "下一张"
    else:
        slides = [
            ("hero-01-company.jpg", "Motor controllers and automotive software", "about.html", "About us", "Illustration of an e-compressor and controller"),
            ("hero-02-hv.jpg", "High-voltage compressor controllers", "products.html#compressor", "View products", "Illustration of a high-voltage compressor controller"),
            ("hero-03-lv.jpg", "Low-voltage dual-motor drive", "products.html#epump", "View products", "Illustration of a low-voltage controller"),
            ("hero-04-software.jpg", "Custom software and AUTOSAR basic software", "products.html#software", "View software", "Illustration for automotive software services"),
        ]
        intro_eyebrow = "Company profile"
        intro_title = "About LOSTECH"
        intro = "Nanjing LOSTECH Technology Co., Ltd. is based in Jiangning District, Nanjing, and was founded in 2020. The company supplies motor controllers for e-compressors and e-pumps, plus custom software development and AUTOSAR basic software services."
        intro_link = "Read the company profile"
        video_title = "Product videos"
        videos = [
            ("High-voltage compressor controller", "video-hv.mp4", "video-hv-poster.png", "Cover of the high-voltage compressor controller video"),
            ("Low-voltage dual-motor drive", "video-lv.mp4", "video-lv-poster.png", "Cover of the low-voltage dual-motor drive video"),
            ("Brushless motor control", "video-motor.mp4", "video-motor-poster.png", "Cover of the brushless motor control video"),
        ]
        play = "Play"
        cards_title = "Products and services"
        cards = [
            ("card-hv.jpg", "High-voltage compressor controllers", "products.html#compressor", "View products", "Illustration of a high-voltage compressor and controller"),
            ("card-lv.jpg", "Low-voltage e-pump and motor controllers", "products.html#epump", "View products", "Illustration of a low-voltage controller"),
            ("card-software.jpg", "Custom software and AUTOSAR basic software", "products.html#software", "View software", "Illustration for software services"),
        ]
        contact_title = "Contact"
        contact_more = "Go to contact"
        pause = "Pause carousel"
        play_carousel = "Play carousel"
        prev = "Previous slide"
        next_ = "Next slide"

    slide_html = []
    dots = []
    for i, (img, headline, href, label, alt) in enumerate(slides):
        current = " is-active" if i == 0 else ""
        hidden = "" if i == 0 else ' aria-hidden="true"'
        heading = "h1" if i == 0 else "h2"
        mobile = img.replace(".jpg", "-m.jpg")
        slide_html.append(f"""        <article class="hero-slide{current}" data-slide{hidden}>
          <picture>
            <source media="(max-width: 900px)" srcset="{p}assets/img/{mobile}" width="1080" height="1440">
            <img src="{p}assets/img/{img}" width="1920" height="900" alt="{alt}">
          </picture>
          <div class="hero-copy">
            <{heading}>{headline}</{heading}>
            <a class="btn btn-primary" href="{href}">{label}</a>
          </div>
        </article>""")
        dots.append(f'<button type="button" class="hero-dot{" is-active" if i == 0 else ""}" data-slide-to="{i}" aria-label="{i + 1}"></button>')

    video_html = []
    for title, video_name, poster_name, poster_alt in videos:
        video_html.append(f"""          <article class="video-card">
            <div class="video-frame">
              <button type="button" class="video-cover" data-video-play aria-label="{play} {title}">
                <img src="{p}assets/img/{poster_name}" width="1080" height="1920" alt="{poster_alt}">
                <span class="video-play">{play}</span>
              </button>
              <video playsinline preload="none" controls hidden data-video data-src="{p}assets/video/{video_name}" poster="{p}assets/img/{poster_name}"></video>
            </div>
            <h3>{title}</h3>
          </article>""")

    card_html = []
    for img, title, href, label, alt in cards:
        card_html.append(f"""          <a class="image-card" href="{href}">
            <img src="{p}assets/img/{img}" width="1200" height="800" alt="{alt}">
            <span class="image-card-body">
              <strong>{title}</strong>
              <span>{label}</span>
            </span>
          </a>""")

    body = f"""    <section class="hero-carousel" data-carousel aria-roledescription="carousel" aria-label="{intro_title}">
      <div class="hero-track">
{chr(10).join(slide_html)}
      </div>
      <div class="hero-controls">
        <button type="button" class="hero-nav" data-slide-prev aria-label="{prev}">‹</button>
        <div class="hero-dots" data-slide-dots>
          {"".join(dots)}
        </div>
        <button type="button" class="hero-nav" data-slide-next aria-label="{next_}">›</button>
        <button type="button" class="hero-pause" data-slide-pause aria-pressed="false" data-label-pause="{pause}" data-label-play="{play_carousel}">{pause}</button>
      </div>
    </section>
    <section class="section">
      <div class="wrap home-intro">
        <p class="eyebrow">{intro_eyebrow}</p>
        <h2>{intro_title}</h2>
        <p>{intro}</p>
        <p><a href="about.html">{intro_link}</a></p>
      </div>
    </section>
    <section class="section section-alt">
      <div class="wrap">
        <div class="section-head">
          <h2>{video_title}</h2>
        </div>
        <div class="video-grid">
{chr(10).join(video_html)}
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <h2>{cards_title}</h2>
        </div>
        <div class="image-card-grid">
{chr(10).join(card_html)}
        </div>
      </div>
    </section>
{culture_teaser(lang)}
    <section class="section section-alt">
      <div class="wrap">
        <div class="section-head">
          <h2>{contact_title}</h2>
        </div>
        <article class="image-card contact-image-card">
          <div class="contact-visual" aria-hidden="true"></div>
          <div class="image-card-body">
            <strong>{contact_title}</strong>
{contact_dl(lang)}
            <p><a class="btn btn-primary" href="contact.html">{contact_more}</a></p>
          </div>
        </article>
      </div>
    </section>"""
    return layout(lang, "index.html", t["home_title"], t["home_desc"], body)


def about(lang: str) -> str:
    t = COPY[lang]
    if lang == "zh":
        title = "关于我们｜致佑源 LOSTECH"
        desc = "南京致佑源科技有限公司位于南京市江宁区，成立于 2020 年，从事电机控制器与软件服务。"
        body = f"""    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">关于我们</p>
        <h1>公司简介</h1>
        <p>南京致佑源科技有限公司。品牌中文名致佑源，英文名 LOSTECH。</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap prose">
        <h2>基本信息</h2>
        <p>公司位于六朝古都南京市江宁区，成立于 2020 年。</p>
        <p>主营业务包括电机控制器与软件服务。电机控制器覆盖电动压缩机控制器与电动泵控制器。软件服务包括软件定制开发与 AUTOSAR 基础软件开发。</p>
        <p>产品面向 PMSM / BLDC 电机控制应用，软件服务按控制器应用提供诊断、Bootloader 与芯片基础软件开发。</p>
      </div>
    </section>
    <section class="section section-alt">
      <div class="wrap">
        <div class="section-head">
          <h2>业务范围</h2>
        </div>
        <div class="grid-2">
          <article class="card">
            <p class="kicker">电机控制器</p>
            <h3>电动压缩机与电动泵</h3>
            <p>提供电动压缩机控制器与电动泵控制器，覆盖高压压缩机控制器，以及低压电动泵、PMSM 与 BLDC 控制器。</p>
            <p><a href="products.html">查看产品</a></p>
          </article>
          <article class="card">
            <p class="kicker">软件服务</p>
            <h3>定制开发与基础软件</h3>
            <p>提供软件定制开发与 AUTOSAR 基础软件开发，包括诊断与 Bootloader，以及芯片 MCAL 软件包。</p>
            <p><a href="products.html#software">查看软件服务</a></p>
          </article>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap contact-grid">
        <article class="contact-card">
          <h2>联系方式</h2>
{contact_dl(lang)}
        </article>
        <article class="contact-card">
          <h2>来访与函询</h2>
          <p>欢迎通过地址、邮箱或电话联系。详细沟通方式见联系我们页面。</p>
          <p><a class="btn btn-primary" href="contact.html">联系我们</a></p>
        </article>
      </div>
    </section>"""
        return layout(lang, "about.html", title, desc, body)

    title = "About | LOSTECH"
    desc = "Nanjing LOSTECH Technology Co., Ltd. is based in Jiangning District, Nanjing, and was founded in 2020."
    body = f"""    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">About</p>
        <h1>Company profile</h1>
        <p>Nanjing LOSTECH Technology Co., Ltd. The Chinese brand name is 致佑源; the English brand name is LOSTECH.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap prose">
        <h2>Overview</h2>
        <p>The company is located in Jiangning District, Nanjing, and was founded in 2020.</p>
        <p>Its business covers motor controllers and software services. Motor controllers include e-compressor controllers and e-pump controllers. Software services include custom software development and AUTOSAR basic software development.</p>
        <p>Products serve PMSM / BLDC motor control applications. Software services cover diagnostics, bootloader work, and MCU basic software by controller application.</p>
      </div>
    </section>
    <section class="section section-alt">
      <div class="wrap">
        <div class="section-head">
          <h2>Business scope</h2>
        </div>
        <div class="grid-2">
          <article class="card">
            <p class="kicker">Motor controllers</p>
            <h3>E-compressors and e-pumps</h3>
            <p>E-compressor controllers and e-pump controllers, including high-voltage compressor controllers and low-voltage controllers for e-pumps, PMSM and BLDC motors.</p>
            <p><a href="products.html">View products</a></p>
          </article>
          <article class="card">
            <p class="kicker">Software services</p>
            <h3>Custom development and basic software</h3>
            <p>Custom software development and AUTOSAR basic software development, including diagnostics, bootloader modules, and MCU MCAL packages.</p>
            <p><a href="products.html#software">View software services</a></p>
          </article>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap contact-grid">
        <article class="contact-card">
          <h2>Contact details</h2>
{contact_dl(lang)}
        </article>
        <article class="contact-card">
          <h2>Enquiries</h2>
          <p>Please contact us by address, email or phone. Full details are on the contact page.</p>
          <p><a class="btn btn-primary" href="contact.html">Contact us</a></p>
        </article>
      </div>
    </section>"""
    return layout(lang, "about.html", title, desc, body)


def products(lang: str) -> str:
    if lang == "zh":
        title = "产品｜致佑源 LOSTECH 电机控制器"
        desc = "致佑源电机控制器型号与参数，覆盖低压电动泵、低压 PMSM 与高压压缩机控制器，以及软件服务。"
        body = f"""    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">产品</p>
        <h1>产品与服务</h1>
        <p>产品线包括低压电动泵 / BLDC 控制器、低压 PMSM 控制器与高压压缩机控制器。软件服务包括定制开发与 AUTOSAR 基础软件 / MCAL。下表参数摘自公司介绍材料。高压压缩机控制器额定工作电压为 {hv_voltage(lang)}。</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <article class="product-block" id="epump">
          <h2>低压电动泵 / BLDC</h2>
          <p>适用于低压大功率无感 BLDC 电机，可同时驱动 2 个无感 BLDC 电机。</p>
          <div class="table-wrap">
            <table>
              <thead>
                <tr><th>型号</th><th>特点</th><th>参数</th></tr>
              </thead>
              <tbody>
                <tr>
                  <td class="model" data-label="型号">Z28_24402Bsc</td>
                  <td data-label="特点">低压大功率无感 BLDC；可同时驱动 2 个无感 BLDC 电机。</td>
                  <td data-label="参数">额定工作电压：24V（18~26V）<br>工作温度：-40 ~ 85℃<br>控制接口：PWM、Modbus（RS485，CAN）<br>诊断功能：过流、过压等<br>其他功能：标定、在线更新 OTA</td>
                </tr>
              </tbody>
            </table>
          </div>
          <ul class="legend">
            <li>型号说明：s = 0 无感；c = 1 PWM，2 RS485，3 CAN。</li>
          </ul>
        </article>

        <article class="product-block" id="pmsm">
          <h2>低压 PMSM</h2>
          <p>低压小功率无感 PMSM 电机控制，以及低压中功率有感 PMSM 电机控制。</p>
          <div class="table-wrap">
            <table>
              <thead>
                <tr><th>型号</th><th>特点</th><th>参数</th></tr>
              </thead>
              <tbody>
                <tr>
                  <td class="model" data-label="型号">Z33_12101Psc<br>Z33_24101Psc</td>
                  <td data-label="特点">低压小功率无感 PMSM 电机控制。</td>
                  <td data-label="参数">额定工作电压：12V（9~16V）<br>最高工作电流：10A<br>工作温度：-40 ~ 85℃<br>控制接口：PWM、Modbus（RS485，CAN）<br>诊断功能：过流、过压等<br>其他功能：标定、在线更新 OTA</td>
                </tr>
                <tr>
                  <td class="model" data-label="型号">Z33_12301Psc<br>Z33_24301Psc</td>
                  <td data-label="特点">低压中功率有感 PMSM 电机；弱磁能力。</td>
                  <td data-label="参数">额定工作电压：12V（9~16V）、24V（18~26V）<br>最高工作电流：30A<br>工作温度：-40 ~ 85℃<br>控制接口：PWM、Modbus（RS485，CAN）<br>诊断功能：过流、过压等<br>其他功能：标定、在线更新 OTA</td>
                </tr>
              </tbody>
            </table>
          </div>
          <ul class="legend">
            <li>无感型号说明：s = 0 无感；c = 1 PWM，3 CAN。</li>
            <li>有感型号说明：s = 1 MR，2 霍尔；c = 1 PWM，3 CAN。</li>
          </ul>
        </article>

        <article class="product-block" id="compressor">
          <h2>高压压缩机控制器</h2>
          <p>高压大功率无感 PMSM 电机控制，应用于电动汽车电动压缩机等场景。</p>
          <div class="table-wrap">
            <table>
              <thead>
                <tr><th>型号</th><th>特点</th><th>参数</th></tr>
              </thead>
              <tbody>
                <tr>
                  <td class="model" data-label="型号">Z32_3H201Psc<br>Z32_8H101Psc</td>
                  <td data-label="特点">高压大功率无感 PMSM 电机控制，例如电动汽车电动压缩机。</td>
                  <td data-label="参数">额定工作电压：{hv_voltage(lang)}<br>最高工作电流：20A，10A {pending_mark(lang)}<br>工作温度：-40 ~ 105℃<br>控制接口：PWM、LIN、CAN<br>诊断功能：过流、过压等<br>其他功能：标定、在线更新 OTA</td>
                </tr>
              </tbody>
            </table>
          </div>
          <ul class="legend">
            <li>型号说明：s = 0 无感；c = 1 PWM，3 CAN，4 LIN。</li>
            <li class="pending-note">型号与最高工作电流的对应关系 {pending_mark(lang)}：材料写作 Z32_3H201Psc / Z32_8H101Psc，最高工作电流 20A，10A。</li>
          </ul>
        </article>
      </div>
    </section>
    <section class="section section-alt" id="software">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">软件服务</p>
          <h2>定制开发与 AUTOSAR 基础软件</h2>
          <p>软件服务包括软件定制开发与 AUTOSAR 基础软件开发。以下案例按应用描述。</p>
        </div>
        <h3>软件定制开发</h3>
        <ol class="case-list">
          <li>
            <h3>组合开关模块</h3>
            <p>开发 UDS 诊断与 Bootloader 模块，应用于组合开关模块。</p>
          </li>
          <li>
            <h3>空调压缩机控制器</h3>
            <p>开发 UDS 诊断与 Bootloader 模块，应用于空调压缩机。</p>
          </li>
          <li>
            <h3>空调压缩机控制器</h3>
            <p>开发 UDS 诊断与 Bootloader 模块，应用于另一空调压缩机项目。</p>
          </li>
        </ol>
        <h3 class="software-subhead">AUTOSAR 基础软件 / MCAL</h3>
        <ol class="case-list">
          <li>
            <h3>压缩机控制器 MCAL</h3>
            <p>开发 S32K146 芯片的 MCAL 软件包，应用于压缩机控制器。</p>
          </li>
          <li>
            <h3>空调控制器 MCAL</h3>
            <p>开发芯旺微 KF32A140 芯片的 MCAL 软件包，应用于空调黑盒子控制器。</p>
          </li>
        </ol>
      </div>
    </section>"""
        return layout(lang, "products.html", title, desc, body)

    title = "Products | LOSTECH motor controllers"
    desc = "LOSTECH motor controller models and parameters for low-voltage e-pumps, low-voltage PMSM, high-voltage compressor controllers, and software services."
    body = f"""    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Products</p>
        <h1>Products and services</h1>
        <p>Product lines include low-voltage e-pump / BLDC controllers, low-voltage PMSM controllers, and high-voltage compressor controllers. Software services include custom development and AUTOSAR basic software / MCAL. High-voltage compressor controller rated operating voltage is {hv_voltage(lang)}.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <article class="product-block" id="epump">
          <h2>Low-voltage e-pump / BLDC</h2>
          <p>Used to control sensorless low-voltage high-power BLDC motors. This inverter can control two BLDC motors at one time.</p>
          <div class="table-wrap">
            <table>
              <thead>
                <tr><th>Model</th><th>Usage</th><th>Parameters</th></tr>
              </thead>
              <tbody>
                <tr>
                  <td class="model" data-label="Model">Z28_24402Bsc</td>
                  <td data-label="Usage">Low-voltage high-power sensorless BLDC; can drive two sensorless BLDC motors.</td>
                  <td data-label="Parameters">Rated voltage: 24V (18–26V)<br>Temperature: -40 ~ 85℃<br>Communication: PWM, Modbus (RS485, CAN)<br>Diagnostics: over current, over voltage, etc.<br>Additional: calibration, OTA</td>
                </tr>
              </tbody>
            </table>
          </div>
          <ul class="legend">
            <li>Model code: s = 0 sensorless; c = 1 PWM, 2 RS485, 3 CAN.</li>
          </ul>
        </article>

        <article class="product-block" id="pmsm">
          <h2>Low-voltage PMSM</h2>
          <p>Low-voltage low-power sensorless PMSM control, and low-voltage mid-power sensored PMSM control.</p>
          <div class="table-wrap">
            <table>
              <thead>
                <tr><th>Model</th><th>Usage</th><th>Parameters</th></tr>
              </thead>
              <tbody>
                <tr>
                  <td class="model" data-label="Model">Z33_12101Psc<br>Z33_24101Psc</td>
                  <td data-label="Usage">Low-voltage low-power sensorless PMSM control.</td>
                  <td data-label="Parameters">Rated voltage: 12V (9–16V)<br>Maximum current: 10A<br>Temperature: -40 ~ 85℃<br>Communication: PWM, Modbus (RS485, CAN)<br>Diagnostics: over current, over voltage, etc.<br>Additional: calibration, OTA</td>
                </tr>
                <tr>
                  <td class="model" data-label="Model">Z33_12301Psc<br>Z33_24301Psc</td>
                  <td data-label="Usage">Low-voltage mid-power sensored PMSM; field weakening.</td>
                  <td data-label="Parameters">Rated voltage: 12V (9–16V), 24V (18–26V)<br>Maximum current: 30A<br>Temperature: -40 ~ 85℃<br>Communication: PWM, Modbus (RS485, CAN)<br>Diagnostics: over current, over voltage, etc.<br>Additional: calibration, OTA</td>
                </tr>
              </tbody>
            </table>
          </div>
          <ul class="legend">
            <li>Sensorless model code: s = 0 sensorless; c = 1 PWM, 3 CAN.</li>
            <li>Sensored model code: s = 1 MR, 2 Hall; c = 1 PWM, 3 CAN.</li>
          </ul>
        </article>

        <article class="product-block" id="compressor">
          <h2>High-voltage compressor controller</h2>
          <p>High-voltage sensorless PMSM motor control, such as an e-compressor for an EV.</p>
          <div class="table-wrap">
            <table>
              <thead>
                <tr><th>Model</th><th>Usage</th><th>Parameters</th></tr>
              </thead>
              <tbody>
                <tr>
                  <td class="model" data-label="Model">Z32_3H201Psc<br>Z32_8H101Psc</td>
                  <td data-label="Usage">High-voltage high-power sensorless PMSM control, for example an EV e-compressor.</td>
                  <td data-label="Parameters">Rated voltage: {hv_voltage(lang)}<br>Maximum current: 20A, 10A {pending_mark(lang)}<br>Temperature: -40 ~ 105℃<br>Communication: PWM, LIN, CAN<br>Diagnostics: over current, over voltage, etc.<br>Additional: calibration, OTA</td>
                </tr>
              </tbody>
            </table>
          </div>
          <ul class="legend">
            <li>Model code: s = 0 sensorless; c = 1 PWM, 3 CAN, 4 LIN.</li>
            <li class="pending-note">Model-to-current correspondence {pending_mark(lang)}: the brochure lists Z32_3H201Psc / Z32_8H101Psc with maximum current 20A, 10A.</li>
          </ul>
        </article>
      </div>
    </section>
    <section class="section section-alt" id="software">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">Software services</p>
          <h2>Custom development and AUTOSAR basic software</h2>
          <p>Software services include custom software development and AUTOSAR basic software development. Cases below are described by application.</p>
        </div>
        <h3>Custom software development</h3>
        <ol class="case-list">
          <li>
            <h3>Multifunction switch module</h3>
            <p>Developed UDS diagnostics and a bootloader for a multifunction steering-wheel switch module.</p>
          </li>
          <li>
            <h3>A/C compressor controller</h3>
            <p>Developed UDS diagnostics and a bootloader for an automotive A/C compressor.</p>
          </li>
          <li>
            <h3>A/C compressor controller</h3>
            <p>Developed UDS diagnostics and a bootloader for another automotive A/C compressor project.</p>
          </li>
        </ol>
        <h3 class="software-subhead">AUTOSAR basic software / MCAL</h3>
        <ol class="case-list">
          <li>
            <h3>Compressor controller MCAL</h3>
            <p>Developed an MCAL package for S32K146, used on a compressor controller.</p>
          </li>
          <li>
            <h3>HVAC controller MCAL</h3>
            <p>Developed an MCAL package for ChipON KF32A140, used on an HVAC black-box controller.</p>
          </li>
        </ol>
      </div>
    </section>"""
    return layout(lang, "products.html", title, desc, body)


def culture_teaser(lang: str) -> str:
    if not PUBLISH_CULTURE:
        return ""
    if lang == "zh":
        return """    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">企业文化</p>
          <h2>使命 · 愿景 · 核心价值观</h2>
          <p>企业文化正式表述尚未由公司提供。以下为内部审阅占位，不作为对外口径。</p>
        </div>
        <div class="grid-3">
          <article class="placeholder-card">
            <p class="placeholder-label">待公司提供</p>
            <h3>使命</h3>
            <p>待公司提供使命表述。</p>
          </article>
          <article class="placeholder-card">
            <p class="placeholder-label">待公司提供</p>
            <h3>愿景</h3>
            <p>待公司提供愿景表述。</p>
          </article>
          <article class="placeholder-card">
            <p class="placeholder-label">待公司提供</p>
            <h3>核心价值观</h3>
            <p>待公司提供核心价值观及简要说明。</p>
          </article>
        </div>
        <p class="section-more"><a href="culture.html">查看企业文化草稿</a></p>
      </div>
    </section>
"""
    return """    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <p class="eyebrow">Culture</p>
          <h2>Mission · Vision · Core values</h2>
          <p>Official culture wording has not been provided. The text below is an internal placeholder and is not approved external copy.</p>
        </div>
        <div class="grid-3">
          <article class="placeholder-card">
            <p class="placeholder-label">To be provided</p>
            <h3>Mission</h3>
            <p>Mission wording to be provided by the company.</p>
          </article>
          <article class="placeholder-card">
            <p class="placeholder-label">To be provided</p>
            <h3>Vision</h3>
            <p>Vision wording to be provided by the company.</p>
          </article>
          <article class="placeholder-card">
            <p class="placeholder-label">To be provided</p>
            <h3>Core values</h3>
            <p>Core values and short explanations to be provided by the company.</p>
          </article>
        </div>
        <p class="section-more"><a href="culture.html">View the culture draft</a></p>
      </div>
    </section>
"""


def culture_redirect(lang: str) -> str:
    target = "index.html"
    title = "致佑源 LOSTECH" if lang == "zh" else "LOSTECH"
    return f"""<!DOCTYPE html>
<html lang="{"zh-CN" if lang == "zh" else "en"}">
<head>
  <meta charset="utf-8">
  <meta http-equiv="refresh" content="0; url={target}">
  <link rel="canonical" href="{target}">
  <title>{title}</title>
  <meta name="robots" content="noindex">
</head>
<body>
  <p><a href="{target}">{"返回首页" if lang == "zh" else "Back to home"}</a></p>
</body>
</html>
"""


def culture(lang: str) -> str:
    if lang == "zh":
        title = "企业文化｜致佑源 LOSTECH"
        desc = "致佑源企业文化草稿。使命、愿景与核心价值观待公司提供正式表述。"
        body = """    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">企业文化</p>
        <h1>使命、愿景与核心价值观</h1>
        <p>公司尚未提供企业文化正式表述。本页为内部审阅草稿，占位文字不作为官方口径。</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="draft-note">
          <strong>草稿说明：</strong>以下三栏均为占位，待公司提供正式文案后替换。请勿将「待公司提供」视为已确认的使命、愿景或价值观。
        </div>
        <div class="culture-stack">
          <article class="placeholder-card">
            <p class="placeholder-label">待公司提供</p>
            <h2>使命</h2>
            <p>待公司提供使命表述。</p>
          </article>
          <article class="placeholder-card">
            <p class="placeholder-label">待公司提供</p>
            <h2>愿景</h2>
            <p>待公司提供愿景表述。</p>
          </article>
          <article class="placeholder-card">
            <p class="placeholder-label">待公司提供</p>
            <h2>核心价值观</h2>
            <p>待公司提供核心价值观条目，以及每条的简要说明。</p>
          </article>
        </div>
      </div>
    </section>
    <section class="section section-alt">
      <div class="wrap">
        <div class="section-head">
          <h2>仍需公司提供的内容</h2>
          <p>市场负责人审阅本稿时，请补充以下材料。</p>
        </div>
        <ul class="need-list">
          <li>使命：一句正式表述，以及可选的简短说明。</li>
          <li>愿景：一句正式表述，以及可选的简短说明。</li>
          <li>核心价值观：价值观名称列表，以及每条的简要说明。</li>
          <li>如需配图、口号或对外禁用表述，请一并给出。</li>
        </ul>
      </div>
    </section>"""
        return layout(lang, "culture.html", title, desc, body)

    title = "Culture | LOSTECH"
    desc = "LOSTECH culture draft. Mission, vision and core values are waiting for official company wording."
    body = """    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Culture</p>
        <h1>Mission, vision and core values</h1>
        <p>The company has not provided official culture wording. This page is an internal review draft. Placeholder text is not approved external copy.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="draft-note">
          <strong>Draft note:</strong> The three blocks below are placeholders. Replace them after the company provides official wording. Do not treat “To be provided” as confirmed mission, vision or values.
        </div>
        <div class="culture-stack">
          <article class="placeholder-card">
            <p class="placeholder-label">To be provided</p>
            <h2>Mission</h2>
            <p>Mission wording to be provided by the company.</p>
          </article>
          <article class="placeholder-card">
            <p class="placeholder-label">To be provided</p>
            <h2>Vision</h2>
            <p>Vision wording to be provided by the company.</p>
          </article>
          <article class="placeholder-card">
            <p class="placeholder-label">To be provided</p>
            <h2>Core values</h2>
            <p>Core value names and a short explanation for each are to be provided by the company.</p>
          </article>
        </div>
      </div>
    </section>
    <section class="section section-alt">
      <div class="wrap">
        <div class="section-head">
          <h2>Content still needed from the company</h2>
          <p>Please supply the following for marketing review.</p>
        </div>
        <ul class="need-list">
          <li>Mission: one official statement, plus an optional short explanation.</li>
          <li>Vision: one official statement, plus an optional short explanation.</li>
          <li>Core values: the value names, plus a short explanation for each.</li>
          <li>Any approved images, slogans, or wording that must not be used externally.</li>
        </ul>
      </div>
    </section>"""
    return layout(lang, "culture.html", title, desc, body)


def contact(lang: str) -> str:
    t = COPY[lang]
    if lang == "zh":
        title = "联系我们｜致佑源 LOSTECH"
        desc = "通过地址、邮箱或电话联系南京致佑源科技有限公司。"
        body = f"""    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">联系我们</p>
        <h1>地址与联系方式</h1>
        <p>欢迎通过公司地址、邮箱或电话与我们联系。</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap contact-grid">
        <article class="contact-card">
          <h2>联系方式</h2>
{contact_dl(lang)}
        </article>
        <article class="contact-card">
          <h2>业务沟通</h2>
          <p>如需了解电机控制器型号参数，或软件定制开发、AUTOSAR 基础软件 / MCAL 开发，请发送邮件说明应用场景与需求。</p>
          <p><a class="btn btn-primary" href="mailto:{t["email"]}">发送邮件</a></p>
        </article>
      </div>
    </section>"""
        return layout(lang, "contact.html", title, desc, body)

    title = "Contact | LOSTECH"
    desc = "Contact Nanjing LOSTECH Technology Co., Ltd. by address, email or phone."
    body = f"""    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Contact</p>
        <h1>Address and contact details</h1>
        <p>Please reach us by company address, email or phone.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap contact-grid">
        <article class="contact-card">
          <h2>Details</h2>
{contact_dl(lang)}
        </article>
        <article class="contact-card">
          <h2>Project enquiries</h2>
          <p>For motor controller parameters, custom software development, or AUTOSAR basic software / MCAL development, please email the application and requirements.</p>
          <p><a class="btn btn-primary" href="mailto:{t["email"]}">Send email</a></p>
        </article>
      </div>
    </section>"""
    return layout(lang, "contact.html", title, desc, body)


def not_found(lang: str) -> str:
    if lang == "zh":
        body = f"""    <section class="page-hero not-found">
      <div class="wrap">
        <p class="eyebrow">404</p>
        <h1>页面不存在</h1>
        <p>请返回首页，或通过导航查看关于我们、产品{"、企业文化" if PUBLISH_CULTURE else ""}与联系方式。</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="index.html">返回首页</a>
          <a class="btn btn-secondary" href="contact.html">联系我们</a>
        </div>
      </div>
    </section>"""
        return layout(lang, "404.html", "页面不存在｜致佑源 LOSTECH", "请求的页面不存在。请返回致佑源 LOSTECH 首页或通过导航继续浏览。", body)
    body = f"""    <section class="page-hero not-found">
      <div class="wrap">
        <p class="eyebrow">404</p>
        <h1>Page not found</h1>
        <p>Return to the home page, or use the navigation to view About, Products{", Culture" if PUBLISH_CULTURE else ""} and Contact.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="index.html">Back to home</a>
          <a class="btn btn-secondary" href="contact.html">Contact</a>
        </div>
      </div>
    </section>"""
    return layout(lang, "404.html", "Page not found | LOSTECH", "The requested page was not found. Return to the LOSTECH home page or continue from the navigation.", body)


def software_redirect(lang: str) -> str:
    target = "products.html#software"
    if lang == "zh":
        title = "软件服务｜致佑源 LOSTECH"
        desc = "软件定制开发与 AUTOSAR 基础软件 / MCAL 开发，案例按应用描述。"
        body = f"""    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">软件服务</p>
        <h1>软件服务已并入产品页</h1>
        <p>定制开发与 AUTOSAR 基础软件内容现在位于产品页。</p>
        <div class="btn-row"><a class="btn btn-primary" href="{target}">查看软件服务</a></div>
      </div>
    </section>"""
    else:
        title = "Software | LOSTECH"
        desc = "Custom software development and AUTOSAR basic software / MCAL development, described by application."
        body = f"""    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Software</p>
        <h1>Software services are on the products page</h1>
        <p>Custom development and AUTOSAR basic software content now sits on the products page.</p>
        <div class="btn-row"><a class="btn btn-primary" href="{target}">View software services</a></div>
      </div>
    </section>"""
    html = layout(lang, "software.html", title, desc, body)
    return html.replace(
        "</head>",
        f'  <meta http-equiv="refresh" content="0; url={target}">\n  <link rel="canonical" href="{target}">\n</head>',
        1,
    )


def copy_assets() -> None:
    dest_img = SITE / "assets" / "img"
    dest_fonts = SITE / "assets" / "fonts"
    dest_img.mkdir(parents=True, exist_ok=True)
    dest_fonts.mkdir(parents=True, exist_ok=True)
    for name in [
        "logo-light.svg",
        "logo-dark.svg",
        "logo-light.png",
        "favicon-32.png",
        "favicon-48.png",
        "favicon.ico",
        "apple-touch-icon.png",
        "avatar-light.png",
        "hero-01-company.jpg",
        "hero-02-hv.jpg",
        "hero-03-lv.jpg",
        "hero-04-software.jpg",
        "hero-01-company-m.jpg",
        "hero-02-hv-m.jpg",
        "hero-03-lv-m.jpg",
        "hero-04-software-m.jpg",
        "card-hv.jpg",
        "card-lv.jpg",
        "card-software.jpg",
        "video-hv-poster.png",
        "video-lv-poster.png",
        "video-motor-poster.png",
    ]:
        src = ASSET_SRC / "img" / name
        if src.exists():
            shutil.copy2(src, dest_img / name)
    dest_video = SITE / "assets" / "video"
    dest_video.mkdir(parents=True, exist_ok=True)
    for name in ["video-hv.mp4", "video-lv.mp4", "video-motor.mp4"]:
        src = ASSET_SRC / "video" / name
        if src.exists():
            shutil.copy2(src, dest_video / name)
    for src in (ASSET_SRC / "fonts").glob("*.woff2"):
        shutil.copy2(src, dest_fonts / src.name)


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    SITE.mkdir(parents=True, exist_ok=True)
    copy_assets()
    pages = {
        "index.html": home,
        "about.html": about,
        "products.html": products,
        "contact.html": contact,
        "404.html": not_found,
        "software.html": software_redirect,
    }
    if PUBLISH_CULTURE:
        pages["culture.html"] = culture
    else:
        pages["culture.html"] = culture_redirect
    for lang, folder in (("zh", SITE), ("en", SITE / "en")):
        for filename, builder in pages.items():
            write(folder / filename, builder(lang))
    write(SITE / "robots.txt", "User-agent: *\nAllow: /\n")
    print(f"Built static site in {SITE}")


if __name__ == "__main__":
    main()
