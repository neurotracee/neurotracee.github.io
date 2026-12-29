#!/usr/bin/env python3
"""一次性脚本：根枢纽页补上第三个项目（冠心病×心梗科普图），并同步 sitemap 索引与 robots。"""
import pathlib
import sys

HUB = "https://neurotracee.github.io/heart-health-public/"


def rep(text: str, old: str, new: str, tag: str) -> str:
    if text.count(old) != 1:
        sys.exit("anchor fail [%s]: count=%d" % (tag, text.count(old)))
    return text.replace(old, new)


def patch_index() -> None:
    p = pathlib.Path("index.html")
    d = p.read_text(encoding="utf-8")

    d = rep(d,
            "<title>neurotracee 开源工具 · PDF 隐私打码工具与自动滑屏器</title>",
            "<title>neurotracee 开源工具 · PDF 隐私打码、自动滑屏器与心血管科普图</title>",
            "title")

    d = rep(d,
            'content="neurotracee 的两个免费开源工具：本地离线运行的 PDF 隐私打码工具，以及面向 Android 的自动滑屏器 AutoSwipe。全部本地处理，不联网、不上传文件。"',
            'content="neurotracee 的三个免费开源作品：本地离线运行的 PDF 隐私打码工具、面向 Android 的自动滑屏器 AutoSwipe，以及用会动血管图讲清冠心病与心梗的公益科普页。工具全部本地处理，不联网、不上传文件。"',
            "description")

    d = rep(d,
            'content="本地离线的 PDF 隐私打码工具，与面向 Android 的自动滑屏器 AutoSwipe。免费开源，不联网、不上传文件。"',
            'content="本地离线的 PDF 隐私打码工具、Android 自动滑屏器 AutoSwipe，以及一份用会动血管图讲清冠心病与心梗的公益科普页。免费开源，不联网、不上传文件。"',
            "og:description")

    d = rep(d,
            '<p class="lead">两个本地优先的小工具。不联网、不上传文件、免费开源。</p>',
            '<p class="lead">两个本地优先的小工具，加一份会动的心血管科普图。不联网、不上传文件、免费开源。</p>',
            "lead")

    card = '''    <article class="card">
      <div class="ico" aria-hidden="true">
        <svg viewBox="0 0 24 24"><path d="M12 21s-7.4-4.9-7.4-10.1A4.4 4.4 0 0 1 12 7.3a4.4 4.4 0 0 1 7.4 3.6C19.4 16.1 12 21 12 21z"/><path d="M6.6 12.4h2.9l1.4-2.6 1.9 5 1.4-2.4h2.9"/></svg>
      </div>
      <h2>冠心病 × 心梗 科普图</h2>
      <p>用会动的血管图讲清楚：冠心病怎么慢慢把血管挤窄，心梗怎么突然把血管堵死，以及症状、急救和放支架是怎么回事。写给患者和家属的公益科普。</p>
      <p class="meta">纯静态页面 · 手机可读 · 免费无广告</p>
      <div class="actions">
        <a class="btn" href="%s">打开科普图</a>
      </div>
    </article>
  </section>''' % HUB
    d = rep(d, "  </section>", card, "third card")

    d = rep(d,
            '"description": "两个本地优先的开源工具：PDF 隐私打码工具与自动滑屏器 AutoSwipe。"',
            '"description": "三个免费开源作品：PDF 隐私打码工具、自动滑屏器 AutoSwipe，以及冠心病与心梗公益科普图。"',
            "jsonld description")

    old_tail = '''      "url": "https://neurotracee.github.io/auto-swipe/"
    }
  ]'''
    new_tail = '''      "url": "https://neurotracee.github.io/auto-swipe/"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "冠心病 × 心梗 科普图",
      "url": "%s"
    }
  ]''' % HUB
    d = rep(d, old_tail, new_tail, "jsonld item3")

    p.write_text(d, encoding="utf-8")
    print("index.html ok, bytes", len(d))


def patch_sitemap() -> None:
    p = pathlib.Path("sitemap.xml")
    d = p.read_text(encoding="utf-8")

    d = rep(d, "两个子站点各自维护自己的 urlset 站点地图", "三个子站点各自维护自己的 urlset 站点地图", "sitemap comment")

    block = '''  <sitemap>
    <loc>https://neurotracee.github.io/heart-health-public/sitemap.xml</loc>
    <lastmod>2026-12-29</lastmod>
  </sitemap>
'''
    d = rep(d, "  <sitemap>\n    <loc>https://neurotracee.github.io/home-sitemap.xml</loc>", block + "  <sitemap>\n    <loc>https://neurotracee.github.io/home-sitemap.xml</loc>", "sitemap insert")

    d = rep(d,
            "    <loc>https://neurotracee.github.io/home-sitemap.xml</loc>\n    <lastmod>2026-12-02</lastmod>",
            "    <loc>https://neurotracee.github.io/home-sitemap.xml</loc>\n    <lastmod>2026-12-29</lastmod>",
            "sitemap home lastmod")

    p.write_text(d, encoding="utf-8")
    print("sitemap.xml ok, bytes", len(d))


def patch_home_sitemap() -> None:
    p = pathlib.Path("home-sitemap.xml")
    d = p.read_text(encoding="utf-8")
    d = rep(d, "<lastmod>2026-12-02</lastmod>", "<lastmod>2026-12-29</lastmod>", "home-sitemap lastmod")
    p.write_text(d, encoding="utf-8")
    print("home-sitemap.xml ok")


def patch_robots() -> None:
    p = pathlib.Path("robots.txt")
    d = p.read_text(encoding="utf-8")

    d = rep(d,
            "两个子站点（/auto-swipe/、/pdf-privacy-masker/）的抓取规则由本文件统一声明。",
            "三个子站点（/auto-swipe/、/pdf-privacy-masker/、/heart-health-public/）的抓取规则由本文件统一声明。",
            "robots comment1")

    d = rep(d,
            "再分别列两个子站点地图",
            "再分别列三个子站点地图",
            "robots comment2")

    d = rep(d,
            "Sitemap: https://neurotracee.github.io/pdf-privacy-masker/sitemap.xml",
            "Sitemap: https://neurotracee.github.io/pdf-privacy-masker/sitemap.xml\nSitemap: https://neurotracee.github.io/heart-health-public/sitemap.xml",
            "robots sitemap line")

    p.write_text(d, encoding="utf-8")
    print("robots.txt ok")


def main() -> None:
    patch_index()
    patch_sitemap()
    patch_home_sitemap()
    patch_robots()


if __name__ == "__main__":
    main()
