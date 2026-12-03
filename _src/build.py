"""홍익탐정 정적 사이트 빌드.

site/_src 안의 모듈로 site/ 아래 HTML·sitemap·robots를 만든다.
실행: cd site/_src && python3 build.py
"""

import json
from pathlib import Path

import blog
import blog2
import framework
import home
from framework import LEGAL, SITE, page

OUT = Path(__file__).resolve().parent.parent
TODAY = "2026-12-03"
PAGES = []


def ld(obj):
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=2) + "\n</script>"


def write(rel, html):
    path = OUT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")
    PAGES.append(rel)


# ---------------------------------------------------------------- 홈
home_ld = {
    "@context": "https://schema.org",
    "@graph": [
        json.loads(framework.organization_jsonld()),
        {
            "@type": "WebSite",
            "@id": f"{SITE}/#website",
            "url": f"{SITE}/",
            "name": "홍익탐정 | 탐정법인 홍익",
            "inLanguage": "ko-KR",
            "publisher": {"@id": f"{SITE}/#organization"},
        },
        *[
            {
                "@type": "Service",
                "name": name,
                "serviceType": name,
                "description": desc,
                "provider": {"@id": f"{SITE}/#organization"},
                "areaServed": {"@type": "Country", "name": "대한민국"},
                "url": f"{SITE}/#{anchor}",
            }
            for name, desc, anchor in [
                (
                    "디지털 포렌식·복구",
                    "휴대폰·PC·노트북의 삭제·손상 데이터 복구와 디지털 증거 분석. 기업과 개인 의뢰.",
                    "service-forensic",
                ),
                (
                    "TSCM 도청·감청·몰래카메라 탐지",
                    "주파수 측정과 물리 점검으로 도청·감청·몰래카메라를 탐지하고, 사용 장비·측정 시간·점검 항목을 담은 정밀 보고서를 제출합니다. 오피스텔 20평 1회 약 200만 원, 기업은 평당 견적.",
                    "service-tscm",
                ),
                (
                    "가상자산 추적·회수",
                    "지갑·트랜잭션 분석으로 자산의 잔존·유출을 판별하고, 법적 문제가 없으면 회수를 진행합니다. 착수금과 성공보수(회수 금액의 약 20%) 구조.",
                    "service-crypto",
                ),
                (
                    "기업 리스크 예방관리",
                    "횡령·배임, 주주 갈등, 산업기밀 유출에 대한 내부 조사와 예방 점검. 전문 파트너 제휴 대응.",
                    "service-corporate",
                ),
            ]
        ],
        {
            "@type": "FAQPage",
            "@id": f"{SITE}/#faq",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a},
                }
                for q, a in home.FAQ_PAIRS
            ],
        },
    ],
}

home_body = home.HOME_BODY.replace("{P}", "").replace("{{P}}", "")
write(
    "index.html",
    page(
        "",
        title="홍익탐정 | 도청·몰카 탐지(TSCM)·디지털 포렌식·가상자산 추적 — 탐정법인 홍익",
        desc="도청·감청·몰래카메라 탐지(TSCM)와 디지털 포렌식·복구, 가상자산 추적·회수, 기업 리스크 예방관리. 사용 장비·측정 시간·체크리스트를 담은 정밀 보고서로 결과를 제출합니다. 오피스텔 20평 1회 약 200만 원, 기업은 평당 견적.",
        path="/",
        keywords="도청탐지, 감청탐지, 몰카탐지, TSCM, 디지털 포렌식, 데이터 복구, 가상자산 추적, 가상자산 회수, 기업 리스크, 탐정법인홍익, 홍익탐정",
        body=home_body,
        jsonld=ld(home_ld),
        active="",
    ),
)

# ---------------------------------------------------------------- 블로그 목록
write(
    "blog/index.html",
    page(
        "../",
        title="블로그 | 도청탐지·감청탐지·몰카탐지·가상자산 추적 기준 — 홍익탐정",
        desc="도청탐지·감청탐지·몰카탐지·가상자산 추적을 의뢰하기 전에 확인해야 할 기준. 점검 절차, 사용 장비, 비용 산정 방식, 보고서 구성, 법적 근거를 정리한 홍익탐정 블로그입니다.",
        path="/blog/",
        keywords="도청탐지, 감청탐지, 몰카탐지, TSCM 비용, 가상자산 추적, 디지털 포렌식, 탐정법인홍익",
        body=blog.blog_index_body("../"),
        active="blog",
        jsonld=ld(
            {
                "@context": "https://schema.org",
                "@type": "Blog",
                "@id": f"{SITE}/blog/#blog",
                "name": "홍익탐정 블로그",
                "url": f"{SITE}/blog/",
                "inLanguage": "ko-KR",
                "publisher": {"@id": f"{SITE}/#organization"},
                "blogPost": [
                    {
                        "@type": "BlogPosting",
                        "headline": p["title"],
                        "url": f"{SITE}/blog/{p['slug']}/",
                        "datePublished": p["date"],
                    }
                    for p in blog.POSTS
                ],
            }
        ),
    ),
)

# ---------------------------------------------------------------- 블로그 글
ARTICLES = [
    (blog.POSTS[0], blog.A1, blog.A1_FAQ, ["eavesdropping-detection", "hidden-camera-detection", "crypto-asset-tracing"],
     "도청탐지, TSCM 점검, 회의실 도청 점검, 도청탐지 비용, 정밀 보고서"),
    (blog.POSTS[1], blog.A2, blog.A2_FAQ, ["wiretap-detection", "hidden-camera-detection"],
     "감청탐지, 불법감청설비탐지업, 통신비밀보호법 제10조의3, 감청탐지 업체, TSCM 등록"),
    (blog.POSTS[2], blog2.A3, blog2.A3_FAQ, ["wiretap-detection", "eavesdropping-detection"],
     "몰카탐지, 몰래카메라 탐지, 숙박업소 몰카, 오피스텔 몰카 점검, 몰카탐지 체크리스트"),
    (blog.POSTS[3], blog2.A4, blog2.A4_FAQ, ["wiretap-detection", "hidden-camera-detection"],
     "가상자산 추적, 가상자산 회수, 업비트 거래내역 분석, 이혼 소송 가상자산, 성공보수"),
]
BY_SLUG = {p["slug"]: p for p in blog.POSTS}

for post, body, faqs, related_slugs, keywords in ARTICLES:
    related = [BY_SLUG[s] for s in related_slugs]
    article_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BlogPosting",
                "@id": f"{SITE}/blog/{post['slug']}/#article",
                "headline": post["title"],
                "description": post["desc"],
                "datePublished": post["date"],
                "dateModified": post["date"],
                "inLanguage": "ko-KR",
                "articleSection": post["tag"],
                "keywords": keywords,
                "mainEntityOfPage": f"{SITE}/blog/{post['slug']}/",
                "author": {"@id": f"{SITE}/#organization"},
                "publisher": {"@id": f"{SITE}/#organization"},
                "image": f"{SITE}/assets/img/logo-navy-2x.png",
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "홈", "item": f"{SITE}/"},
                    {"@type": "ListItem", "position": 2, "name": "블로그", "item": f"{SITE}/blog/"},
                    {"@type": "ListItem", "position": 3, "name": post["tag"], "item": f"{SITE}/blog/{post['slug']}/"},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in faqs
                ],
            },
        ],
    }
    write(
        f"blog/{post['slug']}/index.html",
        page(
            "../../",
            title=f"{post['title']} | 홍익탐정",
            desc=post["desc"],
            path=f"/blog/{post['slug']}/",
            keywords=keywords,
            body=blog.article_shell("../../", post, body, faqs, related),
            jsonld=ld(article_ld),
            active="blog",
            og_type="article",
        ),
    )

# ---------------------------------------------------------------- 개인정보처리방침
PRIVACY = f"""
<section class="page-hero">
  <div class="wrap">
    <div class="crumb"><a href="../">홈</a><span>›</span><span>개인정보처리방침</span></div>
    <h1>개인정보처리방침</h1>
    <p class="lead">주식회사 탐정법인홍익은 상담 접수를 위해 필요한 최소한의 개인정보만 수집합니다.</p>
    <div class="meta"><span class="tag">시행일 2026. 12. 03</span></div>
  </div>
</section>

<section class="sec-sm">
  <div class="wrap">
    <article class="prose">
      <h2>1. 수집하는 개인정보 항목</h2>
      <p>홈페이지 상담신청 폼을 통해 다음 항목을 수집합니다.</p>
      <ul>
        <li>필수 항목: 이름, 전화번호, 이메일</li>
        <li>자동 수집 항목: 접수 일시, 유입 경로(접수한 페이지 주소)</li>
      </ul>

      <h2>2. 수집·이용 목적</h2>
      <ul>
        <li>상담 신청 접수 확인 및 회신</li>
        <li>점검·분석 범위와 견적 안내</li>
        <li>상담 이력 관리</li>
      </ul>
      <p>위 목적 외로 이용하지 않으며, 마케팅·광고 목적의 발송에 사용하지 않습니다.</p>

      <h2>3. 보유 및 이용 기간</h2>
      <p>수집한 개인정보는 상담 목적이 달성되면 지체 없이 파기합니다. 다만 관계 법령에 따라 보존이 필요한 경우에는 해당 법령이 정한 기간 동안 보관합니다.</p>

      <h2>4. 처리 위탁 및 국외 이전</h2>
      <p>홈페이지 상담신청 폼은 폼 전송 대행 서비스(FormSubmit, formsubmit.co)를 통해 이메일로 전달됩니다. 해당 서비스는 입력값을 이메일로 전송하는 역할만 수행하며, 전송된 내용은 회사의 상담용 메일함으로 수신됩니다.</p>

      <h2>5. 개인정보의 파기</h2>
      <p>보유 기간이 지나거나 목적이 달성된 개인정보는 복구할 수 없는 방법으로 파기합니다. 전자적 파일은 삭제하고, 출력물이 있는 경우 분쇄합니다.</p>

      <h2>6. 정보주체의 권리</h2>
      <p>정보주체는 언제든지 자신의 개인정보에 대한 열람·정정·삭제·처리정지를 요청할 수 있습니다. 요청은 홈페이지 상담신청 폼으로 접수해 주시면 확인 후 처리합니다.</p>

      <h2>7. 개인정보 보호 책임자</h2>
      <ul>
        <li>성명: {LEGAL['privacy']}</li>
        <li>소속: {LEGAL['name']}</li>
        <li>문의: 홈페이지 상담신청 폼</li>
      </ul>

      <h2>8. 고지 의무</h2>
      <p>본 방침의 내용이 추가·삭제·수정되는 경우 시행 전에 홈페이지를 통해 고지합니다.</p>

      <hr>
      <p style="font-size:14px;color:var(--muted)">상호 {LEGAL['name']} · 대표자 {LEGAL['ceo']} · 사업자번호 {LEGAL['bizno']} · 주소 {LEGAL['addr']}</p>
    </article>
  </div>
</section>
"""

write(
    "privacy/index.html",
    page(
        "../",
        title="개인정보처리방침 | 홍익탐정",
        desc="주식회사 탐정법인홍익의 개인정보처리방침. 상담 접수를 위해 수집하는 항목과 이용 목적, 보유 기간, 정보주체의 권리를 안내합니다.",
        path="/privacy/",
        keywords="홍익탐정 개인정보처리방침",
        body=PRIVACY,
    ),
)

# ---------------------------------------------------------------- 접수 완료
THANKS = """
<section class="sec">
  <div class="wrap">
    <div class="thanks-card">
      <div class="badge"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg></div>
      <h1>상담 신청이 접수되었습니다</h1>
      <p>적어 주신 내용을 확인한 담당자가 전화로 연락드립니다. 남겨 주신 이메일로도 접수 확인 메일을 보내드립니다.</p>
      <div class="summary-box">
        <div><span>확인 순서</span><b>접수 확인 → 담당자 연락 → 범위·견적 안내</b></div>
        <div><span>연락 방법</span><b>기재하신 전화번호</b></div>
        <div><span>확인 메일</span><b>기재하신 이메일</b></div>
      </div>
      <p style="font-size:14px">확인 메일이 보이지 않으면 스팸함을 한 번 확인해 주세요.</p>
      <div class="hero-actions" style="justify-content:center">
        <a class="btn btn-primary" href="../">홈으로</a>
        <a class="btn btn-ghost" href="../blog/">블로그 보기</a>
      </div>
    </div>
  </div>
</section>
"""

write(
    "thanks/index.html",
    page(
        "../",
        title="상담 접수 완료 | 홍익탐정",
        desc="홍익탐정 상담 신청이 접수되었습니다. 담당자가 확인 후 기재하신 전화번호로 연락드립니다.",
        path="/thanks/",
        keywords="홍익탐정 상담 접수",
        body=THANKS,
        extra_head='<meta name="robots" content="noindex,follow">\n',
    ),
)

# ---------------------------------------------------------------- 404
NOTFOUND = """
<section class="sec">
  <div class="wrap center">
    <span class="sec-kicker">404</span>
    <h1 style="font-size:36px;letter-spacing:-0.03em">페이지를 찾을 수 없습니다</h1>
    <p style="color:var(--muted);margin-top:14px">주소가 바뀌었거나 삭제된 페이지입니다.</p>
    <div class="hero-actions" style="justify-content:center;margin-top:26px">
      <a class="btn btn-primary" href="/hongik-detectiver/">홈으로</a>
      <a class="btn btn-ghost" href="/hongik-detectiver/blog/">블로그</a>
    </div>
  </div>
</section>
"""

write(
    "404.html",
    page(
        "/hongik-detectiver/",
        title="페이지를 찾을 수 없습니다 | 홍익탐정",
        desc="요청한 페이지를 찾을 수 없습니다.",
        path="/404.html",
        keywords="홍익탐정",
        body=NOTFOUND,
    ),
)
PAGES.remove("404.html")

# ---------------------------------------------------------------- sitemap / robots
urls = ["/", "/blog/", "/privacy/"] + [f"/blog/{p['slug']}/" for p in blog.POSTS]
sm = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
]
for u in urls:
    priority = "1.0" if u == "/" else ("0.8" if u.startswith("/blog/") else "0.5")
    changefreq = "weekly" if u in ("/", "/blog/") else "monthly"
    sm.append("  <url>")
    sm.append(f"    <loc>{SITE}{u}</loc>")
    sm.append(f"    <lastmod>{TODAY}</lastmod>")
    sm.append(f"    <changefreq>{changefreq}</changefreq>")
    sm.append(f"    <priority>{priority}</priority>")
    sm.append("  </url>")
sm.append("</urlset>")
(OUT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")

(OUT / "robots.txt").write_text(
    "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE, encoding="utf-8"
)
(OUT / ".nojekyll").write_text("", encoding="utf-8")

print("built:", len(PAGES), "pages")
for p in PAGES:
    print(" -", p)
