#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.25 07시 인포크링크 특가 1종·4곳 게시 반영 (새 날짜 기준 오늘 발행 0 → 4건).

- 상품: 액츠 퍼펙트 실내건조 액상세제 일반용, 2.7L, 1개 · 정가 15,900원 → 50% 7,850원
  → 인포크링크 최상단 강조·고정 + 인스타 1번 jiy4_7 릴스 + 인스타 2번 wjddlfdid47 릴스 + 스레드 @wjddlfdid + 스레드 @wjddlfdid47
- 12-21 22:19 지시(직접 사용 후기·불편 해소형 움직이는 고퀄리티 영상) 반영:
  videos 명령으로 생성한 AI 실사형 움직이는 클립 4컷(각 10초) · 32.5초 · 1080×1920 · 30fps · -14.23 LUFS
"""
import json, datetime

IG1 = "https://www.instagram.com/jiy4_7/reel/DhWR9GPBh_Q/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DhWRq0iRYZx/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DhWShpukh5i"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DhWSLTGk647"

p = "data.json"
d = json.load(open(p, encoding="utf-8"))
d["date"] = "12.25"
ch = {c["id"]: c for c in d["channels"]}

# ---- instagram ----
ig = ch["instagram"]
ig["items"] = [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": ("07시 인포크링크 특가 릴스 — 액츠 퍼펙트 실내건조 액상세제 일반용, 2.7L, 1개 · 정가 15,900원 → 50% 7,850원 · "
                  "32.5초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 410자 19줄(문단 10개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "07:32",
        "url": IG1,
    },
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("07시 인포크링크 특가 릴스(1번과 같은 상품·같은 영상) — 액츠 퍼펙트 실내건조 액상세제 일반용, 2.7L, 1개 · 정가 15,900원 → 50% 7,850원 · "
                  "32.5초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 410자 19줄(문단 10개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "07:29",
        "url": IG2,
    },
]
ig["badge"] = str(len(ig["items"]))
ig["note"] = (
    "12.25 — 07시 인포크링크 회차 — 인스타 1번 jiy4_7·2번 wjddlfdid47 모두 오늘의 특가 1종(액츠 퍼펙트 실내건조 액상세제 일반용, 2.7L, 1개)을 같은 쇼츠 영상·같은 캡션으로 게시 · "
    "두 릴스 모두 9:16 원본 1080×1920·30fps, AI 레이블 OFF·FB 공유 OFF, 캡션에 프로필 링크 안내·대가성 문구·해시태그 10, 비로그인 HTTP 200 · "
    "쿠팡 상품 페이지 403 차단으로 파트너스 링크 생성 화면 수치(originPrice 15,900·salesPrice 7,850·discountRate 50)와 상품명·공식 상품 이미지 라벨 표기(실내건조·탈취 99% 시험 기준·3중 탈취·2.7L 일반·드럼 겸용)만 사용, 상품평·배송 문구 제외 · "
    "12-21 22:19 지시 반영한 '직접 사용 후기·불편 해소형' 움직이는 영상(videos 클립 4컷) · 유튜브는 12-20 지시로 미업로드"
)

# ---- threads ----
th = ch["threads"]
th["items"] = [
    {
        "account": "@wjddlfdid",
        "brief": ("액츠 퍼펙트 실내건조 액상세제 일반용, 2.7L, 1개 · 정가 15,900원 → 50% 7,850원 · "
                  "썸네일 1장 먼저 첨부 · 본문 213자 9줄(문단 5개, 외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요.\") · "
                  "첫 댓글에 단축 링크(jKQAkkT3xA)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "07:36",
        "url": TH1,
    },
    {
        "account": "@wjddlfdid47",
        "brief": ("액츠 퍼펙트 실내건조 액상세제 일반용, 2.7L, 1개(1번과 같은 상품) · 정가 15,900원 → 50% 7,850원 · "
                  "썸네일 1장 먼저 첨부 · 본문 213자 9줄(문단 5개, 외부 링크·대가성 문구 없음) · "
                  "첫 댓글에 단축 링크(jKQAkkT3xA)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "07:34",
        "url": TH2,
    },
]
th["badge"] = str(len(th["items"]))
th["note"] = (
    "12.25 07시 회차 — 상품 사진 1장 먼저 첨부 → 본문(외부 링크·대가성 문구 없이 \"구매 링크는 첫 댓글에 남겨둘게요.\") → 첫 댓글에 단축 링크+쿠팡 파트너스 대가성 문구 · "
    "두 계정 모두 같은 상품(액츠 퍼펙트 실내건조 액상세제 일반용, 2.7L, 1개) · 기존 세션 @wjddlfdid47 게시 → 인스타 wjddlfdid 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 경로로 @wjddlfdid 게시 · 두 게시물 비로그인 HTTP 200 확인"
)

# ---- video ----
vd = ch["video"]
vd["items"] = []
vd["badge"] = "0"
vd["note"] = (
    "12.25 — 유튜브 쇼츠·커뮤니티 게시 중단(12-20 일양님 지시 \"유튜브 올리는건 정지해줘\")으로 오늘 유튜브 발행 없음 · "
    "업로드 대기 4건은 기존 초안 그대로(듄: 파트 3 초안 ghdm8G0X-b4 · 굿파트너2 초안 Ba1B_H-kMc4 · 호프 초안 yC-ty9rdyPQ · 크리넥스 초안 PRE-vWzJ-KM) · "
    "오늘 07시 특가 쇼츠(액츠 퍼펙트 실내건조 액상세제 일반용 2.7L×1개 · 32.5초 · 1080×1920 · 30fps · ko-KR-InJoonNeural +12% · -14.23 LUFS · videos 명령으로 생성한 움직이는 실사형 클립 4컷(각 10초) · 말·자막 100% 일치 9구절)는 인스타 릴스로만 게시, 유튜브 미업로드 · "
    "파일 work/inpock-1225/shorts-actz-1225.mp4(경량본 work/inpock-1225/shorts-actz-1225-mobile.mp4 4.2MB)"
)

# ---- naver ----
nv = ch["naver"]
nv["items"] = []
nv["badge"] = "0"
nv["note"] = "12.25 — 오늘 발행 없음 (08:15 카드뉴스·14:00 티스토리 승인글은 각 정기 실행에서 반영 예정)"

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
    "07:32 <b>07시 인포크링크 특가 1종</b> — <b>액츠 퍼펙트 실내건조 액상세제 일반용 2.7L×1개</b> 15,900→<b>50% 7,850원</b>(인포크링크 최상단 강조·고정),",
    "<b>@jiy4_7·@wjddlfdid47 릴스 + 스레드 @wjddlfdid·@wjddlfdid47</b> 4곳 모두 같은 상품으로 공개 · 유튜브는 12-20 지시로 미업로드 · 오늘 <b>4건</b> 발행,",
    "참고 — 업로드 대기 <b>4건</b>(듄: 파트 3 초안 ghdm8G0X-b4 · 굿파트너2 초안 Ba1B_H-kMc4 · 호프 초안 yC-ty9rdyPQ · 크리넥스 초안 PRE-vWzJ-KM)은 아직 공개 전,",
]

d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]})
