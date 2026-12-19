#!/usr/bin/env python3
"""Blue Office data.json 갱신: 12.19 추가 요청 무나레이션 쇼츠 — 굿파트너2 10회 예고.

- 인스타 1번 jiy4_7 릴스 공개: https://www.instagram.com/jiy4_7/reel/DhHSPg3B_Cv/ (비로그인 HTTP 200)
- 유튜브 오늘이슈 쇼츠: 업로드가 11→15→19→23→27→15%로 되돌아가며 멈춰 초안 상태,
  공개 설정 '공개'로 게시를 걸어 둠(업로드·처리가 끝나면 공개로 저장). 초안 링크 Ba1B_H-kMc4.
  2차 모바일본(4.02MB) 재시도는 0%에서 링크 생성 전에 멈춤.

요약: 오늘 발행 14 → 15건 (인스타 공개 1건 추가) · 업로드 대기 1 → 2건 (유튜브 초안 1건 추가)

사용: python3 update_1219_movie_extra.py
"""
import json, datetime

IG_URL = "https://www.instagram.com/jiy4_7/reel/DhHSPg3B_Cv/"
YT_DRAFT = "https://youtube.com/shorts/Ba1B_H-kMc4"
IG_TIME = "11:44"
YT_TIME = "11:47"

p = "data.json"
d = json.load(open(p, encoding="utf-8"))

# 오늘 발행 14 → 15, 업로드 대기 1 → 2
for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = str(int(s["value"]) + 1)      # 14 → 15
    if s.get("label") == "업로드 대기":
        s["value"] = str(int(s["value"]) + 1)      # 1 → 2

for ch in d["channels"]:
    if ch["id"] == "instagram":
        if not any(it.get("url") == IG_URL for it in ch["items"]):
            ch["items"].append({
                "account": "인스타 1번 jiy4_7",
                "brief": ("무나레이션 쇼츠 릴스 — SBS '굿파트너2' 10회 공식 예고편(OC485118165) · 나레이션 없이 예고편 원음 + 한국어 자막 · "
                          "31.6초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                          "캡션 612자 17줄(문단 유지)·댓글 유도·프로필 링크 안내·해시태그 10 · 비로그인 HTTP 200"),
                "time": IG_TIME,
                "url": IG_URL,
            })
        ch["badge"] = str(len(ch["items"]))
        ch["note"] = (ch.get("note", "").rstrip(" ·") +
                      " · 11:44 추가 요청 무나레이션 쇼츠(굿파트너2 10회 예고) 1번 jiy4_7 릴스 — SBS 공식 예고편 영상+한국어 자막, AI 레이블 OFF, 9:16 원본, 비로그인 HTTP 200")
    if ch["id"] == "video":
        if not any(it.get("url") == YT_DRAFT for it in ch["items"]):
            ch["items"].append({
                "account": "유튜브 오늘이슈",
                "brief": ("무나레이션 쇼츠 추가 1편 — SBS '굿파트너2' 10회 공식 예고편(OC485118165, 1080p) · 오늘 밤 10회·9회 시청률 14.2% · "
                          "31.57초 · 1080×1920 · 예고편 원음 -14 LUFS · AI 나레이션 없음 · 제목·설명(#Shorts·프로필 링크 안내·해시태그)·AI 고지 '아니요' · "
                          "⚠️ 업로드가 11→15→19→23→27→15%로 되돌아가며 멈춰 초안 상태(공개 안 됨) · 초안 링크 Ba1B_H-kMc4 · "
                          "공개 설정 '공개'·업로드 완료 시 공개로 저장되도록 예약해 둠 · 2차 모바일 4.02MB 재시도는 0%에서 링크 생성 전 멈춤 · "
                          "폰 전달용 work/shorts-1219-movie-extra/shorts-goodpartner2-1219-mobile.mp4 (4.02MB) · 1차 본편 9.38MB"),
                "time": YT_TIME,
                "url": YT_DRAFT,
            })
        ch["badge"] = str(len(ch["items"]))
        ch["note"] = (ch.get("note", "").rstrip(" ·") +
                      " · 11:47 추가 요청 무나레이션 쇼츠(굿파트너2 10회 예고) — SBS 공식 10회 예고(1080p) 사용, AI 나레이션 없이 한글 자막만. "
                      "유튜브 업로더가 진행률에서 멈췄다 되돌아가 초안 대기(초안 Ba1B_H-kMc4 · 경량본 work/shorts-1219-movie-extra/shorts-goodpartner2-1219-mobile.mp4)")

# --- bubble ---
lines = d["bubble"]["lines"]
if not any("굿파트너2" in ln and "무나레이션" in ln for ln in lines):
    lines.append(
        f"{IG_TIME} <b>추가 요청 무나레이션 쇼츠</b> — <b>굿파트너2</b> 10회 공식 예고편(SBS) · 오늘 밤 9시 50분 10회 · "
        "9회 시청률 <b>14.2%</b>(전 채널 1위) · TTS 없이 예고편 원음+한국어 자막 · "
        "인스타 1번 jiy4_7 릴스 공개 · 유튜브는 업로드 대기 · 오늘 <b>15건</b> 발행"
    )
    lines.append(
        "참고 — <b>굿파트너2</b> 10회 예고 쇼츠는 유튜브 업로더가 11→27→15%로 멈춰 초안 대기 <b>1건</b>(초안 Ba1B_H-kMc4, 공개 설정 '공개'로 예약) · "
        "폰 전달용 경량본 work/shorts-1219-movie-extra/shorts-goodpartner2-1219-mobile.mp4 (4.02MB) · "
        "업로드 대기 합계 <b>2건</b>(듄: 파트 3·굿파트너2)"
    )

d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("updated", d["updated"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]], "| badges:",
      {c["id"]: c.get("badge") for c in d["channels"] if c["id"] in ("video", "instagram")})
