#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.20 07시 인포크링크 특가 2종·5곳 게시 반영 (오늘 첫 발행 0 → 5건).

- 상품 A: 고산지 재배 당도선별 사과 1.5kg(중과) 1봉 · 정가 23,900원 → 54% 10,890원 (100g당 726원꼴)
  → 유튜브 쇼츠(오늘이슈) + 인스타 1번 jiy4_7 릴스 + 스레드 @wjddlfdid
- 상품 B: 다우니 초고농축 호텔 컬렉션 섬유유연제 미스티크 리필 4.1L 1개 · 정가 22,900원 → 21% 17,900원 (리터당 4,366원꼴)
  → 인스타 2번 wjddlfdid47 릴스 + 스레드 @wjddlfdid47

요약: 오늘 발행 5건 (유튜브 1 + 인스타 2 + 스레드 2).
"""
import json, datetime

IG1 = "https://www.instagram.com/jiy4_7/reel/DhJY2paOZVY/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DhJZFh1xuer/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DhJZOisEmNw"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DhJZhXyk6Ye"
YT = "https://youtube.com/shorts/Qe05XdplVHY"

p = "data.json"
d = json.load(open(p, encoding="utf-8"))

d["date"] = "12.20"
ch = {c["id"]: c for c in d["channels"]}

# ---- instagram ----
ig = ch["instagram"]
ig["items"] = [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": ("07시 인포크링크 특가 릴스 A — 고산지 재배 당도선별 사과 1.5kg(중과) 1봉 · 정가 23,900원 → 54% 10,890원(100g당 726원꼴) · "
                  "36.5초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 434자·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "07:24",
        "url": IG1,
    },
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("07시 인포크링크 특가 릴스 B — 다우니 초고농축 호텔 컬렉션 섬유유연제 미스티크 리필 4.1L 1개 · 정가 22,900원 → 21% 17,900원(리터당 4,366원꼴) · "
                  "36.4초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 423자·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "07:26",
        "url": IG2,
    },
]
ig["badge"] = str(len(ig["items"]))
ig["note"] = (
    "12.20 — 07시 인포크링크 회차 — 상품 A(고산지 재배 당도선별 사과 1.5kg)는 1번 jiy4_7, 상품 B(다우니 호텔 컬렉션 미스티크 4.1L)는 2번 wjddlfdid47로 서로 다른 제품 릴스 · "
    "두 릴스 모두 9:16 원본 1080×1920·30fps, AI 레이블 OFF·FB 공유 OFF, 캡션에 프로필 링크 안내·대가성 문구·해시태그 10, 비로그인 HTTP 200 · "
    "쿠팡 상품 페이지가 오늘도 '사용권한이 없습니다'(403)로 차단돼 상품평 수·배송 문구는 넣지 않고 파트너스 확인값·계산값만 사용"
)

# ---- threads ----
th = ch["threads"]
th["items"] = [
    {
        "account": "@wjddlfdid",
        "brief": ("고산지 재배 당도선별 사과 1.5kg 1봉 · 정가 23,900원 → 54% 10,890원(100g당 726원꼴) · "
                  "본문 212자 5문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요\") · "
                  "첫 댓글에 단축 링크(jCxAstgVJk)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "07:29",
        "url": TH1,
    },
    {
        "account": "@wjddlfdid47",
        "brief": ("다우니 초고농축 호텔 컬렉션 섬유유연제 미스티크 리필 4.1L 1개 · 정가 22,900원 → 21% 17,900원(리터당 4,366원꼴) · "
                  "본문 251자 5문단(외부 링크·대가성 문구 없음) · "
                  "첫 댓글에 단축 링크(jCxBZMZByC)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "07:31",
        "url": TH2,
    },
]
th["badge"] = str(len(th["items"]))
th["note"] = (
    "12.20 07시 회차 — 상품 사진 1장 먼저 첨부 → 본문(외부 링크·대가성 문구 없이 \"구매 링크는 첫 댓글에 남겨둘게요\") → 첫 댓글에 단축 링크+쿠팡 파트너스 대가성 문구 · "
    "@wjddlfdid47 전환은 인스타 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 경로로 처리 · 두 게시물 비로그인 HTTP 200 확인"
)

# ---- video ----
vd = ch["video"]
vd["items"] = [
    {
        "account": "유튜브 오늘이슈",
        "brief": ("07시 인포크링크 특가 쇼츠 A — 고산지 재배 당도선별 사과 1.5kg(중과) 1봉 · 정가 23,900원 → 54% 10,890원(100g당 726원꼴) · "
                  "36.5초 · 1080×1920 · 30fps · ko-KR-InJoonNeural +12% · -14.25 LUFS · AI 연출컷 4장+쿠팡 상품 이미지 · "
                  "제목·설명(#Shorts·프로필 링크 안내·대가성 문구·해시태그 10)·AI 고지 '아니요' · 고정 댓글 확인(@iyJung님이 고정함) · 채널 Shorts 목록·RSS 최상단 공개 · oEmbed 200"),
        "time": "07:23",
        "url": YT,
    }
]
vd["badge"] = str(len(vd["items"]))
vd["note"] = (
    "12.20 — 07시 인포크링크 특가 쇼츠 1편(고산지 재배 당도선별 사과 1.5kg) — 유튜브 스튜디오 공개 게시(제목·설명 #Shorts·프로필 링크 안내·대가성 문구·해시태그 10개, AI 고지 '아니요'), "
    "고정 댓글 \"제품 정보와 특가 링크는 채널 프로필 링크에서 확인하세요!\" · 비로그인 HTTP 200·RSS 최신 항목 확인 · "
    "경량본 work/inpock-1220c/shorts-apple-1220-mobile.mp4 (2.74MB)"
)

# ---- naver ----
nv = ch["naver"]
nv["items"] = []
nv["badge"] = "0"
nv["note"] = "12.20 — 오늘 발행 없음"

# ---- summary ----
for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "5"
    if s.get("label") == "임시저장":
        s["value"] = "0"

# ---- bubble ----
d["bubble"]["lines"] = [
    "07:23 <b>07시 인포크링크 특가 2종</b> — <b>고산지 당도선별 사과 1.5kg</b> 23,900→<b>54% 10,890원</b>(100g당 726원꼴 · 유튜브 쇼츠·@jiy4_7·@wjddlfdid),",
    "<b>다우니 호텔 컬렉션 미스티크 리필 4.1L</b> 22,900→<b>21% 17,900원</b>(리터당 4,366원꼴 · @wjddlfdid47 릴스·스레드) · 5곳 모두 공개(유튜브 고정 댓글 포함) · 오늘 <b>5건</b> 발행",
]

d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]})
