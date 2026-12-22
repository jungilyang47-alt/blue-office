#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.23 07시 인포크링크 특가 1종·4곳 게시 반영 (새 날짜 기준 오늘 발행 0 → 4건).

- 상품: 센카 퍼펙트 휩 프레시 클렌징 폼, 100g, 3개 · 정가 26,400원 → 45% 14,400원 (개당 4,800원꼴)
  → 인포크링크 최상단 강조·고정 + 인스타 1번 jiy4_7 릴스 + 인스타 2번 wjddlfdid47 릴스 + 스레드 @wjddlfdid + 스레드 @wjddlfdid47
- 12-21 22:19 지시(직접 사용 후기·불편 해소형 움직이는 고퀄리티 영상) 반영:
  videos 명령으로 생성한 AI 실사형 움직이는 클립 4컷(각 10초) · 29.1초 · 1080×1920 · 30fps · -14.17 LUFS
"""
import json, datetime

IG1 = "https://www.instagram.com/jiy4_7/reel/DhRHLLCpoNo/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DhRG5BrR7Sy/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DhRHpBxkqYu"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DhRHba4kyJp"

p = "data.json"
d = json.load(open(p, encoding="utf-8"))
d["date"] = "12.23"
ch = {c["id"]: c for c in d["channels"]}

# ---- instagram ----
ig = ch["instagram"]
ig["items"] = [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": ("07시 인포크링크 특가 릴스 — 센카 퍼펙트 휩 프레시 클렌징 폼 100g, 3개 · 정가 26,400원 → 45% 14,400원(개당 4,800원꼴) · "
                  "29.1초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 452자 21줄(문단 8개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "07:22",
        "url": IG1,
    },
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("07시 인포크링크 특가 릴스(1번과 같은 상품·같은 영상) — 센카 퍼펙트 휩 프레시 클렌징 폼 100g, 3개 · 정가 26,400원 → 45% 14,400원(개당 4,800원꼴) · "
                  "29.1초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 452자 21줄(문단 8개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "07:19",
        "url": IG2,
    },
]
ig["badge"] = str(len(ig["items"]))
ig["note"] = (
    "12.23 — 07시 인포크링크 회차 — 인스타 1번 jiy4_7·2번 wjddlfdid47 모두 오늘의 특가 1종(센카 퍼펙트 휩 프레시 클렌징 폼 100g, 3개)을 같은 쇼츠 영상·같은 캡션으로 게시 · "
    "두 릴스 모두 9:16 원본 1080×1920·30fps, AI 레이블 OFF·FB 공유 OFF, 캡션에 프로필 링크 안내·대가성 문구·해시태그 10, 비로그인 HTTP 200 · "
    "쿠팡 상품 페이지 403 차단으로 파트너스 링크 생성 화면 수치(정가 26,400원·45% 14,400원)와 상품명·이미지 표기(Fresh·uji green tea·100g) 및 공개 판매처 제품 설명(우지 녹차·화이트 코쿤 에센스, 촘촘한 거품)만 사용, 상품평·배송 문구 제외 · "
    "12-21 22:19 지시 반영한 '직접 사용 후기·불편 해소형' 움직이는 영상(videos 클립 4컷) · 유튜브는 12-20 지시로 미업로드"
)

# ---- threads ----
th = ch["threads"]
th["items"] = [
    {
        "account": "@wjddlfdid",
        "brief": ("센카 퍼펙트 휩 프레시 클렌징 폼 100g, 3개 · 정가 26,400원 → 45% 14,400원(개당 4,800원꼴) · "
                  "썸네일 1장 먼저 첨부 · 본문 326자 13줄(문단 6개, 외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요\") · "
                  "첫 댓글에 단축 링크(jHwn806T2i)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "07:26",
        "url": TH1,
    },
    {
        "account": "@wjddlfdid47",
        "brief": ("센카 퍼펙트 휩 프레시 클렌징 폼 100g, 3개(1번과 같은 상품) · 정가 26,400원 → 45% 14,400원(개당 4,800원꼴) · "
                  "썸네일 1장 먼저 첨부 · 본문 326자 13줄(문단 6개, 외부 링크·대가성 문구 없음) · "
                  "첫 댓글에 단축 링크(jHwn806T2i)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "07:24",
        "url": TH2,
    },
]
th["badge"] = str(len(th["items"]))
th["note"] = (
    "12.23 07시 회차 — 상품 사진 1장 먼저 첨부 → 본문(외부 링크·대가성 문구 없이 \"구매 링크는 첫 댓글에 남겨둘게요\") → 첫 댓글에 단축 링크+쿠팡 파트너스 대가성 문구 · "
    "두 계정 모두 같은 상품(센카 퍼펙트 휩 프레시 클렌징 폼 100g, 3개) · @wjddlfdid47 은 기존 세션으로 게시 → 인스타 wjddlfdid 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 경로로 @wjddlfdid 게시 · 두 게시물 비로그인 HTTP 200 확인"
)

# ---- video ----
vd = ch["video"]
vd["items"] = []
vd["badge"] = "0"
vd["note"] = (
    "12.23 — 유튜브 쇼츠·커뮤니티 게시 중단(12-20 일양님 지시 \"유튜브 올리는건 정지해줘\")으로 오늘 유튜브 발행 없음 · "
    "업로드 대기 4건은 기존 초안 그대로(듄: 파트 3 초안 ghdm8G0X-b4 · 굿파트너2 초안 Ba1B_H-kMc4 · 호프 초안 yC-ty9rdyPQ · 크리넥스 초안 PRE-vWzJ-KM) · "
    "오늘 07시 특가 쇼츠(센카 퍼펙트 휩 프레시 클렌징 폼 100g×3개 · 29.1초 · 1080×1920 · 30fps · ko-KR-InJoonNeural +12% · -14.17 LUFS · videos 명령으로 생성한 움직이는 실사형 클립 4컷(각 10초) · 말·자막 100% 일치 9구절)는 인스타 릴스로만 게시, 유튜브 미업로드 · "
    "파일 work/inpock-1223a/shorts-senka-1223.mp4(경량본 work/inpock-1223a/shorts-senka-1223-mobile.mp4 4.7MB)"
)

# ---- naver ----
nv = ch["naver"]
nv["items"] = []
nv["badge"] = "0"
nv["note"] = "12.23 — 오늘 발행 없음 (08:15 카드뉴스·14:00 티스토리 승인글은 각 정기 실행에서 반영 예정)"

# ---- summary ----
for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "4"
    if s.get("label") == "업로드 대기":
        s["value"] = "4"
    if s.get("label") == "임시저장":
        s["value"] = "0"

# ---- bubble ----
d["bubble"]["lines"] = [
    "07:22 <b>07시 인포크링크 특가 1종</b> — <b>센카 퍼펙트 휩 프레시 클렌징 폼 100g×3개</b> 26,400→<b>45% 14,400원</b>(개당 4,800원꼴 · 인포크링크 최상단 강조·고정),",
    "<b>@jiy4_7·@wjddlfdid47 릴스 + 스레드 @wjddlfdid·@wjddlfdid47</b> 4곳 모두 같은 상품으로 공개 · 유튜브는 12-20 지시로 미업로드 · 오늘 <b>4건</b> 발행,",
    "참고 — 업로드 대기 <b>4건</b>(듄: 파트 3 초안 ghdm8G0X-b4 · 굿파트너2 초안 Ba1B_H-kMc4 · 호프 초안 yC-ty9rdyPQ · 크리넥스 초안 PRE-vWzJ-KM)은 아직 공개 전,",
]

d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]})
