"""홍익탐정 홈페이지 공통 틀 — head / header / footer / 페이지 조립."""

SITE = "https://detec24.kr"
BRAND = "탐정법인 홍익"
LEGAL = {
    "name": "주식회사 탐정법인홍익",
    "ceo": "최재경",
    "bizno": "561-86-02701",
    "addr": "서울특별시 서초구 강남대로 359 대우도씨에빛2, 519호",
    "privacy": "김민호",
}


def head(p, title, desc, canonical, keywords, jsonld, og_type="website", extra_head="", robots="index,follow,max-image-preview:large"):
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{keywords}">
<meta name="author" content="주식회사 탐정법인홍익">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="홍익탐정 | 탐정법인 홍익">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/assets/img/logo-navy-2x.png">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="{p}assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{p}assets/img/apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" title="홍익탐정 블로그" href="{SITE}/feed.xml">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="{p}assets/css/style.css?v=20270102a">
{extra_head}{jsonld}
</head>"""


NAVS = [
    ("services", "5대 서비스", "/#services"),
    ("team", "인력·고객", "/#team"),
    ("tscm", "TSCM 기준·FAQ", "/#tscm"),
    ("blog", "블로그", "/blog/"),
]


def header(p, active=""):
    def href(u):
        if u.startswith("/#"):
            return p + u[1:]
        return p + u[1:]

    items = []
    for key, label, url in NAVS:
        cls = ' class="active"' if key == active else ""
        items.append(f'<a href="{href(url)}"{cls}>{label}</a>')
    nav = "\n        ".join(items)
    mob = []
    for key, label, url in NAVS:
        mob.append(f'<li><a href="{href(url)}">{label}</a></li>')
    mob.append(f'<li><a href="{p}#consult" class="mob-cta" style="border:0;padding:0"><span class="btn btn-primary" style="width:100%;margin-top:16px">상담신청</span></a></li>')
    mobile = "\n        ".join(mob)

    return f"""<a class="skip" href="#main">본문으로 바로가기</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{p}" aria-label="홍익탐정 홈으로">
      <img src="{p}assets/img/logo-navy-2x.png" alt="탐정법인 홍익 로고" width="74" height="44">
      <span class="brand-text"><b>탐정법인 홍익</b><span>TSCM · Forensics</span></span>
    </a>
    <nav class="nav" aria-label="주요 메뉴">
        {nav}
    </nav>
    <div class="header-cta"><a class="btn btn-primary btn-header" href="{p}#consult">상담신청</a></div>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="메뉴 열기"><span></span></button>
  </div>
  <nav class="mobile-nav" id="mobile-nav" aria-label="모바일 메뉴">
      <ul>
        {mobile}
      </ul>
  </nav>
</header>"""


def footer(p):
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-top">
      <div class="footer-brand">
        <img src="{p}assets/img/logo-navy-2x.png" alt="탐정법인 홍익" width="68" height="40">
        <p>도청·감청·몰래카메라 탐지(TSCM), 디지털 포렌식·복구, 가상자산 추적·회수, 기업 리스크 예방관리, 배우자 부정행위 사실조사·증거수집. 확인한 사실을 사용 장비와 측정 시간까지 담은 보고서로 정리합니다.</p>
      </div>
      <div class="footer-col">
        <h4>서비스</h4>
        <ul>
          <li><a href="{p}#service-forensic">디지털 포렌식·복구</a></li>
          <li><a href="{p}#service-tscm">TSCM 도청·몰카 탐지</a></li>
          <li><a href="{p}#service-crypto">가상자산 추적·회수</a></li>
          <li><a href="{p}#service-corporate">기업 리스크 예방관리</a></li>
          <li><a href="{p}#service-factfinding">배우자 부정행위 사실조사·증거수집</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>안내</h4>
        <ul>
          <li><a href="{p}#tscm">TSCM 비용·보고서</a></li>
          <li><a href="{p}blog/">블로그</a></li>
          <li><a href="{p}#consult">상담신청</a></li>
          <li><a href="{p}privacy/">개인정보처리방침</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-legal">
      <span><b>상호</b> {LEGAL['name']}</span>
      <span><b>대표자</b> {LEGAL['ceo']}</span>
      <span><b>사업자번호</b> {LEGAL['bizno']}</span>
      <span><b>주소</b> {LEGAL['addr']}</span>
      <span><b>정보책임자</b> {LEGAL['privacy']}</span>
    </div>
    <div class="footer-bottom">
      <span>© 2026 {LEGAL['name']}. All rights reserved.</span>
      <span>본 사이트의 상담은 홈페이지 상담신청 폼으로만 접수됩니다.</span>
    </div>
  </div>
</footer>
<a class="sticky-cta" href="{p}#consult"><span class="btn btn-primary">상담신청 — 이메일만 · 비밀 보장</span></a>
<script src="{p}assets/js/intake.js?v=20261219a" defer></script>
<script src="{p}assets/js/main.js?v=20270102a" defer></script>"""


def organization_jsonld():
    return f"""{{
  "@context": "https://schema.org",
  "@type": "Organization",
  "@id": "{SITE}/#organization",
  "name": "{LEGAL['name']}",
  "alternateName": "홍익탐정",
  "url": "{SITE}/",
  "logo": "{SITE}/assets/img/logo-navy-2x.png",
  "description": "도청·감청·몰래카메라 탐지(TSCM), 디지털 포렌식·복구, 가상자산 추적·회수, 기업 리스크 예방관리, 배우자 부정행위 사실조사·증거수집을 수행하는 탐정법인.",
  "taxID": "{LEGAL['bizno']}",
  "address": {{
    "@type": "PostalAddress",
    "streetAddress": "강남대로 359, 519호 (서초동, 대우도씨에빛2)",
    "addressLocality": "서초구",
    "addressRegion": "서울특별시",
    "addressCountry": "KR"
  }},
  "areaServed": {{"@type": "Country", "name": "대한민국"}}
}}"""


def page(p, *, title, desc, path, keywords, body, jsonld="", active="", og_type="website", extra_head="", robots="index,follow,max-image-preview:large"):
    canonical = SITE + path
    return (
        head(p, title, desc, canonical, keywords, jsonld, og_type=og_type, extra_head=extra_head, robots=robots)
        + "\n<body>\n"
        + header(p, active)
        + '\n<main id="main">\n'
        + body
        + "\n</main>\n"
        + footer(p)
        + "\n</body>\n</html>\n"
    )
