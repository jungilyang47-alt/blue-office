#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.28 07시 인포크링크 특가 1종·4곳 게시 반영 (새 날짜 12.28 · 오늘 발행 4건)."""
import json, datetime, shutil, os

IG1 = "https://www.instagram.com/jiy4_7/reel/Dhd_7isBp9l/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DheAOB5Rf76/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DheAaEIkm9h"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DheAn4uEts5"

path = "data.json"
if not os.path.exists("data.json.bak_1228_inpock0700"):
    shutil.copy(path, "data.json.bak_1228_inpock0700")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["date"] = "12.28"
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": ("07시 인포크링크 특가 릴스 — 곰곰 새우 볶음밥 (냉동), 300g, 6개 · 정가 21,290원 → 38% 13,180원 · "
                  "37.6초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 445자 19줄(문단 10개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "07:27",
        "url": IG1,
    },
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("07시 인포크링크 특가 릴스(1번과 같은 상품·같은 영상) — 곰곰 새우 볶음밥 (냉동), 300g, 6개 · 정가 21,290원 → 38% 13,180원 · "
                  "37.6초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 445자 19줄(문단 10개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "07:30",
        "url": IG2,
    },
]
ig["badge"] = "2"
ig["note"] = (
    "12.28 — 07:27·07:30 07시 인포크링크 특가 1종(곰곰 새우 볶음밥 (냉동), 300g, 6개 · 정가 21,290원 → 38% 13,180원(100g당 732원) · "
    "37.6초 1080×1920 30fps · videos 명령으로 만든 움직이는 실사형 클립 4컷(각 10초, 성인 남성 1인) · "
    "speech ko-kr-storyteller-1(남성 스토리텔러) 12-27 신규 규칙 첫 적용·1호흡 10구절 개별 생성 · -14.3 LUFS · 자체 합성 로파이 BGM -25dB) "
    "인스타 1번 → 2번 순서로 동일 영상·동일 캡션 게시 · 인포크링크 최상단 강조·고정(link_id 9107731 · 직전 12:30 기모 트레이닝바지 블록 복제→편집 · "
    "썸네일 1080×1080 · 공개 ON), 직전 기모 트레이닝바지 카드(9090240)는 비공개·고정 해제 · "
    "단축 링크 jPPrk1HhYa(302 → lptag=AF2131179 · productId 185917324 · itemId 983874261 · vendorItemId 5510637232) · "
    "쿠팡 상품 페이지열림: 정가 21,290원 · 쿠팡판매가 13,180원(100g당 732원) · 쿠폰할인 1,000원 시 12,180원 · 상품평 123,407개 · '한 달간 1만명 이상 구매' · "
    "로켓프레시 · 전자레인지 조리 가능 · 총 중량 1,800g (골드박스 목록은 와우가 44% 11,860원) · "
    "공개 목록 상단의 새 카드 2개('접어서 보관! 집에서 즐기는 족욕 스파' 9096732 · '손바닥만한데 목·어깨 뭉침 싹 포켓 미니 마사지건' 9092036)는 내 카드가 아니라 손대지 않고 유지 · "
    "세션 시작 시 인스타가 4번 계정(wjddlfdid)으로 열려 있어 게시 전 사이드바 전환으로 jiy4_7→wjddlfdid47 확인 후 게시(4번 오게시 없음)"
)

th = ch["threads"]
th["items"] = [
    {
        "account": "@wjddlfdid",
        "brief": ("곰곰 새우 볶음밥 (냉동), 300g, 6개 · 정가 21,290원 → 38% 13,180원 · "
                  "썸네일 1장 먼저 첨부 · 본문 276자 11줄(문단 6개, 반말투, 외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글에 단축 링크(jPPrk1HhYa)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "07:31",
        "url": TH1,
    },
    {
        "account": "@wjddlfdid47",
        "brief": ("곰곰 새우 볶음밥 (냉동), 300g, 6개(1번과 같은 상품) · 정가 21,290원 → 38% 13,180원 · "
                  "썸네일 1장 먼저 첨부 · 본문 276자 11줄(문단 6개, 반말투, 외부 링크·대가성 문구 없음) · "
                  "첫 댓글에 단축 링크(jPPrk1HhYa)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "07:33",
        "url": TH2,
    },
]
th["badge"] = "2"
th["note"] = (
    "12.28 — 07:31·07:33 07시 인포크링크 특가 1종(곰곰 새우 볶음밥 · 38% 13,180원) 스레드 @wjddlfdid·@wjddlfdid47 — "
    "썸네일 1장 먼저 첨부 → 반말투 본문 276자 6문단(링크 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") → 첫 댓글에 단축 링크(jPPrk1HhYa)+대가성 문구(쿠팡 상품 카드 노출, @wjddlfdid 댓글 07:32 · @wjddlfdid47 댓글 07:34) · "
    "세션 시작 시 스레드 @wjddlfdid 로그인 상태로 게시 후 로그아웃 → threads.com/login 원클릭 로그인(인스타 wjddlfdid47 세션)으로 @wjddlfdid47 게시 · 비로그인 HTTP 200"
)

nv = ch["naver"]
nv["items"] = []
nv["badge"] = "0"
nv["note"] = "12.28 — 오늘 발행 없음(티스토리 승인 관리 14:00 회차 대기) · 애드센스 오늘 이슈 '주의 필요' · 오토 인사이드 '준비 중' 유지"

vd = ch["video"]
vd["items"] = []
vd["badge"] = "0"
vd["note"] = (
    "12.28 — 유튜브 쇼츠·커뮤니티 게시 중단(12-20 일양님 지시 \"유튜브 올리는건 정지해줘\")으로 오늘 유튜브 발행 없음 · "
    "업로드 대기 4건은 기존 초안 그대로(듄: 파트 3 초안 ghdm8G0X-b4 · 굿파트너2 초안 Ba1B_H-kMc4 · 호프 초안 yC-ty9rdyPQ · 크리넥스 초안 PRE-vWzJ-KM) · "
    "07시 특가 쇼츠(곰곰 새우 볶음밥 (냉동), 300g, 6개 · 37.6초 · 1080×1920 · 30fps · speech ko-kr-storyteller-1 첫 적용 · -14.3 LUFS · "
    "videos 명령으로 생성한 움직이는 실사형 클립 4컷(각 10초) · 말·자막 100% 일치 10구절)도 인스타 릴스로만 게시, 유튜브 미업로드 · "
    "파일 work/inpock-1228/shorts-shrimp-friedrice-1228.mp4(경량본 work/inpock-1228/shorts-shrimp-friedrice-1228-mobile.mp4 4.4MB)"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "4"
    if s.get("label") == "업로드 대기":
        s["value"] = "4"
    if s.get("label") == "임시저장":
        s["value"] = "0"

d["bubble"]["lines"] = [
    "07:27 <b>07시 인포크링크 특가 1종</b> — <b>곰곰 새우 볶음밥 (냉동), 300g, 6개</b> 21,290→<b>38% 13,180원</b>(100g당 732원 · 상품평 123,407 · 인포크링크 최상단 강조·고정, 직전 기모 트레이닝바지 카드 비공개),",
    "<b>@jiy4_7·@wjddlfdid47 릴스 + 스레드 @wjddlfdid·@wjddlfdid47</b> 4곳 모두 같은 상품으로 공개(스레드는 반말투 본문·첫 댓글 링크) · 12-27 확정 <b>ko-kr-storyteller-1</b> 목소리 첫 적용(37.6초 · -14.3 LUFS) · 유튜브는 12-20 지시로 미업로드 · 오늘 <b>4건</b> 발행,",
    "참고 — 업로드 대기 <b>4건</b>(듄: 파트 3 초안 ghdm8G0X-b4 · 굿파트너2 초안 Ba1B_H-kMc4 · 호프 초안 yC-ty9rdyPQ · 크리넥스 초안 PRE-vWzJ-KM)은 아직 공개 전",
]

with open(path, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")

print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]})
