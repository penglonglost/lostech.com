#!/usr/bin/env python3
"""Generate the bilingual static site into site/."""

from __future__ import annotations

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
ASSET_SRC = ROOT / "assets"

# Brochure wording. Keep in sync with site/js/config.js.
HV_VOLTAGE = "350V, 800V"

NAV = {
    "zh": [
        ("index.html", "首页"),
        ("about.html", "公司介绍"),
        ("products.html", "产品"),
        ("software.html", "软件服务"),
        ("contact.html", "联系我们"),
    ],
    "en": [
        ("index.html", "Home"),
        ("about.html", "Company"),
        ("products.html", "Products"),
        ("software.html", "Software"),
        ("contact.html", "Contact"),
    ],
}

COPY = {
    "zh": {
        "lang": "zh-CN",
        "skip": "跳到主要内容",
        "menu": "打开导航",
        "company": "南京致佑源科技有限公司",
        "brand_cn": "致佑源",
        "footer_nav": "导航",
        "footer_contact": "联系",
        "address": "南京市雨花台区大周路32号2幢1226、1227室",
        "email": "penglong@lostech.cn",
        "phone": "17302508923",
        "person": "彭龙",
        "rights": "南京致佑源科技有限公司",
        "home_title": "致佑源 LOSTECH｜电机控制器与汽车电子软件",
        "home_desc": "南京致佑源科技有限公司提供电动压缩机、电动泵及 PMSM / BLDC 电机控制器，以及定制软件与 AUTOSAR 基础软件开发。",
    },
    "en": {
        "lang": "en",
        "skip": "Skip to content",
        "menu": "Open navigation",
        "company": "Nanjing LOSTECH Technology Co., Ltd.",
        "brand_cn": "致佑源",
        "footer_nav": "Navigate",
        "footer_contact": "Contact",
        "address": "Room 1226 & 1227, Building 2, No. 32 Dazhou Road, Yuhuatai District, Nanjing",
        "email": "penglong@lostech.cn",
        "phone": "17302508923",
        "person": "Peng Long",
        "rights": "Nanjing LOSTECH Technology Co., Ltd.",
        "home_title": "LOSTECH | Motor controllers and automotive software",
        "home_desc": "Nanjing LOSTECH develops motor controllers for e-compressors, e-pumps and PMSM / BLDC motors, plus custom software and AUTOSAR basic software.",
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
    for href, label in NAV[lang]:
        current_attr = ' aria-current="page"' if href == current else ""
        nav_links.append(f'<a href="{href}"{current_attr}>{label}</a>')
    zh_href = page_href(lang, current, "zh")
    en_href = page_href(lang, current, "en")
    zh_cur = ' aria-current="true"' if lang == "zh" else ""
    en_cur = ' aria-current="true"' if lang == "en" else ""
    home = "index.html"
    return f"""  <a class="skip-link" href="#main">{t["skip"]}</a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="{home}">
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
    nav_links = "".join(f'<a href="{href}">{label}</a>' for href, label in NAV[lang])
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
        <a href="mailto:{t["email"]}">{t["email"]}</a><br>
        <a href="tel:{t["phone"]}">{t["phone"]}</a></p>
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


def home(lang: str) -> str:
    if lang == "zh":
        body = f"""    <section class="hero">
      <div class="wrap hero-grid">
        <div>
          <p class="eyebrow">南京 · 雨花台</p>
          <h1>电机控制器与汽车电子软件</h1>
          <p class="lead">南京致佑源科技有限公司成立于 2020 年，面向电动压缩机、电动泵以及 PMSM / BLDC 电机提供控制器产品，并提供软件定制开发与 AUTOSAR 基础软件 / MCAL 开发服务。</p>
          <div class="btn-row">
            <a class="btn btn-primary" href="products.html">查看产品</a>
            <a class="btn btn-secondary" href="contact.html">联系我们</a>
          </div>
        </div>
        <div class="hero-logo">
          <img src="assets/img/logo-light.svg" width="280" height="280" alt="致佑源 LOSTECH 标志">
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="stats">
          <div class="stat"><strong>2020</strong><span>公司成立</span></div>
          <div class="stat"><strong>约 30</strong><span>团队人数</span></div>
          <div class="stat"><strong>20</strong><span>软件人员</span></div>
          <div class="stat"><strong>2</strong><span>硬件人员</span></div>
        </div>
      </div>
    </section>
    <section class="section section-alt">
      <div class="wrap">
        <div class="section-head">
          <h2>主营业务</h2>
          <p>围绕电机驱动与汽车电子软件，提供控制器产品和工程开发服务。</p>
        </div>
        <div class="grid-2">
          <article class="card">
            <p class="kicker">电机控制器</p>
            <h3>电动压缩机与电动泵控制器</h3>
            <p>产品覆盖高压电动压缩机控制器，以及低压电动泵、PMSM 与 BLDC 电机控制器。支持 PWM、LIN、CAN、RS485 等接口，并提供过流、过压诊断，以及标定与 OTA。</p>
            <p><a href="products.html">查看型号与参数</a></p>
          </article>
          <article class="card">
            <p class="kicker">软件服务</p>
            <h3>定制开发与基础软件</h3>
            <p>提供软件定制开发，以及 AUTOSAR 基础软件 / MCAL 开发。项目案例按应用描述，包括诊断与 Bootloader，以及芯片 MCAL 软件包。</p>
            <p><a href="software.html">了解软件服务</a></p>
          </article>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <h2>产品系列</h2>
          <p>以下系列与参数来自公司介绍材料。</p>
        </div>
        <div class="grid-2">
          <article class="card">
            <h3>高压电动压缩机控制器</h3>
            <p>高压大功率无感 PMSM 电机控制，适用于电动汽车电动压缩机等应用。额定工作电压 <span data-hv-voltage>{HV_VOLTAGE}</span>。</p>
          </article>
          <article class="card">
            <h3>低压电动泵 / BLDC 控制器</h3>
            <p>适用于低压大功率无感 BLDC 电机，可同时驱动 2 个无感 BLDC 电机。额定工作电压 24V（18~26V）。</p>
          </article>
          <article class="card">
            <h3>低压小功率无感 PMSM 控制器</h3>
            <p>用于低压小功率无感 PMSM 电机控制。额定工作电压 12V（9~16V），最高工作电流 10A。</p>
          </article>
          <article class="card">
            <h3>低压中功率有感 PMSM 控制器</h3>
            <p>用于有感 PMSM 电机控制，具备弱磁能力。额定工作电压 12V（9~16V）与 24V（18~26V）。</p>
          </article>
        </div>
      </div>
    </section>"""
        return layout(
            lang,
            "index.html",
            COPY[lang]["home_title"],
            COPY[lang]["home_desc"],
            body,
        )

    body = f"""    <section class="hero">
      <div class="wrap hero-grid">
        <div>
          <p class="eyebrow">Nanjing · Yuhuatai</p>
          <h1>Motor controllers and automotive software</h1>
          <p class="lead">Founded in 2020 in Nanjing, LOSTECH supplies controllers for e-compressors, e-pumps and PMSM / BLDC motors, and provides custom software development plus AUTOSAR basic software / MCAL development.</p>
          <div class="btn-row">
            <a class="btn btn-primary" href="products.html">View products</a>
            <a class="btn btn-secondary" href="contact.html">Contact us</a>
          </div>
        </div>
        <div class="hero-logo">
          <img src="../assets/img/logo-light.svg" width="280" height="280" alt="LOSTECH logo">
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="stats">
          <div class="stat"><strong>2020</strong><span>Year founded</span></div>
          <div class="stat"><strong>~30</strong><span>Team members</span></div>
          <div class="stat"><strong>20</strong><span>Software engineers</span></div>
          <div class="stat"><strong>2</strong><span>Hardware engineers</span></div>
        </div>
      </div>
    </section>
    <section class="section section-alt">
      <div class="wrap">
        <div class="section-head">
          <h2>What we do</h2>
          <p>Motor drive products and automotive software engineering.</p>
        </div>
        <div class="grid-2">
          <article class="card">
            <p class="kicker">Motor controllers</p>
            <h3>E-compressor and e-pump controllers</h3>
            <p>The product line covers high-voltage e-compressor controllers and low-voltage controllers for e-pumps, PMSM and BLDC motors. Interfaces include PWM, LIN, CAN and RS485, with over-current and over-voltage diagnostics, calibration and OTA.</p>
            <p><a href="products.html">See models and parameters</a></p>
          </article>
          <article class="card">
            <p class="kicker">Software services</p>
            <h3>Custom development and basic software</h3>
            <p>Custom software development and AUTOSAR basic software / MCAL development. Project cases are described by application, including diagnostics and bootloader work, and MCU MCAL packages.</p>
            <p><a href="software.html">Software services</a></p>
          </article>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <h2>Product families</h2>
          <p>Series and parameters below follow the company brochure.</p>
        </div>
        <div class="grid-2">
          <article class="card">
            <h3>High-voltage e-compressor controller</h3>
            <p>High-voltage, high-power sensorless PMSM control, used for applications such as EV e-compressors. Rated voltage <span data-hv-voltage>{HV_VOLTAGE}</span>.</p>
          </article>
          <article class="card">
            <h3>Low-voltage e-pump / BLDC controller</h3>
            <p>For low-voltage, high-power sensorless BLDC motors. One inverter can drive two sensorless BLDC motors. Rated voltage 24V (18–26V).</p>
          </article>
          <article class="card">
            <h3>Low-voltage low-power sensorless PMSM controller</h3>
            <p>For low-voltage, low-power sensorless PMSM motors. Rated voltage 12V (9–16V), maximum current 10A.</p>
          </article>
          <article class="card">
            <h3>Low-voltage mid-power sensored PMSM controller</h3>
            <p>For PMSM control with sensors, including field-weakening capability. Rated voltage 12V (9–16V) and 24V (18–26V).</p>
          </article>
        </div>
      </div>
    </section>"""
    return layout(lang, "index.html", COPY[lang]["home_title"], COPY[lang]["home_desc"], body)


def about(lang: str) -> str:
    if lang == "zh":
        title = "公司介绍｜致佑源 LOSTECH"
        desc = "南京致佑源科技有限公司位于南京市雨花台，成立于 2020 年，团队约 30 人。"
        body = """    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">公司介绍</p>
        <h1>南京致佑源科技有限公司</h1>
        <p>公司位于六朝古都南京市雨花台，成立于 2020 年。品牌中文名致佑源，英文名 LOSTECH。</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap grid-2">
        <div class="prose">
          <h2>基本信息</h2>
          <p>南京致佑源科技有限公司主要从事电机控制器产品与软件技术服务。电机控制器覆盖电动压缩机控制器与电动泵控制器；软件服务包括软件定制开发与 AUTOSAR 基础软件开发。</p>
          <p>公司现有约 30 人，其中软件人员 20 位，硬件人员 2 位。开发人员均为本科以上学历。</p>
        </div>
        <div class="stats" style="grid-template-columns:1fr 1fr;">
          <div class="stat"><strong>2020</strong><span>成立年份</span></div>
          <div class="stat"><strong>南京雨花台</strong><span>公司所在地</span></div>
          <div class="stat"><strong>约 30</strong><span>团队人数</span></div>
          <div class="stat"><strong>20 / 2</strong><span>软件人员 / 硬件人员</span></div>
        </div>
      </div>
    </section>
    <section class="section section-alt">
      <div class="wrap">
        <div class="section-head">
          <h2>组织设置</h2>
          <p>公司介绍材料中的部门设置如下。</p>
        </div>
        <div class="org">
          <div><strong>总经理</strong>段正宇</div>
          <div><strong>电机开发部</strong>电机控制器开发</div>
          <div><strong>软件服务部</strong>软件开发</div>
          <div><strong>管理部</strong>综合管理</div>
          <div><strong>采购部</strong>采购</div>
          <div><strong>运营部</strong>运营</div>
          <div><strong>质保部</strong>质量保证</div>
        </div>
      </div>
    </section>"""
        return layout(lang, "about.html", title, desc, body)

    title = "Company | LOSTECH"
    desc = "Nanjing LOSTECH Technology Co., Ltd. is based in Yuhuatai, Nanjing, and was founded in 2020."
    body = """    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Company</p>
        <h1>Nanjing LOSTECH Technology Co., Ltd.</h1>
        <p>The company is located in Yuhuatai, Nanjing, and was founded in 2020. The Chinese brand name is 致佑源; the English brand name is LOSTECH.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap grid-2">
        <div class="prose">
          <h2>Overview</h2>
          <p>Nanjing LOSTECH Technology Co., Ltd. works on motor controller products and software services. Motor controllers cover e-compressor controllers and e-pump controllers. Software services include custom software development and AUTOSAR basic software development.</p>
          <p>The team has about 30 people, including 20 software engineers and 2 hardware engineers. Development staff hold a bachelor’s degree or above.</p>
        </div>
        <div class="stats" style="grid-template-columns:1fr 1fr;">
          <div class="stat"><strong>2020</strong><span>Founded</span></div>
          <div class="stat"><strong>Nanjing</strong><span>Yuhuatai District</span></div>
          <div class="stat"><strong>~30</strong><span>Team members</span></div>
          <div class="stat"><strong>20 / 2</strong><span>Software / hardware engineers</span></div>
        </div>
      </div>
    </section>
    <section class="section section-alt">
      <div class="wrap">
        <div class="section-head">
          <h2>Organization</h2>
          <p>Departments listed in the company brochure.</p>
        </div>
        <div class="org">
          <div><strong>General manager</strong>Duan Zhengyu</div>
          <div><strong>Motor inverter</strong>Controller development</div>
          <div><strong>Software</strong>Software development</div>
          <div><strong>Management</strong>Administration</div>
          <div><strong>Purchase</strong>Procurement</div>
          <div><strong>Factory / operations</strong>Operations</div>
          <div><strong>Quality</strong>Quality assurance</div>
        </div>
      </div>
    </section>"""
    return layout(lang, "about.html", title, desc, body)


def products(lang: str) -> str:
    if lang == "zh":
        title = "产品｜致佑源 LOSTECH 电机控制器"
        desc = "致佑源电机控制器型号与参数，覆盖电动压缩机、电动泵、PMSM 与 BLDC 应用。"
        body = f"""    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">产品</p>
        <h1>电机控制器</h1>
        <p>产品包括电动压缩机控制器与电动泵控制器，面向 PMSM / BLDC 电机。下表参数摘自公司介绍材料。高压压缩机控制器额定工作电压按材料写作 <span data-hv-voltage>{HV_VOLTAGE}</span>。</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <article class="product-block">
          <h2>电动泵 / 低压大功率无感 BLDC</h2>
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
                  <td data-label="参数">额定工作电压：24V（18~26V）<br>最高工作电流：40A<br>工作温度：-40 ~ 85℃<br>控制接口：PWM、Modbus（RS485，CAN）<br>诊断功能：过流、过压等<br>其他功能：标定、在线更新 OTA</td>
                </tr>
              </tbody>
            </table>
          </div>
          <ul class="legend">
            <li>型号说明：s = 0 无感；c = 1 PWM，2 RS485，3 CAN。</li>
          </ul>
        </article>

        <article class="product-block">
          <h2>低压小功率无感 PMSM</h2>
          <p>用于低压小功率无感 PMSM 电机控制。</p>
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
              </tbody>
            </table>
          </div>
          <ul class="legend">
            <li>型号说明：s = 0 无感；c = 1 PWM，3 CAN。</li>
          </ul>
        </article>

        <article class="product-block">
          <h2>低压中功率有感 PMSM</h2>
          <p>用于有感 PMSM 电机控制，具备弱磁能力。</p>
          <div class="table-wrap">
            <table>
              <thead>
                <tr><th>型号</th><th>特点</th><th>参数</th></tr>
              </thead>
              <tbody>
                <tr>
                  <td class="model" data-label="型号">Z33_12301Psc<br>Z33_24301Psc</td>
                  <td data-label="特点">低压中功率有感 PMSM 电机；弱磁能力。</td>
                  <td data-label="参数">额定工作电压：12V（9~16V）、24V（18~26V）<br>最高工作电流：30A<br>工作温度：-40 ~ 85℃<br>控制接口：PWM、Modbus（RS485，CAN）<br>诊断功能：过流、过压等<br>其他功能：标定、在线更新 OTA</td>
                </tr>
              </tbody>
            </table>
          </div>
          <ul class="legend">
            <li>型号说明：s = 1 MR，2 霍尔；c = 1 PWM，3 CAN。</li>
          </ul>
        </article>

        <article class="product-block">
          <h2>电动压缩机 / 高压大功率无感 PMSM</h2>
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
                  <td data-label="参数">额定工作电压：<span data-hv-voltage>{HV_VOLTAGE}</span><br>最高工作电流：20A，10A<br>工作温度：-40 ~ 105℃<br>控制接口：PWM、LIN、CAN<br>诊断功能：过流、过压等<br>其他功能：标定、在线更新 OTA</td>
                </tr>
              </tbody>
            </table>
          </div>
          <ul class="legend">
            <li>型号说明：s = 0 无感；c = 1 PWM，3 CAN，4 LIN。</li>
          </ul>
        </article>
      </div>
    </section>"""
        return layout(lang, "products.html", title, desc, body)

    title = "Products | LOSTECH motor controllers"
    desc = "LOSTECH motor controller models and parameters for e-compressors, e-pumps, PMSM and BLDC applications."
    body = f"""    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Products</p>
        <h1>Motor controllers</h1>
        <p>The line includes e-compressor controllers and e-pump controllers for PMSM / BLDC motors. Parameters below follow the company brochure. High-voltage compressor controller rated voltage is written as <span data-hv-voltage>{HV_VOLTAGE}</span>.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <article class="product-block">
          <h2>E-pump / low-voltage high-power sensorless BLDC</h2>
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
                  <td data-label="Parameters">Rated voltage: 24V (18–26V)<br>Maximum current: 40A<br>Temperature: -40 ~ 85℃<br>Communication: PWM, Modbus (RS485, CAN)<br>Diagnostics: over current, over voltage, etc.<br>Additional: calibration, OTA</td>
                </tr>
              </tbody>
            </table>
          </div>
          <ul class="legend">
            <li>Model code: s = 0 sensorless; c = 1 PWM, 2 RS485, 3 CAN.</li>
          </ul>
        </article>

        <article class="product-block">
          <h2>Low-voltage low-power sensorless PMSM</h2>
          <p>Used for sensorless PMSM motor control.</p>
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
              </tbody>
            </table>
          </div>
          <ul class="legend">
            <li>Model code: s = 0 sensorless; c = 1 PWM, 3 CAN.</li>
          </ul>
        </article>

        <article class="product-block">
          <h2>Low-voltage mid-power sensored PMSM</h2>
          <p>Used for PMSM motor control with sensors, including field-weakening capability.</p>
          <div class="table-wrap">
            <table>
              <thead>
                <tr><th>Model</th><th>Usage</th><th>Parameters</th></tr>
              </thead>
              <tbody>
                <tr>
                  <td class="model" data-label="Model">Z33_12301Psc<br>Z33_24301Psc</td>
                  <td data-label="Usage">Low-voltage mid-power sensored PMSM; field weakening.</td>
                  <td data-label="Parameters">Rated voltage: 12V (9–16V), 24V (18–26V)<br>Maximum current: 30A<br>Temperature: -40 ~ 85℃<br>Communication: PWM, Modbus (RS485, CAN)<br>Diagnostics: over current, over voltage, etc.<br>Additional: calibration, OTA</td>
                </tr>
              </tbody>
            </table>
          </div>
          <ul class="legend">
            <li>Model code: s = 1 MR, 2 Hall; c = 1 PWM, 3 CAN.</li>
          </ul>
        </article>

        <article class="product-block">
          <h2>E-compressor / high-voltage high-power sensorless PMSM</h2>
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
                  <td data-label="Parameters">Rated voltage: <span data-hv-voltage>{HV_VOLTAGE}</span><br>Maximum current: 20A, 10A<br>Temperature: -40 ~ 105℃<br>Communication: PWM, LIN, CAN<br>Diagnostics: over current, over voltage, etc.<br>Additional: calibration, OTA</td>
                </tr>
              </tbody>
            </table>
          </div>
          <ul class="legend">
            <li>Model code: s = 0 sensorless; c = 1 PWM, 3 CAN, 4 LIN.</li>
          </ul>
        </article>
      </div>
    </section>"""
    return layout(lang, "products.html", title, desc, body)


def software(lang: str) -> str:
    if lang == "zh":
        title = "软件服务｜致佑源 LOSTECH"
        desc = "致佑源提供软件定制开发与 AUTOSAR 基础软件 / MCAL 开发，案例按应用描述。"
        body = """    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">软件服务</p>
        <h1>定制开发与 AUTOSAR 基础软件</h1>
        <p>软件服务包括软件定制开发与 AUTOSAR 基础软件开发。以下案例按应用描述。</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <h2>软件定制开发</h2>
          <p>围绕汽车电子控制器，提供诊断与 Bootloader 等模块开发。</p>
        </div>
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
      </div>
    </section>
    <section class="section section-alt">
      <div class="wrap">
        <div class="section-head">
          <h2>AUTOSAR 基础软件 / MCAL</h2>
          <p>芯片基础软件开发，按控制器应用描述。</p>
        </div>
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
        return layout(lang, "software.html", title, desc, body)

    title = "Software | LOSTECH"
    desc = "LOSTECH provides custom software development and AUTOSAR basic software / MCAL development. Cases are described by application."
    body = """    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Software services</p>
        <h1>Custom development and AUTOSAR basic software</h1>
        <p>Software services include custom software development and AUTOSAR basic software development. Cases below are described by application.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <h2>Custom software development</h2>
          <p>Diagnostics and bootloader modules for automotive controllers.</p>
        </div>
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
      </div>
    </section>
    <section class="section section-alt">
      <div class="wrap">
        <div class="section-head">
          <h2>AUTOSAR basic software / MCAL</h2>
          <p>MCU basic software packages, described by controller application.</p>
        </div>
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
    return layout(lang, "software.html", title, desc, body)


def contact(lang: str) -> str:
    t = COPY[lang]
    if lang == "zh":
        title = "联系我们｜致佑源 LOSTECH"
        desc = "通过地址与邮箱联系南京致佑源科技有限公司。"
        body = f"""    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">联系我们</p>
        <h1>地址与邮箱</h1>
        <p>欢迎通过公司地址或邮箱与我们联系。</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap contact-grid">
        <article class="contact-card">
          <h2>联系方式</h2>
          <dl>
            <dt>公司</dt>
            <dd>南京致佑源科技有限公司</dd>
            <dt>地址</dt>
            <dd>{t["address"]}</dd>
            <dt>邮箱</dt>
            <dd><a href="mailto:{t["email"]}">{t["email"]}</a></dd>
            <dt>联系人</dt>
            <dd>{t["person"]}</dd>
            <dt>电话</dt>
            <dd><a href="tel:{t["phone"]}">{t["phone"]}</a></dd>
          </dl>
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
    desc = "Contact Nanjing LOSTECH Technology Co., Ltd. by address or email."
    body = f"""    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">Contact</p>
        <h1>Address and email</h1>
        <p>Please reach us by company address or email.</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap contact-grid">
        <article class="contact-card">
          <h2>Details</h2>
          <dl>
            <dt>Company</dt>
            <dd>Nanjing LOSTECH Technology Co., Ltd.</dd>
            <dt>Address</dt>
            <dd>{t["address"]}</dd>
            <dt>Email</dt>
            <dd><a href="mailto:{t["email"]}">{t["email"]}</a></dd>
            <dt>Contact</dt>
            <dd>{t["person"]}</dd>
            <dt>Phone</dt>
            <dd><a href="tel:{t["phone"]}">{t["phone"]}</a></dd>
          </dl>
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
        body = """    <section class="page-hero">
      <div class="wrap">
        <h1>页面不存在</h1>
        <p>请返回首页，或通过导航查看产品与联系方式。</p>
        <div class="btn-row"><a class="btn btn-primary" href="index.html">返回首页</a></div>
      </div>
    </section>"""
        return layout(lang, "index.html", "页面不存在｜致佑源 LOSTECH", "页面不存在", body)
    body = """    <section class="page-hero">
      <div class="wrap">
        <h1>Page not found</h1>
        <p>Return to the home page, or use the navigation to view products and contact details.</p>
        <div class="btn-row"><a class="btn btn-primary" href="index.html">Back to home</a></div>
      </div>
    </section>"""
    return layout(lang, "index.html", "Page not found | LOSTECH", "Page not found", body)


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
    ]:
        src = ASSET_SRC / "img" / name
        if src.exists():
            shutil.copy2(src, dest_img / name)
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
        "software.html": software,
        "contact.html": contact,
        "404.html": not_found,
    }
    for lang, folder in (("zh", SITE), ("en", SITE / "en")):
        for filename, builder in pages.items():
            write(folder / filename, builder(lang))
    write(
        SITE / "robots.txt",
        "User-agent: *\nAllow: /\n",
    )
    print(f"Built static site in {SITE}")


if __name__ == "__main__":
    main()
