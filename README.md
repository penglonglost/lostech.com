# 致佑源 / LOSTECH 官网

南京致佑源科技有限公司公开网站。静态 HTML / CSS / JS，无服务器与数据库，可托管于 Cloudflare Pages 或 GitHub Pages。

## 输出目录

- **发布目录（output directory）：`site/`**
- 站点已生成在 `site/` 中，托管时直接发布该目录即可，无需安装依赖。
- 如修改 `scripts/build.py` 中的文案或结构，在仓库根目录执行：

```bash
python3 scripts/build.py
```

构建结果仍写入 `site/`。

## 本地预览

```bash
python3 -m http.server 8080 --directory site
```

浏览器打开 `http://127.0.0.1:8080/`（中文）或 `http://127.0.0.1:8080/en/`（英文）。

## Cloudflare Pages

- Framework preset: None
- Build command: 留空，或 `python3 scripts/build.py`
- Build output directory: `site`

## GitHub Pages

将 Pages 的发布来源设为 `site/` 目录。若使用 GitHub Actions，上传 `site/` 作为静态产物。

也可在本地预览后，把 `site/` 作为唯一对外目录。

## 页面

| 中文 | English |
| --- | --- |
| `/index.html` 首页 | `/en/index.html` |
| `/about.html` 关于我们 / 公司简介 | `/en/about.html` |
| `/products.html` 产品（含软件服务） | `/en/products.html` |
| `/contact.html` 联系我们 | `/en/contact.html` |

主语言为中文。页眉可切换中英文。`/software.html` 与 `/en/software.html` 会跳转到产品页的软件服务区块。

本稿为内部审阅草稿。

## 企业文化（当前隐藏）

企业文化页面源码仍保留在 `scripts/build.py` 的 `culture()` 与 `culture_teaser()` 中，当前不发布到 `site/`。直接打开 `/culture.html` 或 `/en/culture.html` 会跳转到对应语言首页。

恢复发布只需一步：把 `scripts/build.py` 里的 `PUBLISH_CULTURE = False` 改为 `PUBLISH_CULTURE = True`，然后执行 `python3 scripts/build.py`。导航、首页入口和中英文文化页会一起恢复。

企业文化页的使命、愿景、核心价值观目前为「待公司提供」占位，不是正式对外口径。

待确认标记（内部审阅用）：
- 高压型号与 `20A / 10A` 的对应关系标注「待确认」。
- 联系人电话与邮箱作为联系渠道标注「待确认」，明细仍保留。

## 高压压缩机控制器电压口径

已确认额定工作电压为中文 `350V-900V`、英文 `350V–900V`。页面默认文字与 `site/js/config.js` 使用同一写法。`Z28_24402Bsc` 不再列出最高工作电流。

## 首页素材

首页轮播、卡片、视频封面位于 `assets/img/`，视频位于 `assets/video/`，构建时复制到 `site/assets/`。

- 横版轮播：`hero-01-company.jpg`、`hero-02-hv.jpg`、`hero-03-lv.jpg`、`hero-04-software.jpg`（1920×900）
- 手机竖版轮播：`hero-01-company-m.jpg`、`hero-02-hv-m.jpg`、`hero-03-lv-m.jpg`、`hero-04-software-m.jpg`（1080×1440）。窄屏通过 `<picture>` 使用这些竖版图。
- 产品卡片：`card-hv.jpg`、`card-lv.jpg`、`card-software.jpg`（1200×800）
- 视频与封面：`video-hv.mp4` / `video-hv-poster.png`，`video-lv.mp4` / `video-lv-poster.png`，`video-motor.mp4` / `video-motor-poster.png`

标题和按钮仍由网页叠加。点击封面后播放，视频不会自动播放。

营销制作说明见 `docs/homepage-asset-brief.md`，该文件不进入 `site/`。

## 品牌

浅色背景使用浅色主标 `site/assets/img/logo-light.svg`。浅底强调色为 `#0284C7`，主色为 `#0F172A`。字体为 Noto Sans CJK SC，并回退到 PingFang SC / Microsoft YaHei。标志文件按定稿原样使用，未改图形。
