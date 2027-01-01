"""홈페이지 본문."""

CHECK = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
ARROW = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
IC_SHIELD = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2 4 6v6c0 5 3.4 9.4 8 10 4.6-.6 8-5 8-10V6l-8-4Z"/><path d="m9 12 2 2 4-4"/></svg>'
IC_FIELD = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>'
IC_REPORT = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z"/><path d="M14 2v6h6"/><path d="M8 13h8"/><path d="M8 17h5"/></svg>'
IC_G_SHIELD = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2 4 6v6c0 5 3.4 9.4 8 10 4.6-.6 8-5 8-10V6l-8-4Z"/><path d="m9 12 2 2 4-4"/></svg>'
IC_G_LOCK = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>'
IC_G_DOC = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z"/><path d="M14 2v6h6"/><path d="m9 15 2 2 4-4"/></svg>'
PROC_ARROW = '<span class="proc-arrow" aria-hidden="true"><svg viewBox="0 0 32 24" fill="none" focusable="false"><path d="M2 12h25" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M20 5.5 27 12l-7 6.5" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'


def _row(n):
    return f'<div class="report-row"><span class="tick">✓</span>{n}</div>'


FAQ_PAIRS = [
    (
        "점검 사실을 직원이나 주변에 알리지 않아도 되나요?",
        "현장 출입과 점검 범위는 건물 관리 권한이 있는 분과 먼저 조율합니다. 방문 시간, 복장, 차량, 장비 반입 방식까지 외부에 드러나지 않도록 조정할 수 있고, 일반 업무 시간에 진행해도 무리가 없습니다. 다만 누구에게 어디까지 알릴지는 의뢰인과 담당자가 미리 정합니다.",
    ),
    (
        "점검은 어떤 인력이 하나요?",
        "도청·감청·몰래카메라 탐지(TSCM)는 국정원 과학수사 파트에서 평생 점검 업무를 하던 인력이 직접 참여합니다. 조직 전체로는 국정원 출신 전·현직 약 600명과 일반 탐정 100여 명이 함께 민간정보기관 업무를 수행하고 있고, 디지털 포렌식·복구는 명정보기술과 함께 진행합니다.",
    ),
    (
        "보고서는 어디에 쓸 수 있나요?",
        "사용 장비와 측정 시간, 점검 항목이 적힌 보고서는 공공기관 제출, 아파트 입주자대표회의 공유, 사내 보안 점검 기록, 분쟁 시 참고 자료로 활용할 수 있습니다. 다만 보고서는 점검 사실을 증명하는 문서이고, 법원의 감정서를 대신하지는 않습니다.",
    ),
    (
        "점검과 분석에 얼마나 걸리나요?",
        "오피스텔 20평 기준으로는 현장 체류가 약 2시간 정도입니다. 사무실은 면적과 구조, 회의실 수에 따라 반나절 이상 걸리기도 합니다. 디지털 포렌식과 가상자산 분석은 기기 상태와 자료량에 따라 달라지며, 보고서 전달 일정은 점검 후 협의해 정합니다.",
    ),
    (
        "비용은 어떻게 정해지나요?",
        "오피스텔 20평 1회 기준 약 200만 원이며, 기업 사무실은 평당 기준 견적으로 안내합니다. 개인 주택·아파트는 면적과 구조, 점검 범위에 따라 달라지고, 지방은 출장 일정과 이동 비용을 함께 봅니다. 상담에서 현장 상황을 확인한 뒤 서면 견적을 드립니다.",
    ),
    (
        "지방도 출장이 가능한가요?",
        "전국 출장이 가능합니다. 지방은 등록 업체가 거의 없어 원거리 문의가 많은 편입니다. 출장 일정과 이동 비용은 상담에서 함께 안내하며, 여러 현장을 한 번에 점검하면 비용을 줄일 수 있습니다.",
    ),
]

FAQ_HTML = "\n".join(
    f'''      <details{' open' if i == 0 else ''}>
        <summary><span class="q">Q.</span><span>{q}</span><span class="ind">+</span></summary>
        <div class="a"><p>{a}</p></div>
      </details>'''
    for i, (q, a) in enumerate(FAQ_PAIRS)
)


HOME_BODY = f"""
<section class="hero">
  <div class="wrap hero-inner">
    <div class="hero-copy">
      <span class="eyebrow">TSCM · Digital Forensics · Crypto Trace · Fact-Finding</span>
      <h1 class="hero-title">보이지 않는 위협을,<br><em>증거</em>로 남기는 일.</h1>
      <p class="hero-def">홍익탐정(㈜탐정법인홍익)은 도청·감청·몰래카메라 탐지(TSCM), 디지털 포렌식·복구, 가상자산 추적·회수, 기업 리스크 예방관리, 배우자 부정행위 사실조사·증거수집을 수행하는 법인 탐정·보안 전문 서비스입니다.</p>
      <p class="hero-lead">회의실과 회장실의 도청·감청, 오피스텔과 화장실의 몰래카메라, 지워진 휴대폰 데이터, 빠져나간 가상자산. 현장에서 확인한 사실을 <strong>사용 장비와 측정 시간까지 적은 보고서</strong>로 정리해 드립니다.</p>
      <ul class="guarantees" aria-label="홍익탐정의 3대 보증">
        <li><span class="g-ico">{IC_G_SHIELD}</span><div><b>합법 조사</b><span>정식 등록 법인 · 법령 범위 준수</span></div></li>
        <li><span class="g-ico">{IC_G_LOCK}</span><div><b>비밀 보장</b><span>상담·의뢰 내용 외부에 비공개</span></div></li>
        <li><span class="g-ico">{IC_G_DOC}</span><div><b>정식 계약</b><span>서면 계약 후 착수, 종료 후 파기</span></div></li>
      </ul>
      <div class="hero-actions">
        <a class="btn btn-primary btn-lg" href="#consult">상담 신청 <span aria-hidden="true">{ARROW}</span></a>
        <a class="btn btn-ghost btn-lg" href="#services">5대 서비스 보기</a>
      </div>
      <p class="hero-trust"><b>철저한 비밀 보장</b> — 업계 베테랑이 함께합니다</p>
    </div>
    <div class="hero-visual">
      <figure class="hero-photo-wrap">
        <img class="hero-photo" src="assets/img/hero-light-office-v2.webp" alt="햇살이 가득한 화이트 톤의 밝은 상담실, 초록 화분과 유리 파티션, 라이트 우드 테이블" width="1344" height="756" fetchpriority="high">
      </figure>
      <div class="report-card">
        <div class="report">
          <div class="report-top">
            <span class="report-label">Report Sample</span>
            <span class="report-tag">보고서 구성 예시</span>
          </div>
          <p class="report-title">TSCM 정밀 점검 결과 보고서</p>
          <p class="report-sub">오피스텔 20평 · 1회 점검 기준</p>
          <div class="report-rows">
            {_row('사용 장비 — 스펙트럼 분석기 · 비선형접합검출기 등')}
            {_row('측정 시간 — 점검 일시와 구간별 측정 시간 기록')}
            {_row('점검 항목 — 콘센트·조명·통신설비 등 체크리스트')}
            {_row('판정 — 항목별 정상 / 주의 / 조치 필요')}
          </div>
          <div class="report-foot"><span>탐정법인 홍익</span><span>REPORT · SIGNED</span></div>
        </div>
        <div class="report-stamp" aria-hidden="true">REPORT<br>ISSUED<br>HONGIK</div>
      </div>
    </div>
  </div>
</section>

<section class="strength" aria-label="홍익탐정의 핵심 강점">
  <div class="wrap">
    <div class="strength-grid">
      <article class="strength-card">
        <span class="strength-badge">Trust 01</span>
        <div class="ico">{IC_SHIELD}</div>
        <b>약 600명</b>
        <span class="lb">국정원 출신 전·현직 인력</span>
        <p>정보기관에서 수사와 정보 분석을 하던 인력이 확인 절차와 분석을 맡습니다.</p>
      </article>
      <article class="strength-card">
        <span class="strength-badge">Trust 02</span>
        <div class="ico">{IC_FIELD}</div>
        <b>100여 명</b>
        <span class="lb">일반 탐정 · 전국 출장</span>
        <p>현장 탐문과 사실 확인을 직접 하고, 지방 현장까지 방문해 점검합니다.</p>
      </article>
      <article class="strength-card">
        <span class="strength-badge">Trust 03</span>
        <div class="ico">{IC_REPORT}</div>
        <b>정밀 보고서</b>
        <span class="lb">사용 장비 · 측정 시간 · 점검 항목</span>
        <p>TSCM·포렌식·가상자산·기업 리스크·사실조사 5개 영역을 한 창구에서 진행합니다.</p>
      </article>
    </div>
  </div>
</section>

<section class="sec sec-alt" id="team">
  <div class="wrap">
    <div class="sec-head">
      <span class="sec-kicker">Organization</span>
      <h2>민간정보기관의 인력과 협력망으로 움직입니다</h2>
      <p>홍익은 국정원 출신 전·현직 약 600명과 일반 탐정 100여 명이 함께 민간정보기관 업무를 수행하는 조직입니다. 정보기관에서 수사와 정보 분석을 하던 인력과 현장에서 뛰던 탐정이 같은 사건을 서로 다른 각도에서 확인합니다.</p>
    </div>
    <div class="feature-grid">
      <div class="feature">
        <div class="ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2 4 6v6c0 5 3.4 9.4 8 10 4.6-.6 8-5 8-10V6l-8-4Z"/><path d="m9 12 2 2 4-4"/></svg></div>
        <h3>국정원 출신 전·현직 약 600명</h3>
        <p>국가정보원에서 수사와 정보 분석을 하던 전·현직 인력이 함께합니다. 정보기관에서 쓰던 확인 절차와 분석 방식을 민간 의뢰에 맞게 적용합니다.</p>
      </div>
      <div class="feature">
        <div class="ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg></div>
        <h3>일반 탐정 100여 명</h3>
        <p>현장 탐문과 사실 확인을 맡는 탐정 인력입니다. 서류와 기록만으로 확인되지 않는 부분을 직접 발로 뛰어 확인합니다.</p>
      </div>
      <div class="feature">
        <div class="ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v6c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 11v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/></svg></div>
        <h3>기술 협력 — 명정보기술</h3>
        <p>데이터 복구와 디지털 포렌식은 명정보기술과 함께합니다. 기기 상태가 까다로운 건은 협력 범위 안에서 함께 확인한 뒤 가능 여부를 안내합니다.</p>
      </div>
    </div>
    <div class="split" style="margin-top:70px">
      <div>
        <span class="sec-kicker">Clients</span>
        <h2 style="font-size:clamp(24px,2.5vw,32px)">고객은 기업만이 아닙니다</h2>
        <p style="margin-top:16px;color:var(--muted)">리스크 예방과 정보·보안 대응이 필요한 조직이라면 규모와 업종을 가리지 않습니다. 기업, 법무법인, 회계법인, 공공기관, 학교까지 각자의 상황에 맞춰 점검 범위를 정합니다.</p>
        <a class="btn btn-ghost" href="#consult" style="margin-top:20px">조직 단위 상담 신청</a>
      </div>
      <div class="media-panel">
        <h3 style="font-size:18px;margin-bottom:6px">주요 고객층</h3>
        <p style="font-size:13.5px;color:var(--muted);margin-bottom:8px">아래는 자주 의뢰하시는 조직과, 주로 맡기시는 일입니다.</p>
        <div class="org-rows">
          <div class="org-row"><span class="k">기업</span><span class="d">내부 감사, 산업기밀 유출 확인, 회의실·임원실 도청 점검</span></div>
          <div class="org-row"><span class="k">법무법인</span><span class="d">소송·분쟁에 쓰이는 디지털 증거와 거래내역 정리</span></div>
          <div class="org-row"><span class="k">회계법인</span><span class="d">횡령·배임 관련 자금 흐름과 자료 확인</span></div>
          <div class="org-row"><span class="k">공공기관</span><span class="d">청사·회의실 도청·몰래카메라 점검, 시설 보안 확인</span></div>
          <div class="org-row"><span class="k">학교</span><span class="d">화장실·탈의실 등 시설 점검과 사건 발생 시 초동 대응</span></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="services">
  <div class="wrap">
    <div class="sec-head">
      <span class="sec-kicker">Services</span>
      <h2>의뢰인이 실제로 찾는 다섯 가지 일</h2>
      <p>협회 소개나 교육 과정이 아니라, 지금 문제를 겪고 있는 분이 바로 판단할 수 있는 내용으로 정리했습니다.</p>
    </div>
    <div class="cards cards-5">
      <article class="card svc-card" id="service-forensic">
        <figure class="svc-figure">
          <img src="assets/img/service-1.webp" alt="노트북과 열린 하드디스크, 깨진 화면의 스마트폰, 돋보기와 되살아나는 폴더 — 디지털 포렌식·복구 일러스트" width="540" height="540" loading="lazy" decoding="async">
        </figure>
        <div class="svc-body">
          <span class="card-num">01 — DIGITAL FORENSICS</span>
          <h3>디지털 포렌식·복구</h3>
          <p>지워졌거나 망가진 데이터를 원래 상태에 가깝게 되살립니다. 제조사 서비스센터에서 복구가 어렵다고 안내받은 기기도 다시 점검합니다.</p>
          <ul>
            <li>휴대폰·PC·노트북 데이터 복구</li>
            <li>삭제·초기화·침수·파손 기기 점검</li>
            <li>기업 증거 수집과 개인 자료 복구</li>
            <li>명정보기술과 함께하는 복구·분석</li>
            <li>건별 견적 — 상대적으로 부담이 적은 영역</li>
          </ul>
          <a class="more" href="#forensic">디지털 포렌식 자세히 {ARROW}</a>
        </div>
      </article>
      <article class="card svc-card" id="service-tscm">
        <figure class="svc-figure">
          <img src="assets/img/service-2.webp" alt="천장 연기감지기 안쪽에 숨은 몰래카메라 렌즈와 신호를 탐지하는 휴대용 탐지 장비 — TSCM 도청·감청·몰래카메라 탐지 일러스트" width="540" height="540" loading="lazy" decoding="async">
        </figure>
        <div class="svc-body">
          <span class="card-num">02 — TSCM</span>
          <h3>TSCM 도청·감청·몰래카메라 탐지</h3>
          <p>주파수 대역과 물리적 은닉 지점을 함께 확인합니다. 결과는 사용 장비, 측정 시간, 점검 항목을 담은 보고서로 제출합니다.</p>
          <ul>
            <li>국정원 과학수사 출신 인력이 직접 점검</li>
            <li>주파수 스펙트럼 측정 + 육안·물리 점검</li>
            <li>오피스텔 20평 1회 기준 약 200만 원</li>
            <li>기업 사무실은 평당 기준 견적</li>
            <li>공공기관·입주자대표회의·전국 출장</li>
          </ul>
          <a class="more" href="#tscm">TSCM 기준과 비용 보기 {ARROW}</a>
        </div>
      </article>
      <article class="card svc-card" id="service-crypto">
        <figure class="svc-figure">
          <img src="assets/img/service-3.webp" alt="지갑에서 이어진 블록들이 화살표로 연결되고 돋보기로 흐름을 추적하는 모습 — 가상자산 추적·회수 일러스트" width="540" height="540" loading="lazy" decoding="async">
        </figure>
        <div class="svc-body">
          <span class="card-num">03 — CRYPTO TRACE</span>
          <h3>가상자산 추적·회수</h3>
          <p>지갑 주소와 트랜잭션 기록을 따라가 자산이 남아 있는지, 이미 빠져나갔는지 판별합니다. 회수 가능성이 있고 법적으로 문제가 없다고 판단되면 정식 절차로 진행합니다.</p>
          <ul>
            <li>지갑·트랜잭션 흐름 분석</li>
            <li>이혼 소송 등 법정 증거용 거래내역 정리</li>
            <li>착수금 + 성공보수(회수 금액의 약 20%)</li>
            <li>회수 불가 판단 시 진행 여부를 먼저 안내</li>
          </ul>
          <a class="more" href="#crypto">가상자산 추적 자세히 {ARROW}</a>
        </div>
      </article>
      <article class="card svc-card" id="service-corporate">
        <figure class="svc-figure">
          <img src="assets/img/service-4.webp" alt="유리빌딩과 방패, 잠긴 서류 폴더, 돋보기 아래 차트 — 기업 리스크 예방관리 일러스트" width="540" height="540" loading="lazy" decoding="async">
        </figure>
        <div class="svc-body">
          <span class="card-num">04 — CORPORATE RISK</span>
          <h3>기업 리스크 예방관리</h3>
          <p>횡령·배임, 주주 간 갈등, 산업기밀 유출은 사고가 난 뒤보다 앞에서 막는 편이 훨씬 적게 듭니다. 내부감사와 증거 수집을 전문 파트너와 함께 진행합니다.</p>
          <ul>
            <li>횡령·배임 내부 조사</li>
            <li>주주 갈등·경영권 분쟁 자료 정리</li>
            <li>산업기밀·영업비밀 유출 대응</li>
            <li>법률·회계 전문 파트너 제휴 대응</li>
          </ul>
          <a class="more" href="#corporate">기업 리스크 자세히 {ARROW}</a>
        </div>
      </article>
      <article class="card svc-card" id="service-factfinding">
        <figure class="svc-figure">
          <img src="assets/img/service-5.webp" alt="카메라와 달력, 시계열 노트, 위치 핀, 발자국 — 배우자 부정행위 사실조사·증거수집 일러스트" width="540" height="540" loading="lazy" decoding="async">
        </figure>
        <div class="svc-body">
          <span class="card-num">05 — FACT-FINDING</span>
          <h3>배우자 부정행위 사실조사·증거수집</h3>
          <p>이혼·상간자 소송에서 실제로 효력을 인정받을 수 있는 사실관계만 적법하게 확인합니다. 위법 수단은 원천 배제하고, 시간·장소·동선과 정황을 사실조사 보고서로 정리해 드립니다.</p>
          <ul>
            <li>배우자 외도·유책 사유 사실확인 조사</li>
            <li>상간자 소송·위자료 청구용 적법 채증</li>
            <li>공개 장소 현장 기록 및 시계열 동선 보고서</li>
            <li>디지털 포렌식·가상자산 추적과 원스톱 연계</li>
            <li>정식 서면 위임계약 및 종결 후 원본 영구 파기</li>
          </ul>
          <a class="more" href="#factfinding">배우자 부정행위 사실조사 자세히 {ARROW}</a>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="sec tscm-band" id="tscm">
  <div class="band-photo" aria-hidden="true"></div>
  <div class="wrap">
    <div class="band-grid">
      <div>
        <span class="sec-kicker">TSCM · Technical Surveillance Counter-Measures</span>
        <h2>TSCM 점검은<br>장비를 대 보는 일이 아닙니다</h2>
        <p style="margin-top:18px;color:var(--muted)">도청·감청 장비는 주파수를 쓰지 않는 경우가 많고, 몰래카메라는 전원과 저장매체가 따로 숨어 있습니다. 그래서 주파수 측정과 물리 점검을 함께 하고, 무엇을 어떻게 확인했는지를 문서로 남깁니다.</p>
        <ul class="band-list">
          <li><span class="n">1</span><span><strong>전문 인력</strong> — 국정원 과학수사 파트에서 평생 점검 업무를 해 온 인력이 직접 참여합니다.</span></li>
          <li><span class="n">2</span><span><strong>주파수 측정</strong> — 상시·간헐적으로 발생하는 신호를 구분해 이상 신호의 위치를 좁혀 갑니다.</span></li>
          <li><span class="n">3</span><span><strong>물리 점검</strong> — 콘센트, 조명, 연기감지기, 벽면과 가구 뒤 등 은닉 가능 지점을 확인합니다.</span></li>
          <li><span class="n">4</span><span><strong>보고서 제출</strong> — 사용 장비, 측정 시간, 점검 항목(체크리스트), 판정과 권고를 기록합니다.</span></li>
          <li><span class="n">5</span><span><strong>전국 출장</strong> — 지방은 등록 업체가 거의 없어 원거리 출장 문의가 많습니다.</span></li>
        </ul>
      </div>
      <div class="doc">
        <h4>정밀 보고서에 들어가는 것</h4>
        <div class="doc-row"><span>점검 개요</span><b>대상·목적·일시</b></div>
        <div class="doc-row"><span>사용 장비</span><b>장비명 · 측정 대역</b></div>
        <div class="doc-row"><span>측정 시간</span><b>구간별 측정 기록</b></div>
        <div class="doc-row"><span>점검 항목</span><b>체크리스트</b></div>
        <div class="doc-row"><span>측정 결과</span><b>발견 지점 · 사진</b></div>
        <div class="doc-row"><span>판정·권고</span><b>정상 / 주의 / 조치</b></div>
        <div class="doc-row"><span>담당자</span><b>확인·서명</b></div>
        <p style="margin:18px 0 0;font-size:13px;color:var(--muted);line-height:1.65">점검 범위와 보고서 분량은 현장 면적과 목적에 따라 달라집니다. 필요한 항목은 상담에서 정합니다.</p>
      </div>
    </div>
  </div>
</section>

<section class="sec sec-alt field-notes" id="field">
  <div class="wrap">
    <div class="sec-head">
      <span class="sec-kicker">Field Records</span>
      <h2>현장에서 실제로 확인하는 지점</h2>
      <p>같은 점검이라도 어디를 어떻게 보느냐에 따라 결과가 달라집니다. 아래는 사무실과 회의실 현장에서 남긴 실제 점검 기록입니다.</p>
    </div>
    <div class="field-grid">
      <figure class="field-card">
        <div class="field-shot">
          <img src="assets/img/field-meeting.webp" alt="회의실에서 휴대용 탐지 장비로 도청·감청 신호를 확인하는 점검 장면" width="700" height="875" loading="lazy" decoding="async">
          <span class="field-num">01</span>
        </div>
        <figcaption>
          <b>회의실·임원실</b>
          <span>상시 동작하는 송신 장비가 있는지 확인합니다.</span>
        </figcaption>
      </figure>
      <figure class="field-card">
        <div class="field-shot">
          <img src="assets/img/field-ceiling.webp" alt="천장 점검구를 열고 조명기구 안쪽 케이블을 점검하는 모습" width="700" height="875" loading="lazy" decoding="async">
          <span class="field-num">02</span>
        </div>
        <figcaption>
          <b>천장·조명</b>
          <span>점검구를 열고 조명기구와 연기감지기 안쪽까지 봅니다.</span>
        </figcaption>
      </figure>
      <figure class="field-card">
        <div class="field-shot">
          <img src="assets/img/field-outlet.webp" alt="콘센트를 분리해 열화상 카메라로 발열과 부착물을 확인하는 장면" width="700" height="875" loading="lazy" decoding="async">
          <span class="field-num">03</span>
        </div>
        <figcaption>
          <b>콘센트·배선</b>
          <span>열화상 카메라로 발열과 부착물을 확인합니다.</span>
        </figcaption>
      </figure>
      <figure class="field-card">
        <div class="field-shot">
          <img src="assets/img/field-analysis.webp" alt="모니터와 노트북으로 주파수 스펙트럼 측정값을 분석하는 모습" width="700" height="875" loading="lazy" decoding="async">
          <span class="field-num">04</span>
        </div>
        <figcaption>
          <b>측정 기록</b>
          <span>스펙트럼 값을 실시간으로 읽어 신호 위치를 좁힙니다.</span>
        </figcaption>
      </figure>
    </div>
    <p class="field-note">사진은 실제 점검 현장에서 촬영한 기록입니다. 현장 사진과 측정값은 점검 보고서에 함께 첨부됩니다.</p>
  </div>
</section>

<section class="sec" id="price">
  <div class="wrap split">
    <div>
      <span class="sec-kicker">Price &amp; Scope</span>
      <h2>비용은 면적과 범위로 정해집니다</h2>
      <p style="margin-top:18px;color:var(--muted)">TSCM은 “한 번 얼마”로만 정해지지 않습니다. 같은 20평이라도 벽체·배선·가구 구성에 따라 확인할 지점이 달라지고, 기업 사무실은 좌석 수와 회의실 수가 비용에 영향을 줍니다. 아래는 기준 예시이고, 확정 견적은 상담에서 안내합니다.</p>
      <div class="notice" style="margin-top:26px">
        <strong>보고서가 필요한 경우</strong>에는 점검 범위를 처음부터 넓게 잡는 편이 낫습니다. 나중에 항목을 추가하면 같은 현장을 두 번 방문해야 하기 때문입니다.
      </div>
    </div>
    <div class="media-panel">
      <h3 style="font-size:19px;margin-bottom:6px">TSCM 기준 비용</h3>
      <p style="font-size:13.5px;color:var(--muted);margin-bottom:10px">아래는 기준 예시이며 현장 조건에 따라 조정됩니다.</p>
      <div class="price-row"><span class="k">오피스텔 20평 · 1회</span><span class="v">약 200만 원</span></div>
      <div class="price-row"><span class="k">기업 사무실</span><span class="v">평당 견적</span></div>
      <div class="price-row"><span class="k">개인 주택·아파트</span><span class="v">면적·구조 기준 견적</span></div>
      <div class="price-row"><span class="k">지방 현장</span><span class="v">출장 일정·이동 비용 별도 협의</span></div>
      <p class="price-note">부가세, 출장 거리, 점검 범위(회의실 수, 층수, 야간 작업 여부)에 따라 달라질 수 있습니다. 상담에서 현장 상황을 확인한 뒤 서면으로 견적을 드립니다.</p>
    </div>
  </div>
</section>

<section class="sec sec-alt" id="forensic">
  <div class="wrap split split-rev">
    <div class="split-media">
      <div class="media-panel">
        <h3 style="font-size:18px;margin-bottom:14px">이런 때 찾으십니다</h3>
        <div class="price-row"><span class="k">실수로 삭제한 사진·연락처·통화기록</span><span class="v">휴대폰</span></div>
        <div class="price-row"><span class="k">초기화·액정 파손·침수로 켜지지 않는 기기</span><span class="v">휴대폰·PC</span></div>
        <div class="price-row"><span class="k">부팅이 안 되는 노트북의 업무 자료</span><span class="v">노트북</span></div>
        <div class="price-row"><span class="k">제조사 서비스센터에서 복구 불가 안내를 받은 기기</span><span class="v">전체</span></div>
        <div class="price-row"><span class="k">회사 자료 유출 정황 확인</span><span class="v">기업</span></div>
        <div class="price-row"><span class="k">기술 협력</span><span class="v">명정보기술</span></div>
        <p class="price-note">복구 가능성은 기기 상태와 데이터 종류에 따라 다릅니다. 점검 후 가능·불가와 예상 기간을 먼저 알려 드리고 진행 여부를 정합니다.</p>
      </div>
    </div>
    <div>
      <span class="sec-kicker">Digital Forensics</span>
      <h2>서비스센터에서 포기한 기기도 다시 봅니다</h2>
      <p style="margin-top:18px;color:var(--muted)">디지털 포렌식은 “지운 것을 되살리는 일”로만 쓰이지 않습니다. 기업에서는 자료가 언제 어떤 경로로 빠져나갔는지 확인하는 데, 개인은 소송·이혼·상속 과정에서 자료를 정리하는 데 쓰입니다. 복구와 분석은 같은 장비와 절차를 공유합니다.</p>
      <ul class="prose" style="max-width:none;font-size:16px;margin-top:22px">
        <li><strong>복구</strong> — 삭제·포맷·손상된 저장매체에서 파일을 추출합니다.</li>
        <li><strong>분석</strong> — 남아 있는 로그·타임라인으로 사용 이력을 정리합니다.</li>
        <li><strong>증거화</strong> — 제출·보관이 가능한 형태로 목록과 해시값을 남깁니다.</li>
        <li><strong>기업 대응</strong> — 내부 유출 정황이 있을 때 열람 범위를 정해 조사합니다.</li>
      </ul>
      <div class="notice" style="margin-top:26px"><strong>기술 협력 — 명정보기술</strong> — 데이터 복구와 디지털 포렌식 분야는 명정보기술과 함께하고 있습니다. 저장매체 종류와 손상 상태에 따라 장비와 복구 절차가 달라지기 때문에, 단독으로 판단하기 어려운 기기는 협력사와 함께 확인한 뒤 결과를 드립니다.</div>
      <a class="btn btn-ghost" href="#consult" style="margin-top:26px">복구 가능 여부 상담하기</a>
    </div>
  </div>
</section>

<section class="sec" id="crypto">
  <div class="wrap split">
    <div>
      <span class="sec-kicker">Crypto Asset Tracing</span>
      <h2>가상자산은 ‘없어졌다’와<br>‘옮겨졌다’가 다릅니다</h2>
      <p style="margin-top:18px;color:var(--muted)">지갑 주소와 트랜잭션은 블록체인에 남습니다. 문제는 그 기록을 읽어 내는 일입니다. 어떤 지갑에서 어떤 지갑으로, 언제, 얼마가 이동했는지 정리하면 자산이 아직 남아 있는지, 이미 거래소를 거쳐 현금화됐는지 판단할 수 있습니다.</p>
      <ul class="prose" style="max-width:none;font-size:16px;margin-top:22px">
        <li><strong>지갑 분석</strong> — 보유 지갑과 거래 흐름을 확인합니다.</li>
        <li><strong>거래내역 정리</strong> — 거래소 자료를 시점·금액·상대방 기준으로 정리합니다.</li>
        <li><strong>회수 판단</strong> — 회수 가능성과 법적 문제 여부를 먼저 검토합니다.</li>
        <li><strong>진행</strong> — 착수금과 성공보수(회수 금액의 약 20%)로 진행합니다.</li>
      </ul>
    </div>
    <div class="split-media">
      <div class="media-panel">
        <span class="report-label" style="color:var(--blue)">CASE</span>
        <h3 style="font-size:18px;margin:14px 0 10px">이혼 소송 · 업비트 거래내역 약 70페이지 분석</h3>
        <p style="font-size:15px;color:var(--muted);line-height:1.75">소송 과정에서 상대 배우자의 거래소 거래내역을 넘겨받아, 입출금 시점과 금액, 연결된 지갑 주소를 정리했습니다. 단순히 “거래가 있었다”가 아니라 <strong>언제 얼마가 어디로 갔는지</strong>를 표로 만들면, 재산 분할 과정에서 확인해야 할 지점이 분명해집니다.</p>
        <div class="notice" style="margin-top:20px"><strong>주의</strong> — 추적 결과는 ‘사실의 정리’입니다. 법적 판단과 소송 전략은 변호사와 함께 정해야 합니다.</div>
      </div>
    </div>
  </div>
</section>

<section class="sec sec-tint" id="corporate">
  <div class="wrap">
    <div class="sec-head">
      <span class="sec-kicker">Corporate Risk</span>
      <h2>사고가 난 뒤의 조사보다, 미리 하는 점검이 훨씬 경제적입니다</h2>
      <p>횡령·배임, 주주 간 갈등, 산업기밀 유출은 한 번 터지면 회수보다 설명에 더 많은 비용이 듭니다. 정기 점검과 내부 통제 기록이 있으면 같은 상황에서 회사의 선택지가 달라집니다.</p>
    </div>
    <div class="feature-grid">
      <div class="feature">
        <div class="ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2 4 6v6c0 5 3.4 9.4 8 10 4.6-.6 8-5 8-10V6l-8-4Z"/><path d="m9 12 2 2 4-4"/></svg></div>
        <h3>횡령·배임 내부 조사</h3>
        <p>자금 흐름과 결재 기록을 정리해 문제 지점을 좁힙니다. 조사 범위는 경영진과 미리 합의해 정합니다.</p>
      </div>
      <div class="feature">
        <div class="ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg></div>
        <h3>주주 갈등·경영권 분쟁</h3>
        <p>주주간계약, 이사회 기록, 자산 변동 내역을 시점별로 정리해 협상과 소송 양쪽에 쓸 수 있게 만듭니다.</p>
      </div>
      <div class="feature">
        <div class="ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg></div>
        <h3>산업기밀·영업비밀 유출</h3>
        <p>반출 정황이 있을 때 기기·계정 기록을 보전하고, 유출 경로와 범위를 확인합니다. 법적 대응은 파트너와 함께합니다.</p>
      </div>
      <div class="feature">
        <div class="ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg></div>
        <h3>전문 파트너 제휴</h3>
        <p>직접 수행하기 어려운 분야는 제휴한 법률·회계·보안 파트너와 함께 대응합니다. 한 창구에서 진행 상황을 정리해 드립니다.</p>
      </div>
      <div class="feature">
        <div class="ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z"/><path d="M14 2v6h6"/><path d="M8 13h8"/><path d="M8 17h5"/></svg></div>
        <h3>정기 보안 점검</h3>
        <p>회의실·임원실 도청 점검과 출입·통신 설비 확인을 주기적으로 진행해 기록으로 남깁니다.</p>
      </div>
      <div class="feature">
        <div class="ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></div>
        <h3>사건 발생 시 초동 대응</h3>
        <p>증거가 사라지기 전에 기기와 기록을 보전하는 순서를 안내합니다. 보전이 먼저, 분석은 그다음입니다.</p>
      </div>
    </div>
  </div>
</section>

<section class="sec sec-alt" id="factfinding">
  <div class="wrap">
    <div class="sec-head">
      <span class="sec-kicker">Fact-Finding · 05</span>
      <h2>사실조사는 ‘결정적 장면’이 아니라,<br>법원이 인정하는 ‘적법한 흐름’을 남기는 일입니다</h2>
      <p>배우자 부정행위 조사는 사진 한 장으로 끝나지 않습니다. 이혼·상간자 소송에서 법원이 실제로 들여다보는 것은 시간과 장소를 따라 쌓인 일관된 정황이며, 가사·유책 사실조사와 이혼 소송 적법 채증, 상간자 소송 증거수집은 모두 그 ‘흐름’을 얼마나 적법하게 남겼는지에서 갈립니다.</p>
    </div>
    <div class="split" style="margin-bottom:56px">
      <div>
        <p style="color:var(--muted)">민법상 이혼 사유인 ‘부정한 행위’와 상간자 위자료 청구 소송에서는 직접적인 장면보다 두 사람의 반복적 만남, 심야 동선, 숙박업소 출입 등 일관된 정황 증거가 중요하게 다뤄집니다.</p>
        <p style="color:var(--muted)">민간조사는 수사기관이 아니어도 공개된 장소에서 사실을 확인하고 기록할 수 있는 합법 영역입니다. 반대로 불법 위치추적기(GPS) 부착, 도청, 계정 해킹으로 모은 자료는 위법수집증거 배제 원칙에 따라 소송에서 쓰이지 못할 뿐 아니라 의뢰인까지 형사처벌(교사범) 위험에 처할 수 있습니다.</p>
        <div class="notice" style="margin-top:24px"><strong>탐정법인 홍익의 원칙</strong> — 일반 탐정 100여 명과 전·현직 정보기관 인력이 현행 실정법을 준수한 공개 범위 내에서만 사실관계를 확인하고, 변호사 검토와 소송에 바로 활용할 수 있는 정밀 사실조사 보고서를 제공합니다.</div>
      </div>
      <div class="media-panel">
        <span class="report-label" style="color:var(--blue)">REPORT</span>
        <h3 style="font-size:19px;margin:14px 0 12px">합법 사실조사 보고서에 담기는 것</h3>
        <div class="price-row"><span class="k">확인 일시·장소</span><span class="v">일자별 기록</span></div>
        <div class="price-row"><span class="k">이동 경로</span><span class="v">시계열 동선</span></div>
        <div class="price-row"><span class="k">현장 기록</span><span class="v">공개 장소 · 적법 범위</span></div>
        <div class="price-row"><span class="k">확인·미확인</span><span class="v">구분 표기</span></div>
        <div class="price-row"><span class="k">원본 자료</span><span class="v">종결 후 영구 파기</span></div>
        <p class="price-note">보고서는 확인된 사실과 확인하지 못한 사항을 구분해 적습니다. 법적 판단과 소송 전략은 변호사와 함께 정합니다.</p>
      </div>
    </div>
    <div class="feature-grid fact-grid">
      <div class="feature">
        <div class="ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2 4 6v6c0 5 3.4 9.4 8 10 4.6-.6 8-5 8-10V6l-8-4Z"/><path d="m9 12 2 2 4-4"/></svg></div>
        <h3>합법 현장 채증</h3>
        <p>공개된 장소에서의 이동 경로, 방문 장소, 반복 접촉 정황을 시간·장소와 함께 기록합니다.</p>
      </div>
      <div class="feature">
        <div class="ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z"/><path d="M14 2v6h6"/><path d="M8 13h8"/><path d="M8 17h5"/></svg></div>
        <h3>시계열 사실조사 보고서</h3>
        <p>확인된 사실과 미확인 사항을 구분해 일자별 타임라인과 원본 자료를 문서화합니다.</p>
      </div>
      <div class="feature">
        <div class="ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v6c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 11v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/></svg></div>
        <h3>기존 서비스 연계</h3>
        <p>필요 시 권한자 동의 기반 디지털 포렌식(삭제 대화 복구) 및 가상자산 추적(은닉 재산 확인)을 한 창구에서 연결합니다.</p>
      </div>
      <div class="feature">
        <div class="ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></div>
        <h3>증거보전 타이밍 안내</h3>
        <p>CCTV 등 7~30일 내 삭제되는 자료는 변호사와 연계해 법원 증거보전신청 절차를 진행할 수 있도록 시점을 맞춥니다.</p>
      </div>
    </div>
    <div class="sec-head" style="margin-top:64px;margin-bottom:24px">
      <span class="sec-kicker">Checklist</span>
      <h2 style="font-size:clamp(24px,2.5vw,32px)">합법 사실조사와 불법 흥신소는 기준부터 다릅니다</h2>
    </div>
    <div class="table-wrap compare-wrap">
      <table class="compare-table">
        <caption class="skip">합법 사실조사와 불법 흥신소 비교</caption>
        <thead><tr><th scope="col">구분</th><th scope="col">탐정법인 홍익 (정식 등록 합법 사실조사)</th><th scope="col">무등록·불법 흥신소</th></tr></thead>
        <tbody>
          <tr><td><strong>조사 방식</strong></td><td data-label="탐정법인 홍익">공개 장소 현장 확인, 시계열 동선 기록, 적법 자료 대조</td><td data-label="무등록·불법 흥신소">차량 GPS 무단 부착, 불법 도청·스파이앱, 계정 해킹</td></tr>
          <tr><td><strong>법적 효력</strong></td><td data-label="탐정법인 홍익">민사·가사 소송 참고 및 입증 자료로 활용 가능</td><td data-label="무등록·불법 흥신소">위법수집증거 배제 및 상대방 역고소 빌미</td></tr>
          <tr><td><strong>의뢰인 안전</strong></td><td data-label="탐정법인 홍익">위법 행위 원천 배제 조항이 담긴 정식 서면 위임계약</td><td data-label="무등록·불법 흥신소">위치정보법·통신비밀보호법 위반 교사범 처벌 위험</td></tr>
          <tr><td><strong>사후 관리</strong></td><td data-label="탐정법인 홍익">보고서 인계 후 보관 데이터 영구 파기</td><td data-label="무등록·불법 흥신소">추가금 요구 및 2차 유출 위험</td></tr>
        </tbody>
      </table>
    </div>
    <div class="hero-actions" style="margin-top:30px">
      <a class="btn btn-primary" href="#consult">배우자 부정행위 사실조사 상담 신청</a>
    </div>
  </div>
</section>

<section class="sec" id="process">
  <div class="wrap">
    <div class="sec-head">
      <span class="sec-kicker">Process</span>
      <h2>의뢰 진행 4단계</h2>
      <p>상담부터 보고서 납품·원본 파기까지 네 단계입니다. 어느 단계에서 멈춰도 그때까지의 결과는 남습니다.</p>
    </div>
    <ol class="proc-steps" aria-label="홍익탐정 의뢰 진행 4단계">
      <li class="proc-step">
        <article class="proc-card">
          <figure class="proc-figure">
            <img src="assets/img/process-step-1.webp" alt="자물쇠가 채워진 봉투와 자물쇠가 달린 서류, 온라인 신청 폼 — 비공개 상담 접수 일러스트" width="540" height="490" loading="lazy" decoding="async">
          </figure>
          <div class="proc-body">
            <span class="proc-badge">STEP 01</span>
            <h3>비공개 상담</h3>
            <p>이메일·온라인 폼으로 상황을 접수합니다. 상담 내용은 외부에 공개되지 않습니다.</p>
          </div>
        </article>
        {PROC_ARROW}
      </li>
      <li class="proc-step">
        <article class="proc-card">
          <figure class="proc-figure">
            <img src="assets/img/process-step-2.webp" alt="서명한 계약서와 만년필, 클립보드 계약서, 견적 체크리스트 — 서면 계약·견적 일러스트" width="540" height="490" loading="lazy" decoding="async">
          </figure>
          <div class="proc-body">
            <span class="proc-badge">STEP 02</span>
            <h3>서면 계약·견적</h3>
            <p>범위·비용·일정을 확정하고, 비밀유지 서면 계약을 작성합니다.</p>
          </div>
        </article>
        {PROC_ARROW}
      </li>
      <li class="proc-step">
        <article class="proc-card">
          <figure class="proc-figure">
            <img src="assets/img/process-step-3.webp" alt="돋보기와 안테나가 달린 탐지 장비, 휴대용 탐지기 — 합법 현장 조사 일러스트" width="540" height="490" loading="lazy" decoding="async">
          </figure>
          <div class="proc-body">
            <span class="proc-badge">STEP 03</span>
            <h3>합법 현장 조사</h3>
            <p>TSCM 도청·몰카 탐지, 디지털 포렌식, 디지털자산 추적, 사실조사를 진행합니다. 모든 과정은 법령 범위를 준수합니다.</p>
          </div>
        </article>
        {PROC_ARROW}
      </li>
      <li class="proc-step">
        <article class="proc-card">
          <figure class="proc-figure">
            <img src="assets/img/process-step-4.webp" alt="끈으로 묶은 공식 보고서와 파쇄기 — 결과 보고서·파기 일러스트" width="540" height="490" loading="lazy" decoding="async">
          </figure>
          <div class="proc-body">
            <span class="proc-badge">STEP 04</span>
            <h3>결과 보고서·파기</h3>
            <p>장비·측정 시간·판정을 기록한 공식 보고서를 납품한 뒤, 원본 자료를 안전하게 파기합니다.</p>
          </div>
        </article>
        {PROC_ARROW}
      </li>
    </ol>
  </div>
</section>

<section class="sec sec-soft" id="vision">
  <div class="wrap">
    <div class="sec-head">
      <span class="sec-kicker">Vision</span>
      <h2>일이 터진 뒤가 아니라,<br>그 전에 막는 탐정</h2>
      <p>홍익이 가려는 방향은 사후 대응이 아니라 사전 리스크 관리입니다. 기술 부문과 휴민트(인적 정보) 부문을 양축으로 세워, 문제가 커지기 전에 확인하고 정리해 주는 탐정법인이 되는 것이 목표입니다.</p>
    </div>
    <div class="split">
      <div class="doc">
        <h4>기술 부문 — TECHNOLOGY</h4>
        <p style="font-size:14.5px;color:var(--muted);line-height:1.75;margin:12px 0 18px">장비와 데이터로 확인하는 영역입니다. 눈에 보이지 않는 신호와 기록을 읽어 냅니다.</p>
        <div class="doc-row"><span>TSCM</span><b>도청·감청·몰래카메라 탐지</b></div>
        <div class="doc-row"><span>디지털 포렌식</span><b>데이터 복구·증거 분석</b></div>
        <div class="doc-row"><span>가상자산</span><b>지갑·거래내역 추적</b></div>
        <div class="doc-row"><span>보안 점검</span><b>회의실·시설 정기 점검</b></div>
      </div>
      <div class="doc">
        <h4>휴민트 부문 — HUMAN INTELLIGENCE</h4>
        <p style="font-size:14.5px;color:var(--muted);line-height:1.75;margin:12px 0 18px">사람을 통해 확인하는 영역입니다. 기록에 남지 않는 사실을 현장에서 확인합니다.</p>
        <div class="doc-row"><span>현장 조사</span><b>탐문·실사</b></div>
        <div class="doc-row"><span>사실 확인</span><b>신원·소재·관계</b></div>
        <div class="doc-row"><span>동향 파악</span><b>조직 내부·시장 정보</b></div>
        <div class="doc-row"><span>인적 정보</span><b>전·현직 정보기관 인력의 경험</b></div>
      </div>
    </div>
    <div class="notice" style="margin-top:44px">
      <strong>사전 리스크 관리</strong> — 점검과 확인을 미리 해 두면, 같은 상황에서 조직이 쓸 수 있는 선택지가 달라집니다. 홍익은 사건이 터진 뒤에 수습하는 탐정이 아니라, 터지기 전에 막아 주는 탐정법인을 지향합니다.
    </div>
    <div class="hero-actions" style="margin-top:34px">
      <a class="btn btn-outline-light btn-lg" href="#consult">사전 리스크 점검 상담</a>
    </div>
  </div>
</section>

<section class="sec sec-alt" id="legal">
  <div class="wrap">
    <div class="sec-head">
      <span class="sec-kicker">Legal &amp; Report</span>
      <h2>점검과 분석의 근거가 되는 법령</h2>
      <p>탐지·분석은 아무 장비나 동원해서 하는 일이 아닙니다. 아래는 현장에서 의뢰인이 가장 자주 묻는 기준과, 그 기준이 되는 조문입니다.</p>
    </div>
    <div class="table-wrap">
      <table>
        <caption class="skip">법적 근거와 실무 의미</caption>
        <thead><tr><th scope="col">구분</th><th scope="col">근거 법령</th><th scope="col">실무에서의 의미</th></tr></thead>
        <tbody>
          <tr><td><strong>불법감청설비탐지업</strong></td><td>통신비밀보호법 제10조의3</td><td>영리를 목적으로 탐지업을 하려면 과학기술정보통신부에 등록해야 하고, 등록은 법인만 할 수 있습니다. 의뢰 전에 업체의 등록 여부를 확인할 수 있습니다.</td></tr>
          <tr><td><strong>감청설비 인가</strong></td><td>통신비밀보호법 제10조</td><td>감청설비의 제조·수입·판매·배포·소지·사용은 인가 대상입니다. 불법 장비를 쓰는 것 자체가 처벌 대상이 됩니다.</td></tr>
          <tr><td><strong>통신사실확인자료</strong></td><td>통신비밀보호법 제13조</td><td>수사기관이 법원 허가를 받아 통신 기록의 열람·제출을 요청하는 절차입니다. 수사 단계의 자료 제공은 이 절차를 따릅니다.</td></tr>
          <tr><td><strong>영상정보처리기기</strong></td><td>개인정보 보호법 제25조</td><td>공개된 장소의 고정형 영상정보처리기기 설치가 제한되고, 화장실·탈의실 등 사생활을 현저히 침해할 우려가 있는 장소의 내부 촬영은 금지됩니다.</td></tr>
          <tr><td><strong>카메라 등 이용 촬영</strong></td><td>성폭력처벌법 제14조</td><td>타인의 신체를 촬영하거나 반포하면 처벌됩니다. 몰래카메라 발견 시 신고와 증거보전 순서를 먼저 안내합니다.</td></tr>
          <tr><td><strong>횡령·배임</strong></td><td>형법 제355조·제356조</td><td>회사 자금·재산 처분과 관련한 형사 문제입니다. 내부감사 자료를 정리할 때 이 구성요건에 맞춰 사실관계를 정리합니다.</td></tr>
          <tr><td><strong>산업기밀 유출</strong></td><td>산업기술의 유출방지 및 보호에 관한 법률</td><td>산업기술의 유출 행위를 처벌합니다. 유출 의심 시 기기·계정 기록을 보전하는 순서가 중요합니다.</td></tr>
          <tr><td><strong>사실조사 업무</strong></td><td>신용정보의 이용 및 보호에 관한 법률</td><td>2020년 개정 이후 정식 사업자등록 법인의 사실조사 업무는 합법 영역에 해당합니다.</td></tr>
          <tr><td><strong>부정행위 기준</strong></td><td>민법 제840조 제1호</td><td>재판상 이혼 및 상간자 위자료 청구에서 요구되는 ‘부정한 행위’ 사실관계 입증 자료로 검토됩니다.</td></tr>
          <tr><td><strong>위치·통신 보호</strong></td><td>위치정보법 · 통신비밀보호법 · 정보통신망법</td><td>무단 위치추적기 설치, 타인 간 대화 녹음, 타인 계정 무단 접속을 엄격히 금지합니다.</td></tr>
        </tbody>
      </table>
    </div>
    <div class="notice" style="margin-top:26px">
      <strong>법령은 개정됩니다.</strong> 위 조문은 2026년 12월 기준이며, 실제 사건에서는 변호사 등 전문가의 검토를 함께 받으시길 권합니다. 본 페이지는 법률 자문이 아닙니다.
    </div>
  </div>
</section>

<section class="sec" id="report-spec">
  <div class="wrap split">
    <div>
      <span class="sec-kicker">Report Standard</span>
      <h2>보고서에 무엇을 적는지가<br>신뢰를 만듭니다</h2>
      <p style="margin-top:18px;color:var(--muted)">“이상 없음” 한 줄로 끝나는 보고서는 나중에 아무것도 증명하지 못합니다. 탐정법인 홍익의 점검 보고서는 <strong>무엇을, 어떤 장비로, 얼마 동안, 어떤 항목을</strong> 확인했는지를 남깁니다. 그래서 같은 건물을 다시 점검할 때 비교가 됩니다.</p>
      <p style="color:var(--muted)">보고서는 공공기관 제출, 아파트 입주자대표회의 공유, 사내 보안 점검 기록, 분쟁 시 자료로 활용할 수 있습니다. 다만 보고서는 ‘점검한 사실’을 증명하는 문서이며, 법원의 감정서를 대신하지는 않습니다.</p>
      <a class="btn btn-primary" href="#consult" style="margin-top:10px">보고서 견본 요청은 상담으로</a>
    </div>
    <div class="media-panel">
      <div class="table-wrap" style="border:0">
        <table style="min-width:0">
          <thead><tr><th scope="col">항목</th><th scope="col">기재 내용</th></tr></thead>
          <tbody>
            <tr><td><strong>사용 장비</strong></td><td>측정 장비명·모델, 측정 대역</td></tr>
            <tr><td><strong>측정 시간</strong></td><td>점검 일시, 구간별 측정 시간, 현장 체류 시간</td></tr>
            <tr><td><strong>점검 항목</strong></td><td>콘센트·조명·통신설비·가구·벽체 등 체크리스트</td></tr>
            <tr><td><strong>측정 결과</strong></td><td>발견 지점, 사진, 신호 세기·주파수 기록</td></tr>
            <tr><td><strong>판정</strong></td><td>정상 / 주의 / 조치 필요</td></tr>
            <tr><td><strong>권고</strong></td><td>재점검 주기, 조치 방법, 추가 확인 사항</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</section>

<section class="sec sec-alt" id="faq">
  <div class="wrap">
    <div class="sec-head center">
      <span class="sec-kicker">FAQ</span>
      <h2>자주 묻는 여섯 가지</h2>
      <p>상담 전에 가장 많이 확인하시는 내용입니다.</p>
    </div>
    <div class="faq">
{FAQ_HTML}
    </div>
  </div>
</section>

<section class="sec" id="consult">
  <div class="wrap consult">
    <div class="consult-copy">
      <span class="sec-kicker">Consultation</span>
      <h2>상담신청은 세 가지만 적으면 됩니다</h2>
      <p>이름, 전화번호, 이메일만 남겨 주세요. 원하시면 상담 분야(디지털 포렌식, TSCM, 가상자산 추적, 기업 리스크, 배우자 부정행위 사실조사)를 고르실 수 있습니다. 무엇을 확인하려는지는 담당자가 전화로 여쭙고 범위와 견적을 정리해 드립니다.</p>
      <ul class="consult-points">
        <li>{CHECK} 신청서를 확인한 담당자가 직접 연락드립니다</li>
        <li>{CHECK} 현장·기기 상황을 듣고 점검 범위를 먼저 확정합니다</li>
        <li>{CHECK} 견적과 일정은 서면으로 정리해 드립니다</li>
        <li>{CHECK} 개인정보는 상담 목적으로만 사용합니다</li>
        <li>{CHECK} 상담 내용은 비밀이 보장됩니다</li>
      </ul>
    </div>
    <div class="form-card">
      <h3>상담 신청</h3>
      <p class="form-sub">아래 세 가지만 적어 주세요. 영업일 기준으로 담당자가 연락드립니다.</p>
      <p class="form-assure"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2 4 6v6c0 5 3.4 9.4 8 10 4.6-.6 8-5 8-10V6l-8-4Z"/><path d="m9 12 2 2 4-4"/></svg><span>걱정 마십시오. <b>비밀은 보장됩니다.</b></span></p>
      <form data-consult action="https://script.google.com/macros/s/AKfycbzUdCHz-QzJ_j--yq1klr6GLsvODcN6lSFvLZ2AtEyr4Tjj36pgZISmFRJFI0fgggoC/exec" method="POST" novalidate>
        <div class="field">
          <label for="name">이름</label>
          <input id="name" name="이름" type="text" placeholder="성함" autocomplete="name" required>
        </div>
        <div class="field">
          <label for="phone">전화번호</label>
          <input id="phone" name="전화번호" type="tel" placeholder="010-0000-0000" autocomplete="tel" inputmode="tel" required>
        </div>
        <div class="field">
          <label for="email">이메일</label>
          <input id="email" name="이메일" type="email" placeholder="name@example.com" autocomplete="email" required>
        </div>
        <div class="field">
          <label for="service">상담 분야</label>
          <select id="service" name="상담 분야">
            <option value="">선택해 주세요</option>
            <option>디지털 포렌식·복구</option>
            <option>TSCM 도청·감청·몰래카메라 탐지</option>
            <option>가상자산 추적·회수</option>
            <option>기업 리스크 예방관리</option>
            <option>배우자 부정행위 사실조사·증거수집</option>
          </select>
        </div>
        <input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
        <input type="hidden" name="subject" value="[홍익탐정] 홈페이지 상담 신청이 접수되었습니다">
        <input type="hidden" name="email" value="">
        <input type="hidden" name="site" value="hongik">
        <input type="hidden" name="form" value="상담 신청">
        <input type="hidden" name="_next" value="https://detec24.kr/thanks/">
        <input type="hidden" name="유입경로" value="">
        <button class="btn btn-primary btn-lg" type="submit">상담 신청하기</button>
        <p class="form-note">상담 접수를 위해 이름·전화번호·이메일을 수집하며, 상담 목적으로만 사용합니다. 자세한 내용은 <a href="{{P}}privacy/">개인정보처리방침</a>을 확인해 주세요.</p>
        <p class="form-status" role="status" aria-live="polite"></p>
      </form>
    </div>
  </div>
</section>

<section class="cta-band">
  <div class="wrap cta-inner">
    <div>
      <h2>먼저 확인하고, 문서로 남기세요</h2>
      <p>점검이 필요한 이유와 범위는 통화에서 정리해 드립니다.</p>
    </div>
    <a class="btn btn-cta-white btn-lg" href="#consult">상담신청</a>
  </div>
</section>
"""
