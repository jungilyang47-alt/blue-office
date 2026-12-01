# Blue Office · 오늘 발행 현황판

매일 여러 채널에 올린 글·영상·카드뉴스를 한 화면에서 보는 모바일 현황판입니다.
정적 HTML/CSS/JS(PWA)라서 GitHub Pages나 Netlify에 그대로 올리면 되고,
안드로이드 크롬에서 **홈 화면에 추가**하면 앱처럼 전체 화면으로 열립니다.

## 구성

| 파일 | 역할 |
| --- | --- |
| `index.html` | 화면(홈·일정·체크 3탭, 상세 시트) — `data.json`을 읽어 렌더링 |
| `data.json` | **현황 데이터. 이 파일만 고치면 화면이 바뀝니다.** |
| `manifest.webmanifest` | PWA 설정(이름·아이콘·테마색·standalone) |
| `sw.js` | 서비스 워커 — 셸은 캐시, `data.json`은 네트워크 우선 |
| `banner.png` / `banner.webp` | 상단 캐릭터 배너 |
| `icon-192.png` / `icon-512.png` / `apple-touch-icon.png` | 앱 아이콘(ㅂ 마크) |

## 데이터 갱신 방법

`data.json`의 `date`, `updated`, `bubble`, `summary`, `channels[].items`, `schedule`, `checks`만
수정하고 커밋·푸시하면 됩니다. `updated`는 ISO 8601(예: `2026-12-01T16:40:00+09:00`).

```json
{
  "account": "1번 jiy4_7",
  "brief": "카드에 보이는 짧은 제목",
  "title": "상세 시트에 보이는 전체 제목",
  "time": "11:36",
  "url": "https://..."
}
```

`summary`의 `tone`은 `green` · `ink` · `gold` · `gray`,
채널 `tone`은 `pink` · `blue` · `green` · `gold`입니다.

## 배포

1. GitHub Pages: Settings → Pages → Source `Deploy from a branch` → `main` / `/ (root)`.
2. Netlify: New site from Git → 저장소 선택 → build command 없음, publish directory `/`.

## 홈 화면에 추가 (안드로이드 크롬)

주소를 연 뒤 메뉴(⋮) → **앱 설치** 또는 **홈 화면에 추가**.
