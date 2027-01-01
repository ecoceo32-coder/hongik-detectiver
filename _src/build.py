"""홍익탐정 정적 사이트 빌드.

site/_src 안의 모듈로 site/ 아래 HTML·sitemap·robots를 만든다.
실행: cd site/_src && python3 build.py
"""

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

import blog
import blog2
import blog3
import blog4
import blog5
import blog6
import blog7
import framework
import home
from framework import LEGAL, SITE, page

OUT = Path(__file__).resolve().parent.parent
TODAY = "2027-01-01"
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
                (
                    "배우자 부정행위 사실조사·증거수집",
                    "이혼·상간자 소송에서 효력을 인정받을 수 있는 사실관계만 적법하게 확인합니다. 합법 현장 채증, 시계열 사실조사 보고서, 디지털 포렌식·가상자산 추적 원스톱 연계.",
                    "service-factfinding",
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
        title="홍익탐정 | TSCM 도청·몰카 탐지·디지털 포렌식·가상자산 추적·배우자 부정행위 사실조사·상간자 소송 합법 증거수집 — 탐정법인 홍익",
        desc="도청·감청·몰래카메라 탐지(TSCM)와 디지털 포렌식·복구, 가상자산 추적·회수, 기업 리스크 예방관리, 배우자 부정행위 사실조사·상간자 소송 합법 증거수집. 사용 장비·측정 시간·체크리스트를 담은 정밀 보고서로 결과를 제출합니다. 오피스텔 20평 1회 약 200만 원, 기업은 평당 견적.",
        path="/",
        keywords="도청탐지, 감청탐지, 몰카탐지, TSCM, 디지털 포렌식, 데이터 복구, 가상자산 추적, 가상자산 회수, 기업 리스크, 배우자 부정행위 조사, 배우자 부정행위 사실조사, 상간자 소송 증거수집, 이혼 소송 적법 채증, 합법 사실조사 보고서, 가사·유책 사실조사, 위법수집증거 배제 원칙, 증거보전신청, 민간조사, FACT-FINDING, 탐정법인홍익, 홍익탐정, 국정원 출신 탐정, 민간정보기관, 휴민트",
        body=home_body,
        jsonld=ld(home_ld),
        active="",
        extra_head='<meta name="naver-site-verification" content="62ca920085b0be2328dfacb186173f1d4f67a0d6">\n',
    ),
)

# ---------------------------------------------------------------- 블로그 목록
write(
    "blog/index.html",
    page(
        "../",
        title="블로그 | 도청탐지·가상자산 추적·기업 리스크 점검 기준 — 홍익탐정",
        desc="도청탐지·감청탐지·몰카탐지·가상자산 추적·디지털 포렌식·기업 리스크 예방 점검을 의뢰하기 전에 확인해야 할 기준. 점검 절차, 사용 장비, 비용 산정 방식, 보고서 구성, 법적 근거를 정리한 홍익탐정 블로그입니다.",
        path="/blog/",
        keywords="도청탐지, 감청탐지, 몰카탐지, TSCM 비용, 가상자산 추적, 디지털 포렌식, 기업 리스크, 내부 유출, 탐정법인홍익",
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
    (blog.POSTS[4], blog2.A5, blog2.A5_FAQ, ["crypto-asset-tracing", "hidden-camera-detection", "wiretap-detection"],
     "디지털 포렌식, 데이터 복구, 삭제 파일 복구, 휴대폰 복구, 침수 데이터 복구, 디지털 증거"),
    (blog.POSTS[5], blog3.A6, blog3.A6_FAQ, ["deleted-data-recovery", "crypto-asset-tracing", "wiretap-detection"],
     "기업 리스크 예방관리, 내부 유출, 퇴사자 반출, 횡령·배임 내부 조사, 산업기밀 유출, 영업비밀 보호, 내부감사, 디지털 포렌식"),
    (blog.POSTS[6], blog4.A7, blog4.A7_FAQ, ["wiretap-detection", "hidden-camera-detection", "eavesdropping-detection"],
     "아파트 TSCM, 입주자대표회의 도청 점검, 공동주택 도청탐지, 관리사무소 몰래카메라, 아파트 공용부 점검, TSCM 점검 비용, 정밀 보고서"),
    (blog.POSTS[7], blog5.A8, blog5.A8_FAQ, ["eavesdropping-detection", "apartment-tscm-inspection", "wiretap-detection"],
     "공공기관 TSCM, 학교 TSCM 점검, TSCM 제출용 보고서, 도청 점검 보고서, 교장실 도청탐지, 교무실 몰래카메라, 공공기관 보안 점검, TSCM 점검 비용, 정밀 보고서, 측정 시간"),
    (blog.POSTS[8], blog6.A9, blog6.A9_FAQ, ["corporate-risk-prevention", "deleted-data-recovery", "eavesdropping-detection"],
     "채용 전 신원 확인, 채용 전 이력 확인, 평판조회, 레퍼런스 체크, 경력증명서 진위, 학력 진위확인, 채용절차법 제4조의3, 개인정보 보호법 제23조, 주민등록번호 수집, 범죄경력 조회, 허위 이력 해고, 기업 리스크 예방관리, 합법 채용 검증, 채용 동의서"),
    (blog.POSTS[9], blog7.A10, blog7.A10_FAQ, ["corporate-risk-prevention", "deleted-data-recovery", "wiretap-detection"],
     "내부 횡령 초기 대응, 업무상 횡령, 배임, 횡령 의심, 디지털 증거 보전, 증거 원본 보전, 해시값, 무결성, 연속성, ERP 로그 보존, 이메일 보전, 회사 지급 기기 봉인, 수사 의뢰 체크리스트, 고소 전 점검, 기업 리스크 예방관리, 디지털 포렌식"),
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
    <div class="meta"><span class="tag">시행일 2027. 01. 02</span></div>
  </div>
</section>

<section class="sec-sm">
  <div class="wrap">
    <article class="prose">
      <h2>1. 수집하는 개인정보 항목</h2>
      <p>홈페이지 상담신청 폼을 통해 다음 항목을 수집합니다.</p>
      <ul>
        <li>필수 항목: 이메일</li>
        <li>자동 수집 항목: 접수 일시, 유입 경로(접수한 페이지 주소)</li>
      </ul>
      <p>이름·전화번호·상담 분야는 홈페이지 상담신청 폼에서 받지 않습니다. 상담 과정에서 꼭 필요한 경우에는 별도로 동의를 받은 뒤 수집합니다.</p>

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
      <p>홈페이지 상담신청 폼은 Google LLC의 Google Apps Script·Gmail·Google Sheets를 통해 접수됩니다. 입력값은 회사의 접수용 구글 시트와 상담용 메일함으로 전달되며, 해당 서비스는 접수·기록과 메일 전송 역할만 수행합니다.</p>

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
      <p>남겨 주신 이메일을 확인한 담당자가 메일로 연락드립니다. 접수 확인 메일도 같은 주소로 보내드립니다.</p>
      <div class="summary-box">
        <div><span>확인 순서</span><b>접수 확인 → 담당자 연락 → 범위·견적 안내</b></div>
        <div><span>연락 방법</span><b>기재하신 이메일</b></div>
        <div><span>확인 메일</span><b>기재하신 이메일로 발송</b></div>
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
        desc="홍익탐정 상담 신청이 접수되었습니다. 담당자가 확인 후 기재하신 이메일로 연락드립니다.",
        path="/thanks/",
        keywords="홍익탐정 상담 접수",
        body=THANKS,
        robots="noindex,follow",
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
      <a class="btn btn-primary" href="/">홈으로</a>
      <a class="btn btn-ghost" href="/blog/">블로그</a>
    </div>
  </div>
</section>
"""

write(
    "404.html",
    page(
        "/",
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

# ---------------------------------------------------------------- llms.txt (AI 검색용 요약)
def u(path):
    return SITE + path


LLMS = f"""# 홍익탐정 (탐정법인 홍익)

> 홍익탐정(㈜탐정법인홍익)은 도청·감청·몰래카메라 탐지(TSCM), 디지털 포렌식·데이터 복구, 가상자산 추적·회수, 기업 리스크 예방관리, 배우자 부정행위 사실조사·증거수집을 수행하는 법인 탐정·보안 전문 서비스입니다. 국정원 출신 전·현직 약 600명과 일반 탐정 100여 명이 함께 민간정보기관 업무를 수행합니다. 서울 서초구에 사무실을 두고 전국 출장 점검을 진행하며, 현장에서 확인한 사실을 사용 장비·측정 시간·점검 항목까지 담은 정밀 보고서로 제출합니다.

## 서비스 정의

- 서비스명: 홍익탐정 (법인명 ㈜탐정법인홍익)
- 영문 표기: Hongik Detective
- 한 줄 정의: 기업과 개인의 도청·감청·몰래카메라 탐지(TSCM), 디지털 포렌식·데이터 복구, 가상자산 추적·회수, 기업 리스크 예방관리, 배우자 부정행위 사실조사·증거수집을 수행하는 법인 탐정 서비스
- 하는 일: 현장 점검과 디지털 증거 분석을 수행하고, 사용 장비와 측정 시간, 점검 항목을 적은 정밀 보고서를 제출합니다. 법적 판단이 필요한 단계는 변호사·수사기관 절차와 함께 안내합니다.
- 하지 않는 일: 불법 감청·도청 장비의 판매·설치, 타인의 사생활을 침해하는 촬영, 결과를 보장하는 표현은 하지 않습니다.
- 고객: 기업(회의실·회장실·임원실), 법무법인, 회계법인, 공공기관, 학교, 개인(주거·오피스텔), 아파트 입주자대표회의
- 인력: 국정원 출신 전·현직 약 600명과 일반 탐정 100여 명이 함께 민간정보기관 업무를 수행합니다.
- 지역: 대한민국 전국 출장 점검

## 5대 핵심 서비스

### 1. TSCM — 도청·감청·몰래카메라 탐지

- 대상: 기업 회의실·회장실·임원실, 개인 주거·오피스텔, 아파트 입주자대표회의, 공공기관 시설
- 인력: 국정원 과학수사 파트에서 평생 점검 업무를 해 온 전문 인력이 직접 참여합니다.
- 방법: 장비로 주파수까지 측정하고 물리 점검을 병행합니다.
- 결과물: 사용 장비, 측정 시간, 점검 항목(체크리스트)을 담은 정밀 보고서
- 기준 단가: 오피스텔 20평 1회 약 200만 원, 기업 사무실은 평당 기준 견적
- 출장: 전국 가능(지방은 이동 일정과 비용을 함께 안내)

### 2. 디지털 포렌식·데이터 복구

- 대상: 휴대폰, PC, 노트북
- 내용: 삭제되거나 손상된 데이터의 복구와 디지털 증거 분석(기업·개인)
- 기술 협력: 데이터 복구·디지털 포렌식 분야는 명정보기술과 함께 수행합니다.
- 단가: 건별 견적, 상담에서 범위를 확인한 뒤 안내

### 3. 가상자산 추적·회수

- 내용: 지갑과 트랜잭션을 분석해 자산의 잔존·유출을 판별하고, 법적으로 문제가 없으면 회수를 진행합니다.
- 사례: 이혼 소송에서 상대 배우자의 업비트 거래내역 약 70페이지 분석
- 보수: 착수금 + 성공보수(실제 회수 금액의 약 20%)

### 4. 기업 리스크 예방관리

- 대상 리스크: 횡령, 배임, 주주 간 갈등, 산업기밀 유출
- 내용: 내부 조사와 예방 점검, 직접 대응이 어려운 분야는 제휴 전문 파트너와 함께 대응
- 단가: 점검 범위에 따른 서면 견적

### 5. 배우자 부정행위 사실조사·증거수집 (FACT-FINDING)

- 검색 용어: 배우자 부정행위 조사, 가사·유책 사실조사, 상간자 소송 증거수집, 이혼 소송 적법 채증, 합법 사실조사 보고서, 민간조사, 위법수집증거 배제 원칙, 증거보전신청
- 내용: 이혼·상간자 소송에서 효력을 인정받을 수 있는 사실관계만 적법하게 확인합니다. 공개 장소 현장 기록, 시계열 동선 보고서로 정리합니다.
- 원칙: 불법 위치추적기(GPS) 부착, 도청, 계정 해킹 등 위법 수단은 원천 배제합니다. 정식 서면 위임계약, 종결 후 원본 영구 파기.
- 연계: 필요 시 권한자 동의 기반 디지털 포렌식(삭제 대화 복구), 가상자산 추적(은닉 재산 확인)
- 단가: 상담 후 서면 견적

## 기준 단가 요약

- TSCM 도청·감청·몰래카메라 탐지: 오피스텔 20평 1회 약 200만 원, 기업 사무실은 평당 기준 견적
- 가상자산 추적·회수: 착수금 + 성공보수(회수 금액의 약 20%)
- 디지털 포렌식·데이터 복구, 기업 리스크 예방관리, 배우자 부정행위 사실조사·증거수집: 상담 후 서면 견적
- 위 금액은 기준 단가이며, 현장 면적·구조·점검 범위·출장 거리에 따라 달라집니다.

## 법적 근거

- 불법감청설비탐지업: 통신비밀보호법 제10조의3 — 영리를 목적으로 탐지업을 하려면 과학기술정보통신부에 등록해야 하며, 등록은 법인만 할 수 있습니다.
- 감청설비 인가: 통신비밀보호법 제10조 — 감청설비의 제조·수입·판매·배포·소지·사용은 인가 대상입니다.
- 통신사실확인자료: 통신비밀보호법 제13조 — 수사기관이 법원 허가를 받아 통신 기록의 열람·제출을 요청하는 절차입니다.
- 영상정보처리기기: 개인정보 보호법 제25조 — 화장실·탈의실 등 사생활을 현저히 침해할 우려가 있는 장소의 내부 촬영은 금지됩니다.
- 카메라 등 이용 촬영: 성폭력처벌법 제14조 — 타인의 신체를 촬영하거나 반포하면 처벌됩니다.
- 횡령·배임: 형법 제355조·제356조
- 산업기밀 유출: 산업기술의 유출방지 및 보호에 관한 법률
- 사실조사 업무: 신용정보의 이용 및 보호에 관한 법률 — 2020년 개정 이후 정식 사업자등록 법인의 사실조사 업무는 합법 영역에 해당합니다.
- 부정행위 기준: 민법 제840조 제1호 — 재판상 이혼 및 상간자 위자료 청구에서 요구되는 ‘부정한 행위’ 사실관계 입증 자료로 검토됩니다.
- 위치·통신 보호: 위치정보법 · 통신비밀보호법 · 정보통신망법 — 무단 위치추적기 설치, 타인 간 대화 녹음, 타인 계정 무단 접속을 엄격히 금지합니다.

## 조직·인력·비전

- 인력: 국정원 출신 전·현직 약 600명과 일반 탐정 100여 명이 함께 민간정보기관 업무를 수행합니다.
- 기술 협력: 데이터 복구·디지털 포렌식 분야는 명정보기술과 함께합니다.
- TSCM 인력: 국정원 과학수사 파트에서 평생 점검 업무를 해 온 전문 인력이 직접 참여합니다.
- 고객층: 기업, 법무법인, 회계법인, 공공기관, 학교 — 리스크 예방과 정보·보안 대응이 필요한 모든 조직
- 비전: 기술 부문과 휴민트(인적 정보) 부문을 양축으로 삼아, 사건이 터진 뒤의 사후 대응이 아니라 사전에 리스크를 관리하는 탐정법인을 지향합니다.

## 주요 페이지

- [홈]({u("/")}): 5대 서비스, 인력·고객층·비전, TSCM 비용·보고서, 배우자 부정행위 사실조사·상간자 소송 합법 증거수집, 법적 근거, FAQ, 상담신청 폼
- [블로그]({u("/blog/")}): 도청탐지·감청탐지·몰카탐지·가상자산 추적·디지털 포렌식·기업 리스크 기준
- [도청탐지, 언제 필요하고 비용은 얼마일까 — 회의실·회장실 점검의 실제 기준]({u("/blog/wiretap-detection/")})
- [감청탐지 업체, 등록 여부부터 확인하세요 — 통신비밀보호법이 정한 기준]({u("/blog/eavesdropping-detection/")})
- [몰카탐지 체크리스트 — 오피스텔·숙박업소·화장실에서 실제로 보는 곳]({u("/blog/hidden-camera-detection/")})
- [가상자산 추적, 이혼 소송에서 거래내역이 증거가 되려면]({u("/blog/crypto-asset-tracing/")})
- [지운 사진·카톡, 정말 사라졌을까 — 복구 성공을 가르는 세 가지 조건]({u("/blog/deleted-data-recovery/")})
- [퇴사 통보 다음 날, 파일은 이미 나갔다 — 내부 유출을 막는 합법 점검 5단계]({u("/blog/corporate-risk-prevention/")})
- [아파트 회의실에 도청장치가? — 입주자대표회의 TSCM 점검, 의결부터 보고서 공개까지]({u("/blog/apartment-tscm-inspection/")})
- [도청 점검, 기록이 없으면 없었던 일이 된다 — 공공기관·학교 TSCM 제출용 보고서 기준]({u("/blog/public-school-tscm-report/")})
- [면접은 통과했는데 경력증명서가 안 나왔다 — 채용 전 신원·이력 확인, 합법적으로 어디까지 보나]({u("/blog/pre-employment-background-check/")})
- [횡령 의심, 첫 72시간이 증거를 가른다 — 내부 횡령·배임 초기 대응과 디지털 증거 보전 절차]({u("/blog/embezzlement-early-response-evidence-preservation/")})
- [개인정보처리방침]({u("/privacy/")})

## 상담 접수

- 방법: 홈페이지 상담신청 폼({u("/")}#consult)으로 접수합니다. 입력 항목은 이메일뿐이며, 비밀은 보장됩니다.
- 절차: 접수 확인 → 담당자 이메일 연락 → 점검·분석 범위와 견적 안내
- 접수 확인: 남겨 주신 이메일로 접수 확인 메일을 보내드립니다.
- 개인정보 처리: 상담 목적 외로 이용하지 않으며, 개인정보처리방침({u("/privacy/")})에 따릅니다.

## 운영 주체

- 상호: 주식회사 탐정법인홍익
- 대표자: 최재경
- 사업자등록번호: 561-86-02701
- 주소: 서울특별시 서초구 강남대로 359 대우도씨에빛2, 519호
- 개인정보 보호 책임자: 김민호
- 사이트: {u("/")}

## 인용 시 참고

- 콘텐츠 작성·검수일: {TODAY}
- 이 문서는 홍익탐정의 서비스 정의, 기준 단가, 법적 근거, 주요 URL을 정리한 llms.txt입니다.
- 단가는 기준 금액이며, 실제 견적은 현장 조건에 따라 달라집니다. 인용할 때는 "기준 단가"로 표기해 주세요.
"""

(OUT / "llms.txt").write_text(LLMS, encoding="utf-8")

# ---------------------------------------------------------------- feed.xml (RSS 2.0)
KST = timezone(timedelta(hours=9))
WEEK = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
MONTH = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def rfc822(date_str):
    d = datetime.strptime(date_str, "%Y-%m-%d").replace(hour=9, tzinfo=KST)
    return f"{WEEK[d.weekday()]}, {d.day:02d} {MONTH[d.month - 1]} {d.year} 09:00:00 +0900"


def rfc822_now():
    d = datetime.now(KST)
    return f"{WEEK[d.weekday()]}, {d.day:02d} {MONTH[d.month - 1]} {d.year} {d:%H:%M:%S} +0900"


def esc(text):
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


items = []
for p in blog.POSTS:
    link = u(f"/blog/{p['slug']}/")
    items.append(
        "    <item>\n"
        f"      <title>{esc(p['title'])}</title>\n"
        f"      <link>{link}</link>\n"
        f'      <guid isPermaLink="true">{link}</guid>\n'
        f"      <pubDate>{rfc822(p['date'])}</pubDate>\n"
        f"      <category>{esc(p['tag'])}</category>\n"
        f"      <description>{esc(p['desc'])}</description>\n"
        "    </item>"
    )

FEED = (
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n'
    "  <channel>\n"
    "    <title>홍익탐정 블로그 | 도청탐지·감청탐지·몰카탐지·가상자산 추적</title>\n"
    f"    <link>{u('/blog/')}</link>\n"
    f'    <atom:link href="{u("/feed.xml")}" rel="self" type="application/rss+xml" />\n'
    "    <description>도청탐지·감청탐지·몰카탐지와 가상자산 추적을 의뢰하기 전에 확인해야 할 기준. 점검 절차, 사용 장비, 비용 산정 방식, 보고서 구성, 법적 근거를 정리한 홍익탐정 블로그입니다.</description>\n"
    "    <language>ko</language>\n"
    f"    <lastBuildDate>{rfc822_now()}</lastBuildDate>\n"
    "    <generator>Hongik Detective static site</generator>\n"
    "    <copyright>© 2026 주식회사 탐정법인홍익. All rights reserved.</copyright>\n"
    + "\n".join(items)
    + "\n  </channel>\n</rss>\n"
)
(OUT / "feed.xml").write_text(FEED, encoding="utf-8")
(OUT / ".nojekyll").write_text("", encoding="utf-8")

print("built:", len(PAGES), "pages")
for p in PAGES:
    print(" -", p)
