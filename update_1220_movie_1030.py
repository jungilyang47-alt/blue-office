#!/usr/bin/env python3
"""Blue Office data.json 갱신: 12.20 10시 30분 무나레이션 쇼츠(영화 '호프').

- 인스타 1번 jiy4_7 릴스 공개: https://www.instagram.com/jiy4_7/reel/DhJxIPzh20r/
- 유튜브 오늘이슈 쇼츠: 업로드가 계속 멈춰 공개 안 됨 → 초안(비공개) 링크 yC-ty9rdyPQ
  (모바일 4.36MB 시도에서 링크 생성·비공개 저장 확인, 업로드 24%에서 멈춤 · 이후 1080p 경량 13.2MB·540p 2.06MB·360p 0.96MB 시도도 100% 뒤 '링크 생성 중'에서 멈춤)
- 오늘 발행 9 → 10건, 업로드 대기 2 → 3건.
"""
import json, sys, datetime

IG_URL = "https://www.instagram.com/jiy4_7/reel/DhJxIPzh20r/"
DRAFT_URL = "https://youtube.com/shorts/yC-ty9rdyPQ"

mode = sys.argv[1] if len(sys.argv) > 1 else "draft"
YT_TIME = sys.argv[2] if len(sys.argv) > 2 else "11:07"
IG_TIME = sys.argv[3] if len(sys.argv) > 3 else "10:54"

BASE_TOTAL = 9
BASE_PENDING = 2

p = "data.json"
d = json.load(open(p, encoding="utf-8"))

published = (mode == "published")
target_yt = "https://youtube.com/shorts/" + (sys.argv[4] if len(sys.argv) > 4 else "yC-ty9rdyPQ") if published else DRAFT_URL
total = BASE_TOTAL + 1 + (1 if published else 0)
pending = BASE_PENDING + (0 if published else 1)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = str(total)
    if s.get("label") == "업로드 대기":
        s["value"] = str(pending)

for ch in d["channels"]:
    if ch["id"] == "video":
        if not any(it.get("url") == target_yt for it in ch["items"]):
            brief = ("무나레이션 쇼츠 1편 — 영화 '호프'(HOPE, 2026) 공식 인터내셔널 메인 예고편(플러스엠 엔터테인먼트 X, 1080p) · "
                     "나홍진 감독 · 황정민·조인성·정호연 · 12월 9일 넷플릭스 공개 · 대한민국 영화 TOP 10 1위(12.19~20) · "
                     "44.4초 · 1080×1920 · 예고편 원음 -14 LUFS · AI 나레이션 없음 · "
                     "제목·설명(#Shorts·프로필 링크 안내·해시태그)·AI 고지 '아니요'·카테고리 영화/애니메이션 · ")
            brief += ("공개 게시 · 채널 Shorts 노출·oEmbed 200 확인" if published else
                      "⚠️ 업로드가 계속 멈춰 공개 안 됨 · 초안(비공개) 링크 yC-ty9rdyPQ · 유튜브 업로드가 11%·24%·52%에서 멈추고 100% 뒤에도 '링크 생성 중'에서 정지(5회 시도 · 1080p 13.2MB → 720p 4.36MB → 540p 2.06MB → 360p 0.96MB) · "
                      "폰 전달용 work/shorts-1220-hope/shorts-hope-1220-mobile.mp4 (4.36MB, 720×1280) · "
                      "제목은 work/shorts-1220-hope/yt_title.txt")
            ch["items"].append({
                "account": "유튜브 오늘이슈",
                "brief": brief,
                "time": YT_TIME,
                "url": target_yt,
            })
        ch["badge"] = str(len(ch["items"]))
        ch["note"] = (ch.get("note", "").rstrip(" ·") +
                      " · 10:30 무나레이션 쇼츠(영화 '호프') — 플러스엠 공식 인터내셔널 메인 예고편(1080p), AI 나레이션 없이 한국어 자막만. " +
                      ("유튜브 쇼츠 공개 완료(채널 Shorts 탭 노출·oEmbed 200)" if published else
                       "유튜브는 업로드가 계속 멈춰 초안 대기(초안 링크 yC-ty9rdyPQ · 공개 안 됨 · 폰 전달용 work/shorts-1220-hope/shorts-hope-1220-mobile.mp4 4.36MB)") +
                      " · 업로드 대기 " + str(pending) + "건(듄: 파트 3·굿파트너2·호프 초안)")
    if ch["id"] == "instagram":
        if not any(it.get("url") == IG_URL for it in ch["items"]):
            ch["items"].append({
                "account": "인스타 1번 jiy4_7",
                "brief": ("무나레이션 쇼츠 릴스 — 영화 '호프' 공식 인터내셔널 메인 예고편(플러스엠) · 나레이션 없이 예고편 원음 + 한국어 자막 · 44.4초 · "
                          "1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · 캡션 675자 17줄(문단 유지)·댓글 유도·프로필 링크 안내·해시태그 10"),
                "time": IG_TIME,
                "url": IG_URL,
            })
        ch["badge"] = str(len(ch["items"]))
        ch["note"] = (ch.get("note", "").rstrip(" ·") +
                      " · 10:54 무나레이션 쇼츠(영화 '호프') 1번 jiy4_7 릴스 — 공식 예고편 영상+한국어 자막, AI 레이블 OFF, 9:16 원본, 비로그인 HTTP 200")

lines = d["bubble"]["lines"]
if not any("호프" in ln and "무나레이션" in ln for ln in lines):
    yt_txt = "유튜브 오늘이슈 쇼츠 공개" if published else "유튜브는 업로드 멈춤으로 초안 대기(공개 안 됨)"
    lines.append(
        f"{IG_TIME} <b>10시 30분 무나레이션 쇼츠</b> — 영화 <b>호프</b>(나홍진·황정민·조인성) 공식 인터내셔널 메인 예고편 · "
        "12월 9일 넷플릭스 공개 · 대한민국 영화 TOP 10 <b>1위</b> · 청룡영화상 최우수작품상 · TTS 없이 예고편 원음+한국어 자막 · "
        f"인스타 1번 jiy4_7 릴스 공개 · {yt_txt} · 오늘 <b>{total}건</b> 발행"
    )
    if not published:
        lines.append(
            f"참고 — 업로드 대기 <b>{pending}건</b>(듄: 파트 3 초안 ghdm8G0X-b4 · 굿파트너2 초안 Ba1B_H-kMc4 · <b>호프</b> 초안 yC-ty9rdyPQ)은 아직 공개 전 · "
            "호프는 유튜브 업로드가 11~24%에서 멈추고 100% 뒤에도 '링크 생성 중'에서 정지해 초안으로 남음 · "
            "폰 전달용 경량본 work/shorts-1220-hope/shorts-hope-1220-mobile.mp4 (4.36MB)"
        )

d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("updated", d["updated"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]], "| mode", mode)
