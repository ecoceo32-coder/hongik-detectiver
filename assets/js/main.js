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
     네이티브 POST 방식: 폼이 formsubmit.co/ecoceo32@gmail.com 으로 직접 전송되고,
     처리 후 _next(접수 완료 페이지)로 돌아온다.
       · 알림: ecoceo32@gmail.com + hidt@hidt.co.kr(_cc) — 사이트가 동시 발송
       · 신청자 확인 메일: 예약 작업이 알림 메일을 감지해 발송
     자바스크립트는 검증과 _replyto·유입경로 채우기만 담당한다(스크립트가 없어도 전송된다). */
  function onSubmit(e) {
    var form = e.currentTarget;
    if (form.dataset.busy === "1") { e.preventDefault(); return; }

    var status = form.querySelector(".form-status");
    var btn = form.querySelector('button[type="submit"]');
    var name = (form.querySelector('[name="이름"]') || {}).value || "";
    var phone = (form.querySelector('[name="전화번호"]') || {}).value || "";
    var email = (form.querySelector('[name="이메일"]') || {}).value || "";
    var honey = (form.querySelector('[name="_honey"]') || {}).value || "";

    name = name.trim(); phone = phone.trim(); email = email.trim();

    function fail(msg) {
      if (status) { status.className = "form-status err"; status.textContent = msg; }
      var firstBad = form.querySelector("input:invalid");
      if (firstBad) firstBad.focus();
    }

    if (!name || !phone || !email) { e.preventDefault(); fail("이름, 전화번호, 이메일을 모두 입력해 주세요."); return; }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { e.preventDefault(); fail("이메일 주소 형식을 확인해 주세요."); return; }
    if (honey) { e.preventDefault(); fail("전송할 수 없습니다. 잠시 후 다시 시도해 주세요."); return; }

    if (status) { status.className = "form-status"; status.textContent = ""; }
    var reply = form.querySelector('[name="_replyto"]');
    if (reply) reply.value = email;
    var src = form.querySelector('[name="유입경로"]');
    if (src) src.value = location.pathname;

    form.dataset.busy = "1";
    if (btn) btn.textContent = "전송 중…";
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
