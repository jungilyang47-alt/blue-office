#!/usr/bin/env python3
"""Blue Office data.json 갱신: 12.19 10:30 무나레이션 쇼츠(듄: 파트 3).

- 인스타 1번 jiy4_7 릴스 공개: https://www.instagram.com/jiy4_7/reel/DhHMJu7hG_e/
- 유튜브 오늘이슈 쇼츠: 인자로 공개 URL을 주면 공개 반영, 'draft'면 업로드 대기 1건으로 표시.
- 아침 08시 무나레이션 쇼츠(어벤져스: 둠스데이)의 유튜브 1차 업로드분(QEPm6WjHui0)이
  뒤늦게 공개된 것이 확인돼(oEmbed 200, 스튜디오 채널 Shorts 노출·조회수 104회) 초안 표기를 바로잡는다.

사용: python3 update_1219_movie_1030.py <yt_url|draft> [yt_time] [ig_time]
"""
import json, sys, datetime

IG_URL = "https://www.instagram.com/jiy4_7/reel/DhHMJu7hG_e/"
AVENGERS_YT = "https://youtube.com/shorts/QEPm6WjHui0"
AVENGERS_DRAFT_OLD = "https://youtube.com/shorts/UVLBUkiPDYU"
DRAFT1 = "https://youtube.com/shorts/sTIQGE78qXU"
DRAFT2 = "https://youtube.com/shorts/ghdm8G0X-b4"

mode = sys.argv[1] if len(sys.argv) > 1 else "draft"
YT_TIME = sys.argv[2] if len(sys.argv) > 2 else "11:05"
IG_TIME = sys.argv[3] if len(sys.argv) > 3 else "10:50"

p = "data.json"
d = json.load(open(p, encoding="utf-8"))

published = (mode != "draft")
yt_url = None if not published else mode

# 오늘 발행: 기존 12건 + 어벤져스 유튜브 뒤늦은 공개 1건 + 이번 인스타 1건 (+ 이번 유튜브 공개 시 1건)
total = 12 + 1 + 1 + (1 if published else 0)
for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = str(total)
    if s.get("label") == "업로드 대기":
        s["value"] = "0" if published else "1"

# --- video 채널: 어벤져스 초안 표기 바로잡기 ---
for ch in d["channels"]:
    if ch["id"] == "video":
        for it in ch["items"]:
            if it.get("url") == AVENGERS_DRAFT_OLD or "UVLBUkiPDYU" in it.get("url", ""):
                it["url"] = AVENGERS_YT
                it["brief"] = ("무나레이션 쇼츠 1편 — 어벤져스: 둠스데이 공식 예고편(마블 스튜디오) · 개봉 3일 만에 147만 돌파 · "
                               "48.4초 · 1080×1920 · 예고편 원음 -14 LUFS · AI 나레이션 없음 · 제목·설명(#Shorts·프로필 링크 안내·해시태그)·"
                               "AI 고지 '아니요'·카테고리 영화/애니메이션 · ✅ 1차 업로드분이 뒤늦게 공개됨(10:55 확인 · oEmbed 200 · 채널 Shorts 노출·조회수 104회)")
        target_url = yt_url if published else DRAFT2
        if not any(it.get("url") == target_url for it in ch["items"]):
            brief = ("무나레이션 쇼츠 1편 — 듄: 파트 3 공식 파이널 예고편(워너브러더스, 1080p) · 개봉 3일 만에 27만 돌파(박스오피스 2위) · "
                     "49.9초 · 1080×1920 · 예고편 원음 -14 LUFS · AI 나레이션 없음 · 제목·설명(#Shorts·프로필 링크 안내·해시태그)·"
                     "AI 고지 '아니요'·카테고리 영화/애니메이션 · ")
            brief += ("공개 게시 · 채널 Shorts 노출·oEmbed 200 확인" if published else
                      "⚠️ 업로드가 11→18→9%, 모바일 3.8MB 재시도도 28→2%로 되돌아가며 멈춰 초안 상태(공개 안 됨) · 초안 링크 ghdm8G0X-b4(2차·모바일 3.8MB), sTIQGE78qXU(1차·경량 9.8MB) · 공개 설정 '공개'·업로드 완료 시 공개로 저장되도록 예약해 둠 · 폰 전달용 work/shorts-1219-movie-1030/shorts-dune3-1219-mobile.mp4")
            ch["items"].append({
                "account": "유튜브 오늘이슈",
                "brief": brief,
                "time": YT_TIME,
                "url": target_url,
            })
        ch["badge"] = str(len(ch["items"]))
        ch["note"] = (ch.get("note", "").rstrip(" ·") +
                      " · 10:30 무나레이션 쇼츠(듄: 파트 3) — 워너브러더스 공식 파이널 예고편(1080p) 사용, AI 나레이션 없이 한글 자막만. " +
                      ("유튜브 쇼츠 공개 완료(oEmbed 200)" if published else
                       "유튜브 업로더가 진행률에서 멈춰 초안 대기(경량본 work/shorts-1219-movie-1030/shorts-dune3-1219-mobile.mp4)") +
                      " · 아침 어벤져스 쇼츠 유튜브 1차 업로드분(QEPm6WjHui0)은 뒤늦게 공개된 것으로 확인돼 초안 표기를 정정")
    if ch["id"] == "instagram":
        if not any(it.get("url") == IG_URL for it in ch["items"]):
            ch["items"].append({
                "account": "인스타 1번 jiy4_7",
                "brief": ("무나레이션 쇼츠 릴스 — 듄: 파트 3 공식 파이널 예고편(워너브러더스) · 나레이션 없이 예고편 원음 + 한국어 자막 · 49.9초 · "
                          "1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · 캡션 574자 15줄(문단 유지)·댓글 유도·프로필 링크 안내·해시태그 10"),
                "time": IG_TIME,
                "url": IG_URL,
            })
        ch["badge"] = str(len(ch["items"]))
        ch["note"] = (ch.get("note", "").rstrip(" ·") +
                      " · 10:50 무나레이션 쇼츠(듄: 파트 3) 1번 jiy4_7 릴스 — 공식 예고편 영상+한국어 자막, AI 레이블 OFF, 9:16 원본, 비로그인 HTTP 200")

# --- bubble ---
lines = d["bubble"]["lines"]
if not any("듄: 파트 3" in ln and "무나레이션" in ln for ln in lines):
    yt_txt = ("유튜브 오늘이슈 쇼츠 공개 완료" if published else "유튜브는 업로드 대기")
    lines.append(
        f"{IG_TIME} <b>10시 30분 무나레이션 쇼츠</b> — <b>듄: 파트 3</b> 공식 파이널 예고편(워너브러더스) · "
        "개봉 3일 만에 <b>27만 돌파</b>(박스오피스 2위) · TTS 없이 예고편 원음+한국어 자막 · "
        f"인스타 1번 jiy4_7 릴스 공개 · {yt_txt} · 오늘 <b>{total}건</b> 발행"
    )
    lines.append(
        "참고 — 08시 <b>어벤져스: 둠스데이</b> 쇼츠의 유튜브 1차 업로드분(QEPm6WjHui0)이 뒤늦게 공개된 것을 확인(채널 Shorts 노출·조회수 104회) · "
        + ("업로드 대기 <b>0건</b>" if published else "듄: 파트 3 쇼츠는 업로드가 멈춰 초안 대기 <b>1건</b> · 폰 전달용 경량본 work/shorts-1219-movie-1030/shorts-dune3-1219-mobile.mp4")
    )

d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("updated", d["updated"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]], "| mode", mode)
