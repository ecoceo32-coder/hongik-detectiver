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
     AJAX POST: 폼 값을 Formspree 엔드포인트(https://formspree.io/f/xkjbgzaq)로 보내고,
     성공 응답({"ok":true})을 받으면 _next(접수 완료 페이지)로 이동한다. 실패하면 폼 아래에
     오류 문구를 보여 주고 다시 누를 수 있게 둔다(두 번째 시도는 브라우저 기본 전송).
       · 알림: ecoceo32@gmail.com — 사이트(Formspree)가 보낸다
       · 신청자 확인 메일: 예약 작업이 알림 메일을 감지해 발송
     자바스크립트가 없어도 action(Formspree)·_next로 전송된다. */
  var FS_AJAX = "https://formspree.io/f/xkjbgzaq";
  var SEND_TIMEOUT = 60000;

  function initConsult(form) {
    var status = form.querySelector(".form-status");
    var btn = form.querySelector('button[type="submit"]');
    var submitLabel = btn ? btn.textContent : "";
    var sending = false;
    var nativeFallback = false;

    function setStatus(kind, text) {
      if (!status) return;
      status.className = "form-status" + (kind ? " " + kind : "");
      status.textContent = text || "";
    }

    function setSending(on) {
      sending = !!on;
      if (!btn) return;
      btn.disabled = !!on;
      btn.textContent = on ? "전송 중…" : submitLabel;
    }

    // 폼에 실제로 담길 값을 그대로 모은다(체크 안 된 항목·제어용 필드 제외)
    function fieldPairs() {
      var pairs = [];
      var els = form.querySelectorAll("input[name], select[name], textarea[name]");
      for (var i = 0; i < els.length; i++) {
        var el = els[i];
        if (el.type === "checkbox" && !el.checked) continue;
        if (el.name === "_gotcha" || el.name === "_next") continue;
        pairs.push([el.name, el.value]);
      }
      return pairs;
    }

    function goThanks() {
      var next = form.querySelector('[name="_next"]');
      window.location.replace(next && next.value ? next.value : "thanks/");
    }

    function submitFailed() {
      nativeFallback = true;
      setSending(false);
      setStatus("err", "전송이 확인되지 않았습니다. 다시 한 번 눌러 주세요. 계속 안 되면 ecoceo32@gmail.com 으로 보내 주세요.");
    }

    function submitByAjax() {
      setSending(true);
      setStatus("ok", "상담 신청을 보내고 있습니다. 잠시만 기다려 주세요.");

      var opts = {
        method: "POST",
        mode: "cors",
        credentials: "omit",
        headers: {
          // 두 헤더 모두 CORS 단순 요청 목록에 있어 preflight가 발생하지 않는다
          "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
          "Accept": "application/json"
        },
        body: new URLSearchParams(fieldPairs()).toString()
      };
      var controller = (typeof AbortController === "function") ? new AbortController() : null;
      var timer = setTimeout(function () { if (controller) controller.abort(); }, SEND_TIMEOUT);
      if (controller) opts.signal = controller.signal;

      fetch(FS_AJAX, opts).then(function (res) {
        return res.text().then(function (text) {
          var data = null;
          try { data = JSON.parse(text); } catch (err) { data = null; }
          if (res.ok && data && (data.ok === true || String(data.success) === "true")) return true;
          throw new Error("submit_failed");
        });
      }).then(function () {
        clearTimeout(timer);
        goThanks();
      }).catch(function () {
        clearTimeout(timer);
        submitFailed();
      });
    }

    form.addEventListener("submit", function (e) {
      if (sending) { e.preventDefault(); return; }

      var nameEl = form.querySelector('[name="이름"]');
      var phoneEl = form.querySelector('[name="전화번호"]');
      var emailEl = form.querySelector('[name="이메일"]');
      var honeyEl = form.querySelector('[name="_gotcha"]');

      var name = (nameEl && nameEl.value || "").trim();
      var phone = (phoneEl && phoneEl.value || "").trim();
      var email = (emailEl && emailEl.value || "").trim();
      var honey = (honeyEl && honeyEl.value || "").trim();

      function fail(msg) {
        e.preventDefault();
        setStatus("err", msg);
        var firstBad = form.querySelector("input:invalid");
        if (firstBad) firstBad.focus();
      }

      if (!name || !phone || !email) { fail("이름, 전화번호, 이메일을 모두 입력해 주세요."); return; }
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { fail("이메일 주소 형식을 확인해 주세요."); return; }
      if (honey) { fail("전송할 수 없습니다. 잠시 후 다시 시도해 주세요."); return; }

      // Formspree는 name="email" 필드의 주소를 알림 메일 Reply-To로 쓴다
      var emailCopy = form.querySelector('input[name="email"]');
      if (emailCopy) emailCopy.value = email;
      var src = form.querySelector('[name="유입경로"]');
      if (src) src.value = location.pathname;

      // 두 번째 시도는 브라우저 기본 전송(Formspree → _next)으로 경로를 바꾼다
      if (nativeFallback) {
        setSending(true);
        setStatus("ok", "상담 신청을 보내고 있습니다. 잠시만 기다려 주세요.");
        return;
      }

      e.preventDefault();
      setStatus("", "");
      submitByAjax();
    });
  }

  var forms = document.querySelectorAll("form[data-consult]");
  for (var i = 0; i < forms.length; i++) initConsult(forms[i]);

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
