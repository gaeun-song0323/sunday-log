#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""sunday-log/index.html 을 아이폰 웹앱(PWA)·웹사이트용으로 변환해 같은 폴더의 index.html 을 만든다.
   (head 의 PWA 메타, 안전 영역 CSS, 서비스 워커 등록만 더하고 앱 로직은 그대로 둔다.)"""
import io, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'index.html')
OUT = os.path.join(HERE, 'index.html')

html = io.open(SRC, encoding='utf-8').read()

# ---------- 1. head: PWA 메타 ----------
old_head_start = html.index('<meta name="viewport"')
old_head_end = html.index('<link rel="apple-touch-icon" href="assets/icon-192.png">')
old_head_end = html.index('\n', old_head_end) + 1

new_head = '''<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no, viewport-fit=cover">
<meta name="theme-color" content="#FAF6EE">
<meta name="description" content="주일 설교를 다섯 칸으로 남기고 해마다 쌓아 가는 개인 설교 노트, SundayLog">
<!-- 아이폰 홈 화면에 추가(웹앱) · GitHub Pages -->
<link rel="manifest" href="./manifest.json">
<link rel="apple-touch-icon" sizes="180x180" href="./apple-touch-icon.png">
<link rel="icon" type="image/png" sizes="192x192" href="./icon-192.png">
<link rel="icon" type="image/png" sizes="512x512" href="./icon-512.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="SundayLog">
<meta name="application-name" content="SundayLog">
<meta name="format-detection" content="telephone=no">
<title>SundayLog</title>
'''
html = html[:old_head_start] + new_head + html[old_head_end:]

# ---------- 2. 안전 영역(좌우 포함) CSS ----------
old_root = '''  --safe-t:env(safe-area-inset-top,0px);
  --safe-b:env(safe-area-inset-bottom,0px);'''
new_root = '''  --safe-t:env(safe-area-inset-top,0px);
  --safe-b:env(safe-area-inset-bottom,0px);
  --safe-l:env(safe-area-inset-left,0px);
  --safe-r:env(safe-area-inset-right,0px);'''
assert old_root in html
html = html.replace(old_root, new_root, 1)

old = ".arch-top{padding:calc(18px + var(--safe-t)) 22px 0}"
new = ".arch-top{padding:calc(18px + var(--safe-t)) calc(22px + var(--safe-r)) 0 calc(22px + var(--safe-l))}"
assert old in html
html = html.replace(old, new, 1)

old = "  padding:calc(10px + var(--safe-t)) 14px 10px;border-bottom:1px solid rgba(228,218,200,.7);"
new = "  padding:calc(10px + var(--safe-t)) calc(14px + var(--safe-r)) 10px calc(14px + var(--safe-l));\n  border-bottom:1px solid rgba(228,218,200,.7);"
assert old in html
html = html.replace(old, new, 1)

old = "  padding:8px 10px calc(8px + var(--safe-b));"
new = "  padding:8px calc(10px + var(--safe-r)) calc(8px + var(--safe-b)) calc(10px + var(--safe-l));"
assert old in html
html = html.replace(old, new, 1)

old = ".detail-wrap{padding:22px 24px 0}"
new = ".detail-wrap{padding:calc(22px + var(--safe-t)) calc(24px + var(--safe-r)) 0 calc(24px + var(--safe-l))}"
assert old in html
html = html.replace(old, new, 1)

# 표지 아래쪽 그라데이션: 새 표지(인물 아래 빈 여백) 위에서 SERMON JOURNAL·SundayLog 글자가 또렷하게
old = "linear-gradient(to bottom, rgba(250,246,238,.55) 0%, rgba(250,246,238,0) 18%, rgba(250,246,238,0) 52%, rgba(250,246,238,.72) 82%, var(--paper) 100%)"
new = "linear-gradient(to bottom, rgba(250,246,238,.55) 0%, rgba(250,246,238,0) 18%, rgba(250,246,238,0) 46%, rgba(250,246,238,.50) 66%, rgba(250,246,238,.88) 82%, var(--paper) 100%)"
assert old in html
html = html.replace(old, new, 1)

# 홈 화면 표지 위쪽 안전 영역(상태 표시줄과 겹치지 않게)
old = ".screen{display:none;padding-bottom:calc(88px + var(--safe-b))}"
new = ".screen{display:none;padding-bottom:calc(88px + var(--safe-b));padding-left:var(--safe-l);padding-right:var(--safe-r)}"
assert old in html
html = html.replace(old, new, 1)

# ---------- 3. 서비스 워커 등록 ----------
old = '''})();
</script>'''
new = '''})();
</script>
<script>
/* 웹(GitHub Pages)으로 열었을 때만 오프라인 캐시를 붙인다. 홈 화면 앱에서도 그대로 동작. */
if ('serviceWorker' in navigator && /^https?:$/.test(location.protocol)) {
  window.addEventListener('load', function () {
    navigator.serviceWorker.register('./sw.js').catch(function () { /* 등록이 안 되어도 앱은 그대로 쓸 수 있다 */ });
  });
}
</script>'''
assert html.count(old) == 1
html = html.replace(old, new, 1)

io.open(OUT, 'w', encoding='utf-8').write(html)
print('wrote', OUT, len(html), 'bytes')
