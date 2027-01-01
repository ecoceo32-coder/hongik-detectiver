# 홍익탐정 — 탐정법인홍익 홈페이지

정적 사이트입니다. `main` 브랜치에 푸시하면 GitHub Pages가 그대로 게시합니다.
(주소: https://detec24.kr/)

## 구성

| 경로 | 내용 |
| --- | --- |
| `/` | 홈 — 인력·고객층·비전, 5대 서비스, TSCM 비용·보고서, 현장 기록 사진, 배우자 부정행위 사실조사, 법적 근거, FAQ, 상담신청 폼 |
| `/blog/` | 블로그 목록 |
| `/blog/wiretap-detection/` | 도청탐지 기준·비용 |
| `/blog/eavesdropping-detection/` | 감청탐지 업체 등록 기준(통신비밀보호법 제10조의3) |
| `/blog/hidden-camera-detection/` | 몰카탐지 체크리스트 |
| `/blog/crypto-asset-tracing/` | 가상자산 추적·증거 요건 |
| `/privacy/` | 개인정보처리방침 |
| `/thanks/` | 상담 접수 완료 |
| `/sitemap.xml`, `/robots.txt` | 검색엔진 등록용 |
| `/llms.txt` | AI 검색(ChatGPT·퍼플렉시티 등)용 서비스 요약 — 정의, 5대 서비스, 기준 단가, 법적 근거, 주요 URL |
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
- `assets/img/field-*.webp` — 홈 현장 기록 사진(공식 블로그 원본을 크롭·보정), `hero-light-office-v2.webp` — 홈 히어로 사진(화이트 톤 상담실)
- `assets/img/process-step-1~4.webp` — 홈 「의뢰 진행 4단계」(`#process`) 카드 일러스트(540×490, 비공개 상담·서면 계약·견적·합법 현장 조사·결과 보고서·파기). 카드·배지·화살표는 `_src/home.py`의 `.proc-*` 마크업과 `style.css`의 `process · 의뢰 진행 4단계` 블록에서 만듭니다.
- `assets/img/service-1~5.webp` — 홈 「5대 서비스」(`#services`) 카드 상단 일러스트(540×540, 디지털 포렌식·복구 / TSCM 탐지 / 가상자산 추적·회수 / 기업 리스크 예방관리 / 배우자 부정행위 사실조사·증거수집). `process-step-*`와 같은 화이트·로열 블루 라인아트. 카드·3+2 그리드는 `_src/home.py`의 `.svc-*` 마크업과 `style.css`의 `5대 서비스 — 일러스트 카드` 블록에서 만듭니다.

### 디자인 테마 (2027-01-01 갱신)

**초밝은 화이트·로열 블루 v2** — 순백 `#FFFFFF` · 아이스 그레이 `#F8FAFC` · 소프트 블루 틴트 `#EFF6FF` 바탕에 로열 블루 `#2563EB`/`#1D4ED8`, 스카이 `#0EA5E9`, 글자 차콜 `#1E293B`·슬레이트 `#475569`. 짙은 네이비·골드·베이지 면은 쓰지 않습니다.

- 색 토큰은 `assets/css/style.css`의 `:root`에 있습니다(`--blue`, `--blue-deep`, `--sky`, `--ink`, `--muted`, `--soft`, `--tint`, `--blue-mid`, `--blue-line`).
- 홈 섹션 배경은 `style.css`의 `#team`~`#consult` id별 톤 매핑으로 화이트↔아이스 그레이↔블루 틴트가 교차합니다. 새 섹션을 넣으면 같은 방식으로 배경을 지정하세요.
- 히어로 마크업은 `_src/home.py`의 `HOME_BODY` 맨 앞 `<section class="hero">`이며, 하위 페이지(`blog/`·`privacy/`·`thanks/`·`404`)도 같은 `style.css`를 씁니다.
- CSS를 크게 바꾸면 `_src/framework.py`의 `style.css?v=...` 버전 문자열도 함께 올립니다.

## 상담 폼

- 폼은 **Formspree**(`https://formspree.io/f/xkjbgzaq`, 폼 이름 `홍익탐정 상담 신청`)로 전송됩니다. 알림 수신: `ecoceo32@gmail.com`.
  - 2026-12-08 FormSubmit(Cloudflare 521 장애)에서 교체했습니다. 이전에는 FormSubmit `_cc`로 `hidt@hidt.co.kr`에 사본이 갔지만, Formspree 무료 플랜은 참조(CC)·추가 수신자 지정이 되지 않아 **지금은 `ecoceo32@gmail.com` 한 곳에만** 알림이 옵니다(필요하면 `hidt@hidt.co.kr`을 Linked Emails로 인증해 추가해야 함).
- 폼 필드: `이메일` 하나(클라이언트 검증), 버튼 문구 `비밀 보장 상담 신청하기`, 허니팟 `_gotcha`, 숨은 `subject`·`email`(회신주소)·`_next`(thanks/)·`유입경로`. 2027-01-02부터 이름·전화번호·상담 분야 항목은 받지 않습니다.
- `assets/js/main.js`가 `fetch` POST(`Accept: application/json`)로 보내고 성공 응답(`{"ok":true}`)이면 `/thanks/`로 이동합니다. 실패하면 폼 아래에 오류 문구를 보여 주고 다시 누를 수 있게 둡니다(두 번째 시도는 브라우저 기본 전송 → `_next`).
- 폼 ID는 공개 값이라 소스에 그대로 있어도 됩니다.
- 숨은 `_next`(thanks/)는 자바스크립트가 없을 때의 이동 주소입니다. Formspree 무료 플랜은 커스텀 리다이렉트를 유료 기능으로 두므로 이 값이 무시될 수 있습니다(JS가 켜진 방문자는 `main.js`가 `/thanks/`로 이동).
- 로컬 폼 검사: `python3 _tools/test_form_formspree.py`
- 신청자 확인 메일은 예약 작업 `scheduled-actions/💌-홍익탐정-상담-접수-확인-메일/`이 접수 알림(`from:noreply@formspree.io`, 제목 `[홍익탐정]`)을 감지해 발송합니다.

## 푸터 원칙

푸터에는 법인 정보(상호·대표자·사업자번호·주소·정보책임자)만 표기합니다. 전화번호와 이메일 주소는 넣지 않습니다.

## 홈 섹션 순서 (2026-12-04 기준)

hero → 지표(600명·100여 명) → 인력·고객(`#team`) → 5대 서비스(`#services`, 일러스트 카드 3+2 중앙 정렬) → TSCM(`#tscm`) → 현장 기록(`#field`, 사진 4장) → 비용 → 포렌식(`#forensic`) → 가상자산(`#crypto`) → 기업 리스크(`#corporate`) → 사실조사(`#factfinding`) → 진행 순서 → 비전(`#vision`) → 법적 근거(`#legal`) → 보고서(`#report-spec`) → FAQ(`#faq`) → 상담(`#consult`)
