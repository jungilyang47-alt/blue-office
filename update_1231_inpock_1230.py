#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.31 12:30 인포크링크 특가 1종·4곳 게시 반영 (오늘 발행 10→14건, 인스타 6·스레드 6)."""
import json, datetime, shutil, os

IG1 = "https://www.instagram.com/jiy4_7/reel/DhmTwhHBXpM/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DhmUDHjxRsx/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DhmUX-gkn4x"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DhmUt5iHVOU"

path = "data.json"
if not os.path.exists("data.json.bak_1231_inpock1230"):
    shutil.copy(path, "data.json.bak_1231_inpock1230")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = ig["items"] + [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": ("12시 30분 인포크링크 특가 릴스 — 티피링크 AC1200 와이파이 증폭기 RE305 · 정가 24,900원 → 24% 18,900원 · "
                  "38.0초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 433자 17줄(문단 7개)·프로필 링크 안내·대가성 문구·해시태그 9 · 비로그인 HTTP 200"),
        "time": "12:54",
        "url": IG1,
    },
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("12시 30분 인포크링크 특가 릴스(1번과 같은 상품·같은 영상) — 티피링크 AC1200 와이파이 증폭기 RE305 · 정가 24,900원 → 24% 18,900원 · "
                  "38.0초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 433자 17줄(문단 7개)·프로필 링크 안내·대가성 문구·해시태그 9 · 비로그인 HTTP 200"),
        "time": "12:57",
        "url": IG2,
    },
]
ig["badge"] = str(int(ig.get("badge", "0")) + 2)
ig["note"] = (
    ig["note"] + " · 12:54·12:57 12시 30분 인포크링크 특가 1종(티피링크 AC1200 와이파이 증폭기 RE305 · 정가 24,900원 → 24% 18,900원) 릴스 게시"
    "(38.0초 1080×1920 30fps · videos 명령으로 만든 움직이는 실사형 클립 4컷(각 10초, 40대 남성이 침실에서 끊기는 와이파이에 답답해하고, 벽 콘센트에 증폭기를 꽂고, 방에서 편하게 스마트폰을 보고, 제품을 들어 보임) · "
    "speech ko-kr-storyteller-1(남성 스토리텔러) 1호흡 10구절 개별 생성 · -14.36 LUFS · 자체 합성 로파이 BGM -25dB · AI 연출 영상 푸터) · "
    "인포크링크 최상단 강조·고정(link_id 9191783 · 직전 족저근 신발깔창 카드 9185695 블록 복제→편집 · 썸네일 1080×1080 · 공개 ON), 직전 깔창 카드(9185695)는 비공개·고정 해제 · "
    "단축 링크 jVa5GNA6Qm(302 lptag=AF2131179 · productId 1197787979 · itemId 2181792255 · vendorItemId 95941886906 · 파트너스 화면 originPrice 24,900 · salesPrice 18,900 · discountRate 24 · 골드박스 10번) · "
    "쿠팡 상품 페이지는 차단돼 파트너스 수치와 공식 상품 이미지(흰색 본체·안테나 2개·WPS 버튼·LED·벽 콘센트 직결형 플러그)에서 확인된 사실만 사용, 상품평·배송 문구·커버리지 효능 주장 없음 · "
    "세션 시작 인스타 wjddlfdid47 로그인 상태 → 사이드바 전환으로 jiy4_7 확인 후 게시 → wjddlfdid47 전환 후 게시(4번 wjddlfdid 오게시 없음)"
)

th = ch["threads"]
th["items"] = th["items"] + [
    {
        "account": "@wjddlfdid",
        "brief": ("티피링크 AC1200 와이파이 증폭기 RE305 · 정가 24,900원 → 24% 18,900원 · "
                  "썸네일 1장 먼저 첨부 · 본문 263자 9줄(문단 4개, 반말투, 외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글에 단축 링크(jVa5GNA6Qm)+쿠팡 파트너스 대가성 문구 · 비로그인 HTTP 200"),
        "time": "12:59",
        "url": TH1,
    },
    {
        "account": "@wjddlfdid47",
        "brief": ("티피링크 AC1200 와이파이 증폭기 RE305(같은 상품) · 정가 24,900원 → 24% 18,900원 · "
                  "썸네일 1장 먼저 첨부 · 본문 263자 9줄(문단 4개, 반말투, 외부 링크·대가성 문구 없음) · "
                  "첫 댓글에 단축 링크(jVa5GNA6Qm)+쿠팡 파트너스 대가성 문구 · 비로그인 HTTP 200"),
        "time": "13:02",
        "url": TH2,
    },
]
th["badge"] = str(int(th.get("badge", "0")) + 2)
th["note"] = (
    th["note"] + " · 12:59·13:02 12시 30분 인포크링크 특가 1종(티피링크 AC1200 와이파이 증폭기 RE305 · 24% 18,900원) 스레드 @wjddlfdid·@wjddlfdid47 — "
    "썸네일 1장 먼저 첨부 → 반말투 본문 263자 4문단(링크 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") → 첫 댓글에 단축 링크(jVa5GNA6Qm)+대가성 문구 · "
    "인스타 wjddlfdid 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인(@wjddlfdid)으로 게시 → 다시 인스타 wjddlfdid47 전환 → 스레드 로그아웃 → 원클릭 로그인(@wjddlfdid47)으로 게시 · 비로그인 HTTP 200"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "14"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>10건</b> 발행", "오늘 <b>14건</b> 발행")
new_line = (
    "12:54 <b>12:30 인포크링크 특가 1종</b> — <b>티피링크 AC1200 와이파이 증폭기 RE305</b> 24,900→<b>24% 18,900원</b>"
    "(안테나 2개·WPS 버튼·벽 콘센트 직결형 · 인포크링크 최상단 강조·고정 link_id 9191783, 직전 족저근 신발깔창 카드 9185695 비공개), "
    "<b>@jiy4_7·@wjddlfdid47 릴스 + 스레드 @wjddlfdid·@wjddlfdid47</b> 4곳 모두 같은 상품으로 공개(스레드는 반말투 본문·첫 댓글 링크) · "
    "ko-kr-storyteller-1 목소리(38.0초 · 1080×1920 · -14.4 LUFS) · 쿠팡 상품 페이지 차단 → 파트너스 수치·공식 이미지 확인값만 사용 · 유튜브는 12-20 지시로 미업로드 · 오늘 <b>14건</b> 발행,"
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
