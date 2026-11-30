# SundayLog — 웹 · 아이폰 홈 화면 앱

`sunday-log/index.html`(안드로이드 앱과 같은 한 장짜리 웹 앱)을 그대로 쓰면서
아이폰 사파리에서 **홈 화면에 추가**해 앱처럼 쓰고, GitHub Pages 로 어디서나 접속할 수 있게 만든 버전입니다.

    https://gaeun-song0323.github.io/sunday-log/

## 아이폰에 설치하기 (한 번만)

1. **사파리**로 위 주소를 연다. (카카오톡·인스타 등 앱 안 브라우저에서는 홈 화면 추가가 안 됩니다.)
2. 아래쪽 **공유 버튼(□↑)** → 목록을 내려 **‘홈 화면에 추가’** → 오른쪽 위 **추가**.
3. 홈 화면의 **SundayLog** 아이콘으로 연다. 주소창 없이 앱처럼 열리고, 한 번 열어 두면 비행기 모드에서도 열립니다.

## 구성

| 파일 | 역할 |
|---|---|
| `index.html` | 앱 본체 (CSS·JS 포함, 바깥 요청 없음). 기능 로직은 `sunday-log/index.html` 과 같습니다. |
| `build_web.py` | `../index.html` 을 웹용으로 변환해 이 폴더의 `index.html` 을 다시 만듭니다. |
| `manifest.json` | 앱 이름·아이콘·standalone 표시 (홈 화면 앱 설정) |
| `apple-touch-icon.png` | iOS 홈 화면 아이콘 180×180 |
| `icon-192.png` · `icon-512.png` · `icon-maskable-512.png` | 안드로이드·PWA 아이콘 |
| `assets/cover.jpg` | 표지 일러스트 |
| `sw.js` | 오프라인 캐시(네트워크 우선, 실패 시 캐시) |
| `.nojekyll` | GitHub Pages 가 파일을 그대로 올리도록 |
| `push_to_pages.sh` | 이 폴더를 `gaeun-song0323/sunday-log` 저장소 `main` 에 올립니다. |

## 다시 올리기

    sh sunday-log/web/push_to_pages.sh

`../index.html` 을 고쳤다면 먼저 웹 버전을 다시 만듭니다.

    python3 sunday-log/web/build_web.py

## 기록에 대해

- 기록은 **그 기기의 브라우저(localStorage, 키 `sundaylog.v1`)** 에만 저장되고 서버·저장소에는 올라가지 않습니다.
- 사파리에서 **‘방문 기록 및 웹사이트 데이터 지우기’** 를 하거나 홈 화면 앱을 지우면 기록도 사라집니다.
  아카이브 우측 상단 **↑ → 기록 내보내기** 로 JSON 백업을 남기고, 새 기기에서는 **기록 가져오기** 로 되살리세요.
- 아이폰 웹앱 기록과 안드로이드 APK 기록은 저장 위치가 달라 자동으로 넘어가지 않습니다. JSON 으로 옮깁니다.
- 알림은 없습니다(웹앱 한정). 앱을 열어 둔 동안만 화면이 살아 있습니다.
