(function () {
  "use strict";

  /* ---------- mobile nav ---------- */
  var toggle = document.querySelector(".nav-toggle");
  var drawer = document.getElementById("mobile-nav");
  if (toggle && drawer) {
    toggle.addEventListener("click", function () {
      var open = drawer.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    drawer.addEventListener("click", function (e) {
      if (e.target.closest("a")) {
        drawer.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
      }
    });
  }

  /* ---------- footer year ---------- */
  var year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();

  /* ---------- consultation form ----------
     FormSubmit AJAX endpoint (계정 ecoceo32@gmail.com은 이미 활성화됨).
     알림: ecoceo32@gmail.com (기본 수신) + hidt@hidt.co.kr (_cc)
     신청자 확인 메일: 예약 작업이 알림 메일을 감지해 발송한다. */
  var ENDPOINT = "https://formsubmit.co/ajax/ecoceo32@gmail.com";
  var CC = "hidt@hidt.co.kr";
  var TIMEOUT = 45000;

  function onSubmit(e) {
    var form = e.currentTarget;
    if (form.dataset.busy === "1") { e.preventDefault(); return; }
    e.preventDefault();
    var THANKS = form.getAttribute("data-thanks") || "thanks/";

    var status = form.querySelector(".form-status");
    var btn = form.querySelector('button[type="submit"]');
    var label = btn ? btn.textContent : "";
    var name = (form.querySelector('[name="이름"]') || {}).value || "";
    var phone = (form.querySelector('[name="전화번호"]') || {}).value || "";
    var email = (form.querySelector('[name="이메일"]') || {}).value || "";
    var honey = (form.querySelector('[name="_honey"]') || {}).value || "";

    name = name.trim(); phone = phone.trim(); email = email.trim();

    function fail(msg) {
      form.dataset.busy = "0";
      if (btn) { btn.disabled = false; btn.textContent = label; }
      if (status) { status.className = "form-status err"; status.textContent = msg; }
    }

    if (!name || !phone || !email) { fail("이름, 전화번호, 이메일을 모두 입력해 주세요."); return; }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { fail("이메일 주소 형식을 확인해 주세요."); return; }
    if (honey) { fail("전송할 수 없습니다. 잠시 후 다시 시도해 주세요."); return; }

    form.dataset.busy = "1";
    if (status) { status.className = "form-status"; status.textContent = ""; }
    if (btn) { btn.disabled = true; btn.textContent = "전송 중…"; }

    var body = new URLSearchParams();
    body.set("이름", name);
    body.set("전화번호", phone);
    body.set("이메일", email);
    body.set("_replyto", email);
    body.set("_subject", "[홍익탐정] 홈페이지 상담 신청이 접수되었습니다");
    body.set("_template", "table");
    body.set("_captcha", "false");
    body.set("_cc", CC);
    body.set("유입경로", location.pathname);

    var controller = typeof AbortController === "function" ? new AbortController() : null;
    var timer = setTimeout(function () { if (controller) controller.abort(); }, TIMEOUT);

    fetch(ENDPOINT, {
      method: "POST",
      mode: "cors",
      credentials: "omit",
      headers: {
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
        "Accept": "application/json"
      },
      body: body.toString(),
      signal: controller ? controller.signal : undefined
    }).then(function (res) {
      return res.text().then(function (text) {
        var data = null;
        try { data = JSON.parse(text); } catch (err) { data = null; }
        if (res.ok && data && String(data.success) === "true") return true;
        throw new Error("submit_failed");
      });
    }).then(function () {
      clearTimeout(timer);
      window.location.href = THANKS;
    }).catch(function () {
      clearTimeout(timer);
      fail("전송이 지연되고 있습니다. 잠시 후 다시 시도해 주세요. 계속되지 않으면 통화 가능한 시간을 메모해 두셨다가 다시 신청해 주세요.");
    });
  }

  var forms = document.querySelectorAll("form[data-consult]");
  for (var i = 0; i < forms.length; i++) forms[i].addEventListener("submit", onSubmit);

  /* ---------- smooth anchor offset for sticky header ---------- */
  document.querySelectorAll('a[href^="#"]').forEach(function (a) {
    a.addEventListener("click", function (e) {
      var id = a.getAttribute("href");
      if (id.length < 2) return;
      var target = document.querySelector(id);
      if (!target) return;
      e.preventDefault();
      var top = target.getBoundingClientRect().top + window.pageYOffset - 90;
      window.scrollTo({ top: top, behavior: "smooth" });
      history.replaceState(null, "", id);
    });
  });
})();
