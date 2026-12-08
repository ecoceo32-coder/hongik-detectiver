"""홍익탐정 상담 폼 백엔드(Formspree) 로컬 검증 — 실제 메일 발송 없이 요청을 가로챈다.

- 성공 응답(200 {"ok":true}) → /thanks/ 이동
- 실패 응답(422) → 오류 문구, thanks로 가지 않음
- 보내는 필드: subject·email(회신주소)·유입경로 전달, _gotcha·_next 제외
- 클라이언트 검증: 이메일 형식 오류는 전송하지 않음
"""
import functools
import json
import os
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

os.environ["LD_LIBRARY_PATH"] = "/workspace/.cache/cd/root/usr/lib/x86_64-linux-gnu"

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
handler = functools.partial(SimpleHTTPRequestHandler, directory=ROOT)
server = ThreadingHTTPServer(("127.0.0.1", 8793), handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
BASE = "http://127.0.0.1:8793/"
ENDPOINT = "https://formspree.io/f/xkjbgzaq"

results = []


def check(name, ok, detail=None):
    results.append((name, ok, detail))
    print(("PASS " if ok else "FAIL ") + name + ("" if detail is None else " | " + str(detail)))


def fill(page, email="ecoceo32@gmail.com"):
    page.fill("#name", "정주필")
    page.fill("#phone", "010-3306-4218")
    page.fill("#email", email)


with sync_playwright() as p:
    browser = p.chromium.launch()

    # 1) 성공 경로
    ctx = browser.new_context(viewport={"width": 1280, "height": 900}, locale="ko-KR")
    page = ctx.new_page()
    sent = {}

    def ok_handler(route):
        sent["url"] = route.request.url
        sent["body"] = route.request.post_data or ""
        sent["headers"] = route.request.headers
        route.fulfill(status=200, content_type="application/json",
                      headers={"Access-Control-Allow-Origin": "*"},
                      body=json.dumps({"next": "/thanks/", "ok": True}))

    page.route(ENDPOINT + "*", ok_handler)
    page.goto(BASE, wait_until="load", timeout=45000)
    page.wait_for_timeout(500)
    fill(page)
    page.click('form[data-consult] button[type="submit"]')
    page.wait_for_url("**/thanks/", timeout=20000)
    check("성공: /thanks/ 이동", page.url.endswith("/thanks/"), page.url)
    body = sent.get("body", "")
    check("성공: formspree 엔드포인트로 전송", sent.get("url", "").startswith(ENDPOINT), sent.get("url"))
    check("성공: Accept: application/json", "application/json" in sent.get("headers", {}).get("accept", ""),
          sent.get("headers", {}).get("accept"))
    check("성공: subject 필드 전달", "subject=" in body, "")
    check("성공: email 필드(회신주소) 전달", "email=ecoceo32%40gmail.com" in body, "")
    check("성공: 유입경로 전달", "%EC%9C%A0%3C%EA%B2%BD%EB%A1%9C=" in body or "%EC%9C%A0%EC%9E%85%EA%B2%BD%EB%A1%9C=" in body, "")
    check("성공: _gotcha·_next 는 전송 제외", "_gotcha" not in body and "_next" not in body, "")
    ctx.close()

    # 2) 실패 경로
    ctx = browser.new_context(viewport={"width": 1280, "height": 900}, locale="ko-KR")
    page = ctx.new_page()
    page.route(ENDPOINT + "*", lambda route: route.fulfill(
        status=422, content_type="application/json", headers={"Access-Control-Allow-Origin": "*"},
        body=json.dumps({"ok": False, "errors": [{"field": "email", "message": "bad"}]})))
    page.goto(BASE, wait_until="load", timeout=45000)
    page.wait_for_timeout(500)
    fill(page)
    page.click('form[data-consult] button[type="submit"]')
    page.wait_for_timeout(1500)
    note = page.inner_text("form[data-consult] .form-status")
    check("실패: 오류 안내 문구 표시", "전송이 확인되지 않았습니다" in note, note)
    check("실패: thanks 로 가지 않음", page.url.rstrip("/") == BASE.rstrip("/"), page.url)
    ctx.close()

    # 3) 클라이언트 검증 — 잘못된 이메일은 전송하지 않는다
    ctx = browser.new_context(viewport={"width": 1280, "height": 900}, locale="ko-KR")
    page = ctx.new_page()
    posts = []
    page.route(ENDPOINT + "*", lambda route: (posts.append(route.request.url), route.fulfill(
        status=200, content_type="application/json", headers={"Access-Control-Allow-Origin": "*"},
        body=json.dumps({"ok": True}))))
    page.goto(BASE, wait_until="load", timeout=45000)
    page.wait_for_timeout(500)
    fill(page, email="bad-email")
    page.click('form[data-consult] button[type="submit"]')
    page.wait_for_timeout(800)
    note = page.inner_text("form[data-consult] .form-status")
    check("검증: 이메일 형식 오류 문구", "이메일 주소 형식" in note, note)
    check("검증: 잘못된 이메일은 전송 안 함", len(posts) == 0, posts)
    ctx.close()

    browser.close()

server.shutdown()
failed = [r for r in results if not r[1]]
print(f"\n{len(results) - len(failed)}/{len(results)} passed")
sys.exit(1 if failed else 0)
