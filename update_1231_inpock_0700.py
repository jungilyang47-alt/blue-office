#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.31 07:00 인포크링크 특가 1종·4곳 게시 반영 (오늘 발행 1→5건, 인스타 2·스레드 2)."""
import json, datetime, shutil, os

IG1 = "https://www.instagram.com/jiy4_7/reel/DhltxdehqpH/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DhluGmGxuX8/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DhluWprEqo8"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DhlupFSE8lP"

path = "data.json"
if not os.path.exists("data.json.bak_1231_inpock0700"):
    shutil.copy(path, "data.json.bak_1231_inpock0700")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = ig["items"] + [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": ("07시 인포크링크 특가 릴스 — 깔창 남자 여성 족저근 푹신한 신발깔창 2개 세트(그레이) · 정가 39,600원 → 76% 9,310원(개당 약 4,655원꼴) · "
                  "39.0초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 428자 18줄(문단 7개)·프로필 링크 안내·대가성 문구·해시태그 9 · 비로그인 HTTP 200"),
        "time": "07:23",
        "url": IG1,
    },
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("07시 인포크링크 특가 릴스(1번과 같은 상품·같은 영상) — 깔창 남자 여성 족저근 푹신한 신발깔창 2개 세트 · 정가 39,600원 → 76% 9,310원 · "
                  "39.0초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 428자 18줄(문단 7개)·프로필 링크 안내·대가성 문구·해시태그 9 · 비로그인 HTTP 200"),
        "time": "07:25",
        "url": IG2,
    },
]
ig["badge"] = str(int(ig.get("badge", "0")) + 2)
ig["note"] = (
    "12.31 — 07:23·07:25 07시 인포크링크 특가 1종(깔창 남자 여성 족저근 푹신한 신발깔창 2개 세트 · 정가 39,600원 → 76% 9,310원 · 개당 약 4,655원꼴) 릴스 게시 "
    "(39.0초 1080×1920 30fps · videos 명령으로 만든 움직이는 실사형 클립 4컷(각 10초, 40대 남성이 현관에서 발바닥을 주무르고, 쿠션 깔창을 운동화에 넣고, 아파트 단지를 편하게 걷고, 깔창 두 개를 들어 보임) · "
    "speech ko-kr-storyteller-1(남성 스토리텔러) 1호흡 10구절 개별 생성 · -14.3 LUFS · 자체 합성 로파이 BGM -25dB · AI 연출 영상 푸터) · "
    "인포크링크 최상단 강조·고정(link_id 9185695 · 직전 조지아 저당라떼 카드 9164987 블록 복제→편집 · 썸네일 1080×1080 · 공개 ON), 직전 조지아 카드(9164987)는 비공개·고정 해제 · "
    "단축 링크 jUNAQSrGJo(302 lptag=AF2131179 · productId 8940083030 · itemId 26142754880 · vendorItemId 93136832312 · 파트너스 화면 originPrice 39,600 · salesPrice 9,310 · discountRate 76 · 골드박스 7번) · "
    "쿠팡 상품 페이지는 차단돼 파트너스 수치와 공식 상품 이미지(2개 세트·허니콤 쿠션·메쉬·통기 구멍)에서 확인된 사실만 사용, 상품평·배송 문구 없음 · "
    "세션 시작 인스타가 4번 wjddlfdid로 열려 있어 사이드바 전환으로 jiy4_7 → wjddlfdid47 확인 후 게시(4번 wjddlfdid 오게시 없음)"
)

th = ch["threads"]
th["items"] = th["items"] + [
    {
        "account": "@wjddlfdid",
        "brief": ("깔창 남자 여성 족저근 푹신한 신발깔창 2개 세트 · 정가 39,600원 → 76% 9,310원 · "
                  "썸네일 1장 먼저 첨부 · 본문 247자 10줄(문단 4개, 반말투, 외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글에 단축 링크(jUNAQSrGJo)+쿠팡 파트너스 대가성 문구 · 비로그인 HTTP 200"),
        "time": "07:27",
        "url": TH1,
    },
    {
        "account": "@wjddlfdid47",
        "brief": ("깔창 남자 여성 족저근 푹신한 신발깔창 2개 세트(같은 상품) · 정가 39,600원 → 76% 9,310원 · "
                  "썸네일 1장 먼저 첨부 · 본문 247자 10줄(문단 4개, 반말투, 외부 링크·대가성 문구 없음) · "
                  "첫 댓글에 단축 링크(jUNAQSrGJo)+쿠팡 파트너스 대가성 문구 · 비로그인 HTTP 200"),
        "time": "07:30",
        "url": TH2,
    },
]
th["badge"] = str(int(th.get("badge", "0")) + 2)
th["note"] = (
    "12.31 — 07:27·07:30 07시 인포크링크 특가 1종(깔창 남자 여성 족저근 푹신한 신발깔창 2개 세트 · 76% 9,310원) 스레드 @wjddlfdid·@wjddlfdid47 — "
    "썸네일 1장 먼저 첨부 → 반말투 본문 247자 4문단(링크 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") → 첫 댓글에 단축 링크(jUNAQSrGJo)+대가성 문구 · "
    "처음 @wjddlfdid 로그인 상태로 게시 → 스레드 로그아웃 → threads.com/login 원클릭 로그인(@wjddlfdid47)으로 게시 · 비로그인 HTTP 200"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "5"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>1건</b> 발행", "오늘 <b>5건</b> 발행")
new_line = (
    "07:23 <b>07시 인포크링크 특가 1종</b> — <b>깔창 남자 여성 족저근 푹신한 신발깔창 2개 세트(그레이)</b> 39,600→<b>76% 9,310원</b>"
    "(개당 약 4,655원꼴 · 허니콤 쿠션·메쉬·통기 구멍 · 인포크링크 최상단 강조·고정 link_id 9185695, 직전 조지아 저당라떼 카드 9164987 비공개), "
    "<b>@jiy4_7·@wjddlfdid47 릴스 + 스레드 @wjddlfdid·@wjddlfdid47</b> 4곳 모두 같은 상품으로 공개(스레드는 반말투 본문·첫 댓글 링크) · "
    "ko-kr-storyteller-1 목소리(39.0초 · 1080×1920 · -14.3 LUFS) · 쿠팡 상품 페이지 차단 → 파트너스 수치·공식 이미지 확인값만 사용 · 유튜브는 12-20 지시로 미업로드 · 오늘 <b>5건</b> 발행,"
)
if len(lines) >= 1 and lines[-1].startswith("참고"):
    lines.insert(len(lines) - 1, new_line)
else:
    lines.append(new_line)

with open(path, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")

print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]}, "| items:", {c["id"]: len(c.get("items", [])) for c in d["channels"]})
