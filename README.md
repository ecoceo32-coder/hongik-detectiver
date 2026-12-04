# 홍익탐정 — 탐정법인홍익 홈페이지

정적 사이트입니다. `main` 브랜치에 푸시하면 GitHub Pages가 그대로 게시합니다.
(주소: https://ecoceo32-coder.github.io/hongik-detectiver/)

## 구성

| 경로 | 내용 |
| --- | --- |
| `/` | 홈 — 인력·고객층·비전, 4대 서비스, TSCM 비용·보고서, 현장 기록 사진, 법적 근거, FAQ, 상담신청 폼 |
| `/blog/` | 블로그 목록 |
| `/blog/wiretap-detection/` | 도청탐지 기준·비용 |
| `/blog/eavesdropping-detection/` | 감청탐지 업체 등록 기준(통신비밀보호법 제10조의3) |
| `/blog/hidden-camera-detection/` | 몰카탐지 체크리스트 |
| `/blog/crypto-asset-tracing/` | 가상자산 추적·증거 요건 |
| `/privacy/` | 개인정보처리방침 |
| `/thanks/` | 상담 접수 완료 |
| `/sitemap.xml`, `/robots.txt` | 검색엔진 등록용 |
| `/llms.txt` | AI 검색(ChatGPT·퍼플렉시티 등)용 서비스 요약 — 정의, 4대 서비스, 기준 단가, 법적 근거, 주요 URL |
| `/feed.xml` | 블로그 RSS 2.0 피드(글 4편) |

## 수정 방법

HTML은 `_src/`의 파이썬 모듈에서 생성됩니다. 문구·구조를 고칠 때는 `_src/`를 고치고 다시 빌드하세요.

```bash
cd _src
python3 build.py     # 사이트 루트에 HTML·sitemap·robots 재생성
cd ..
git add -A && git commit -m "문구 수정" && git push
```

- `_src/framework.py` — 공통 head(메타·JSON-LD), 헤더, 푸터, 회사 정보
- `_src/home.py` — 홈페이지 본문·FAQ
- `_src/blog.py`, `_src/blog2.py` — 블로그 목록과 글 4편
- `_src/build.py` — 페이지 조립, sitemap·robots·llms.txt·feed.xml 생성
- `assets/css/style.css`, `assets/js/main.js` — 디자인·동작 (직접 수정 가능)
- `assets/img/field-*.webp` — 홈 현장 기록 사진(공식 블로그 원본을 크롭·보정), `tscm-band.webp` — TSCM 밴드 배경

## 상담 폼

- 폼은 `formsubmit.co`로 네이티브 POST 됩니다. 수신: `ecoceo32@gmail.com`, 참조(CC): `hidt@hidt.co.kr`.
- 전송 후 `/thanks/`로 돌아옵니다.
- 신청자 확인 메일은 예약 작업 `scheduled-actions/💌-홍익탐정-상담-접수-확인-메일/`이 접수 알림을 감지해 발송합니다.

## 푸터 원칙

푸터에는 법인 정보(상호·대표자·사업자번호·주소·정보책임자)만 표기합니다. 전화번호와 이메일 주소는 넣지 않습니다.

## 홈 섹션 순서 (2026-12-04 기준)

hero → 지표(600명·100여 명) → 인력·고객(`#team`) → 4대 서비스(`#services`) → TSCM(`#tscm`) → 현장 기록(`#field`, 사진 4장) → 비용 → 포렌식(`#forensic`) → 가상자산(`#crypto`) → 기업 리스크(`#corporate`) → 진행 순서 → 비전(`#vision`) → 법적 근거(`#legal`) → 보고서(`#report-spec`) → FAQ(`#faq`) → 상담(`#consult`)
