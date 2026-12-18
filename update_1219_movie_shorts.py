#!/usr/bin/env python3
"""Blue Office data.json 갱신: 12.19 08시 무나레이션 쇼츠(어벤져스: 둠스데이).
인스타 1번 릴스 공개 완료 → 오늘 7→8건. 유튜브는 업로드가 32~56%에서 멈춰 초안(공개 대기) 상태라 '업로드 대기 1건'으로 표시.
"""
import json, sys, datetime

IG_URL = "https://www.instagram.com/jiy4_7/reel/DhG4S8UBj7P/"
YT_DRAFT = "https://youtube.com/shorts/UVLBUkiPDYU"
IG_TIME = sys.argv[1] if len(sys.argv) > 1 else "08:00"

p = "data.json"
d = json.load(open(p, encoding="utf-8"))

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "8"
    if s.get("label") == "업로드 대기":
        s["value"] = "1"

lines = d["bubble"]["lines"]
if not any("어벤져스" in ln for ln in lines):
    lines[-1] = lines[-1].replace("오늘 <b>7건</b> 발행", "오늘 <b>8건</b> 발행")
    lines.append(
        "08:02 <b>무나레이션 쇼츠 1편</b> — <b>어벤져스: 둠스데이</b> 공식 예고편(마블 스튜디오) · "
        "개봉 3일 만에 <b>147만 돌파</b>(박스오피스 1위) · TTS 없이 자막만 · 인스타 1번 jiy4_7 릴스 공개 · "
        "유튜브 쇼츠는 업로드가 32%에서 멈춰 초안 대기 · 오늘 <b>8건</b> 발행"
    )

for ch in d["channels"]:
    if ch["id"] == "instagram":
        if not any(it.get("url") == IG_URL for it in ch["items"]):
            ch["items"].append({
                "account": "인스타 1번 jiy4_7",
                "brief": "무나레이션 쇼츠 릴스 — 어벤져스: 둠스데이 공식 예고편(마블 스튜디오) · 나레이션 없이 예고편 대사·음향 그대로 + 한글 자막 · 48.4초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · 캡션 596자 15줄(문단 유지)·댓글 유도·프로필 링크 안내·해시태그 10",
                "time": IG_TIME,
                "url": IG_URL,
            })
        ch["badge"] = str(len(ch["items"]))
        ch["note"] = (ch.get("note", "").rstrip(" ·") +
                      " · 08시 무나레이션 쇼츠(어벤져스: 둠스데이) 1번 jiy4_7 릴스 — 공식 예고편 영상+한글 자막, AI 레이블 OFF, 9:16 원본, 비로그인 HTTP 200")
    if ch["id"] == "video":
        if not any(it.get("url") == YT_DRAFT for it in ch["items"]):
            ch["items"].append({
                "account": "유튜브 오늘이슈",
                "brief": "무나레이션 쇼츠 1편 — 어벤져스: 둠스데이 공식 예고편(마블 스튜디오) · 개봉 3일 만에 147만 돌파 · 48.4초 · 1080×1920 · 예고편 원음 -14 LUFS · AI 나레이션 없음 · 제목·설명(#Shorts·프로필 링크 안내·해시태그)·AI 고지 '아니요'·카테고리 영화/애니메이션·공개 설정 저장 · ⚠️ 업로드가 56→32%에서 멈춰 초안 상태(재업로드 필요)",
                "time": "08:05",
                "url": YT_DRAFT,
            })
        ch["badge"] = str(len(ch["items"]))
        ch["note"] = (ch.get("note", "").rstrip(" ·") +
                      " · 08시 무나레이션 쇼츠(어벤져스: 둠스데이) — 마블 스튜디오 공식 예고편 사용, AI 나레이션 없이 자막만. 유튜브 스튜디오 업로더가 두 차례(19MB 56%, 경량 6.8MB 43→32%) 멈춰 공개 실패, 초안만 저장됨 · 경량본 work/shorts-1219-movie/shorts-avengers-1219-light.mp4")

d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("updated", d["updated"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]])
