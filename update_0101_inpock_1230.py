#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 01.01 12:30 인포크링크 특가 1종·4곳 게시 반영 (오늘 발행 10→14건, 인스타 2·스레드 2)."""
import json, datetime, shutil, os

IG1 = "https://www.instagram.com/jiy4_7/reel/Dho4dXtBEgm/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/Dho4u_GRHBY/"
TH1 = "https://www.threads.com/@wjddlfdid/post/Dho5PnDkheK"
TH2 = "https://www.threads.com/@wjddlfdid47/post/Dho46BZHcMq"

path = "data.json"
if not os.path.exists("data.json.bak_0101_inpock1230"):
    shutil.copy(path, "data.json.bak_0101_inpock1230")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = ig["items"] + [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": ("12시 30분 인포크링크 특가 릴스 — 바이탈플랜트 인덕션 롤팬 뉴오리지널 그레이 25cm · 정가 399,000원 → 75% 98,000원 · "
                  "37.5초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 429자 18줄(문단 7개)·프로필 링크 안내·대가성 문구·해시태그 9 · 비로그인 HTTP 200"),
        "time": "12:54",
        "url": IG1,
    },
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("12시 30분 인포크링크 특가 릴스(1번과 같은 상품·같은 영상) — 바이탈플랜트 인덕션 롤팬 뉴오리지널 그레이 25cm · 정가 399,000원 → 75% 98,000원 · "
                  "37.5초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 429자 18줄(문단 7개)·프로필 링크 안내·대가성 문구·해시태그 9 · 비로그인 HTTP 200"),
        "time": "12:56",
        "url": IG2,
    },
]
ig["badge"] = str(int(ig.get("badge", "0")) + 2)
ig["note"] = ig.get("note", "") + (
    " · 12:54·12:56 12시 30분 인포크링크 특가 1종(바이탈플랜트 인덕션 롤팬 뉴오리지널 그레이 25cm · 정가 399,000원 → 75% 98,000원) 릴스 게시"
    " · 12시 특가: 37.5초 1080×1920 30fps · videos 명령으로 만든 움직이는 실사형 클립 4컷(각 10초, 40대 남성이 인덕션 롤팬에 삼겹살을 굽고 뚜껑을 열어 확인하고 엄지척하는 장면)"
    " · speech ko-kr-storyteller-1(남성 스토리텔러) 1호흡 10구절 개별 생성 · -14.45 LUFS · 자체 합성 로파이 BGM -25dB · AI 연출 영상 푸터"
    " · 인포크링크 최상단 강조·고정(link_id 9211380 · 직전 깨끗한나라 키친타월 카드 9206531 블록 복제→편집 · 썸네일 1080×1080 · 공개 ON), 직전 키친타월 카드(9206531)는 비공개·고정 해제"
    " · 단축 링크 jWQayaaCw8(302 lptag=AF2131179 · productId 8266336555 · itemId 23819134979 · vendorItemId 86952821688 · 파트너스 화면 originPrice 399,000 · salesPrice 98,000 · discountRate 75 · 골드박스 3번)"
    " · 쿠팡 상품 페이지는 차단돼 파트너스 수치와 공식 상품 이미지·판매자 고시 정보(25cm·인덕션 사용·자동 회전날개·세라믹 코팅)만 사용, 상품평·배송 문구 없음"
    " · 세션 시작 인스타 wjddlfdid47 로그인 상태 → 사이드바 전환으로 jiy4_7 확인 후 게시 → wjddlfdid47 전환 후 게시(4번 wjddlfdid 오게시 없음)"
)

th = ch["threads"]
th["items"] = th["items"] + [
    {
        "account": "@wjddlfdid",
        "brief": ("바이탈플랜트 인덕션 롤팬 뉴오리지널 그레이 25cm · 정가 399,000원 → 75% 98,000원 · "
                  "썸네일 1장 먼저 첨부 · 본문 261자 10줄(문단 4개, 반말투, 외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글에 단축 링크(jWQayaaCw8)+쿠팡 파트너스 대가성 문구 · 비로그인 HTTP 200"),
        "time": "13:00",
        "url": TH1,
    },
    {
        "account": "@wjddlfdid47",
        "brief": ("바이탈플랜트 인덕션 롤팬 뉴오리지널 그레이 25cm(같은 상품) · 정가 399,000원 → 75% 98,000원 · "
                  "썸네일 1장 먼저 첨부 · 본문 261자 10줄(문단 4개, 반말투, 외부 링크·대가성 문구 없음) · "
                  "첫 댓글에 단축 링크(jWQayaaCw8)+쿠팡 파트너스 대가성 문구 · 비로그인 HTTP 200"),
        "time": "12:57",
        "url": TH2,
    },
]
th["badge"] = str(int(th.get("badge", "0")) + 2)
th["note"] = th.get("note", "") + (
    " · 13:00·12:57 12시 30분 인포크링크 특가 1종(바이탈플랜트 인덕션 롤팬 뉴오리지널 그레이 25cm · 75% 98,000원) 스레드 @wjddlfdid·@wjddlfdid47 게시"
    " · 썸네일 1장 먼저 첨부 → 반말투 본문 261자 4문단(링크 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") → 첫 댓글에 단축 링크(jWQayaaCw8)+대가성 문구"
    " · 스레드 @wjddlfdid47 세션으로 먼저 게시 → 인스타 wjddlfdid 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인(@wjddlfdid)으로 게시 · 비로그인 HTTP 200"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "14"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>10건</b> 발행", "오늘 <b>14건</b> 발행")
new_line = (
    "12:54 <b>12:30 인포크링크 특가 1종</b> — <b>바이탈플랜트 인덕션 롤팬 뉴오리지널 그레이, 25cm</b> 399,000→<b>75% 98,000원</b>"
    "(인덕션 사용·자동 회전날개·세라믹 코팅 · 인포크링크 최상단 강조·고정 link_id 9211380, 직전 깨끗한나라 키친타월 카드 9206531 비공개), "
    "<b>@jiy4_7·@wjddlfdid47 릴스 + 스레드 @wjddlfdid·@wjddlfdid47</b> 4곳 모두 같은 상품으로 공개(스레드는 반말투 본문·첫 댓글 링크) · "
    "ko-kr-storyteller-1 목소리(37.5초 · 1080×1920 · -14.5 LUFS) · 쿠팡 상품 페이지 차단 → 파트너스 수치·공식 이미지·판매자 고시 확인값만 사용 · 유튜브는 12-20 지시로 미업로드 · 오늘 <b>14건</b> 발행,"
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
