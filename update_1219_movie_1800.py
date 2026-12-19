#!/usr/bin/env python3
"""Blue Office data.json 갱신: 12.19 18시 무나레이션 쇼츠(쿠팡플레이 '가족계획' 시즌2).

- 인스타 1번 jiy4_7 릴스 공개: https://www.instagram.com/jiy4_7/reel/DhH_7qLsFSn/
- 유튜브 오늘이슈 쇼츠 공개: https://youtube.com/shorts/Bq3BOCFMxvU (게시 2026.12.19, 채널 Shorts 탭 노출·oEmbed 200)
- 오늘 발행 22 → 24건. 업로드 대기 2건(듄: 파트 3·굿파트너2 초안)은 채널 Shorts 목록에 없어 그대로 둔다.

사용: python3 update_1219_movie_1800.py [published|draft] [yt_time] [ig_time]
"""
import json, sys, datetime

IG_URL = "https://www.instagram.com/jiy4_7/reel/DhH_7qLsFSn/"
YT_URL = "https://youtube.com/shorts/Bq3BOCFMxvU"
DRAFT_URL = "https://youtube.com/shorts/Bq3BOCFMxvU"

mode = sys.argv[1] if len(sys.argv) > 1 else "published"
YT_TIME = sys.argv[2] if len(sys.argv) > 2 else "18:32"
IG_TIME = sys.argv[3] if len(sys.argv) > 3 else "18:24"

BASE_TOTAL = 22
BASE_PENDING = 2

p = "data.json"
d = json.load(open(p, encoding="utf-8"))

published = (mode != "draft")
target_yt = YT_URL if published else DRAFT_URL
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
            brief = ("무나레이션 쇼츠 1편 — 쿠팡플레이 '가족계획' 시즌2 공식 메인 예고편(1080p) · 어제(12.18) 1·2화 공개 · "
                     "인지도·시청의향 1위(컨슈머인사이트 12월 3주 차) · 43.5초 · 1080×1920 · 예고편 원음 -14 LUFS · AI 나레이션 없음 · "
                     "제목·설명(#Shorts·프로필 링크 안내·해시태그)·AI 고지 '아니요'·카테고리 영화/애니메이션 · ")
            brief += ("공개 게시 · 채널 Shorts 노출·oEmbed 200 확인" if published else
                      "⚠️ 업로드 후 검사까지 끝났으나 게시 전 상태 · 초안 링크 Bq3BOCFMxvU · 폰 전달용 work/shorts-1219-familyplan2/shorts-familyplan2-1219-mobile.mp4")
            ch["items"].append({
                "account": "유튜브 오늘이슈",
                "brief": brief,
                "time": YT_TIME,
                "url": target_yt,
            })
        ch["badge"] = str(len(ch["items"]))
        ch["note"] = (ch.get("note", "").rstrip(" ·") +
                      " · 18시 무나레이션 쇼츠(가족계획 시즌2) — 쿠팡플레이 공식 메인 예고편(1080p) 사용, AI 나레이션 없이 한글 자막만. " +
                      ("유튜브 쇼츠 공개 완료(채널 Shorts 탭 노출·oEmbed 200)" if published else "유튜브 초안 대기") +
                      " · 업로드 대기 2건(듄: 파트 3·굿파트너2)은 채널 Shorts 목록 미노출 확인")
    if ch["id"] == "instagram":
        if not any(it.get("url") == IG_URL for it in ch["items"]):
            ch["items"].append({
                "account": "인스타 1번 jiy4_7",
                "brief": ("무나레이션 쇼츠 릴스 — 가족계획 시즌2 공식 메인 예고편(쿠팡플레이) · 나레이션 없이 예고편 원음 + 한국어 자막 · 43.5초 · "
                          "1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · 캡션 571자 17줄(문단 유지)·댓글 유도·프로필 링크 안내·해시태그 10"),
                "time": IG_TIME,
                "url": IG_URL,
            })
        ch["badge"] = str(len(ch["items"]))
        ch["note"] = (ch.get("note", "").rstrip(" ·") +
                      " · 18:24 무나레이션 쇼츠(가족계획 시즌2) 1번 jiy4_7 릴스 — 공식 예고편 영상+한국어 자막, AI 레이블 OFF, 9:16 원본, 비로그인 HTTP 200")

lines = d["bubble"]["lines"]
if not any("가족계획" in ln and "무나레이션" in ln for ln in lines):
    yt_txt = "유튜브 오늘이슈 쇼츠 공개" if published else "유튜브는 초안 대기"
    lines.append(
        f"{IG_TIME} <b>18시 무나레이션 쇼츠</b> — <b>가족계획 시즌2</b> 공식 메인 예고편(쿠팡플레이) · 어제 1·2화 공개 · "
        "인지도·시청의향 <b>1위</b>(컨슈머인사이트) · TTS 없이 예고편 원음+한국어 자막 · "
        f"인스타 1번 jiy4_7 릴스 공개 · {yt_txt} · 오늘 <b>{total}건</b> 발행"
    )
    if published:
        lines.append(
            f"참고 — 업로드 대기 <b>{pending}건</b>(듄: 파트 3 초안 ghdm8G0X-b4 · 굿파트너2 초안 Ba1B_H-kMc4)은 채널 Shorts 목록에 없어 "
            "아직 공개 전 · 18시 <b>가족계획 시즌2</b> 쇼츠는 유튜브·인스타 모두 공개 완료"
        )

d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("updated", d["updated"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]], "| mode", mode)
