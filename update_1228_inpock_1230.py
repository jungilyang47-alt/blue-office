#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.28 12:30 인포크링크 특가 1종·4곳 게시 반영 (오늘 발행 8→12건, 인스타 4→6·스레드 4→6)."""
import json, datetime, shutil, os

IG1 = "https://www.instagram.com/jiy4_7/reel/DhemWqKspku/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DhemqnBxuXB/"
TH1 = "https://www.threads.com/@wjddlfdid/post/Dhenar2klL0"
TH2 = "https://www.threads.com/@wjddlfdid47/post/Dhem6XkDMuc"

path = "data.json"
if not os.path.exists("data.json.bak_1228_inpock1230"):
    shutil.copy(path, "data.json.bak_1228_inpock1230")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = ig["items"] + [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": ("12시 30분 인포크링크 특가 릴스 — 파워에이드 제로, 600ml, 20개 · 정가 29,400원 → 36% 18,600원(100ml당 155원·한 병 930원꼴) · "
                  "38.2초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 445자 19줄(문단 10개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "13:03",
        "url": IG1,
    },
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("12시 30분 인포크링크 특가 릴스(1번과 같은 상품·같은 영상) — 파워에이드 제로, 600ml, 20개 · 정가 29,400원 → 36% 18,600원 · "
                  "38.2초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 445자 19줄(문단 10개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "13:06",
        "url": IG2,
    },
]
ig["badge"] = str(int(ig.get("badge", "0")) + 2)
ig["note"] = (
    ig["note"] + " · 13:03·13:06 12시 30분 인포크링크 특가 1종(파워에이드 제로, 600ml, 20개 · 정가 29,400원 → 36% 18,600원(100ml당 155원 · 한 병 930원꼴) · "
    "38.2초 1080×1920 30fps · videos 명령으로 만든 움직이는 실사형 클립 4컷(각 10초, 성인 남성 1인 · 냉장고에서 꺼내 얼음 컵에 따르고 마시고 엄지척) · "
    "speech ko-kr-storyteller-1(남성 스토리텔러) 1호흡 10구절 개별 생성 · -14.3 LUFS · 자체 합성 로파이 BGM -25dB) "
    "인스타 1번 → 2번 순서로 동일 영상·동일 캡션 게시 · 인포크링크 최상단 강조·고정(link_id 9114362 · 직전 07시 곰곰 새우 볶음밥 블록 9107731 복제→편집 · 썸네일 1080×1080 · 공개 ON), "
    "직전 곰곰 카드(9107731)는 비공개·고정 해제 · 단축 링크 jQc1616qnA(302 → lptag=AF2131179 · productId 7168704316 · itemId 15509101 · vendorItemId 90861125615) · "
    "쿠팡 상품 페이지 열림: 정가 29,400원 · 일반할인가 36% 18,600원(100ml당 155원 · 1,000원 웰컴백 쿠폰 1회 적용 표시) · 상품평 24,006개 · '한 달간 8,000명 이상 구매' · "
    "내일(화) 12/29 도착 · 소비기한 2027-08-30 이후 · 전해질 음료 (골드박스 목록은 49% 14,890원 와우 가입 쿠폰가) · "
    "공개 목록 상단의 새 카드 '버튼 하나로 캔이 스르륵 원터치 전동 캔오프너' 9110217 등 내 카드가 아닌 카드는 손대지 않고 유지 · "
    "세션 시작 시 인스타가 wjddlfdid47로 열려 있어 게시 전 사이드바 전환으로 jiy4_7→wjddlfdid47 확인 후 게시"
)

th = ch["threads"]
th["items"] = th["items"] + [
    {
        "account": "@wjddlfdid47",
        "brief": ("파워에이드 제로, 600ml, 20개 · 정가 29,400원 → 36% 18,600원 · "
                  "썸네일 1장 먼저 첨부 · 본문 263자 11줄(문단 6개, 반말투, 외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글에 단축 링크(jQc1616qnA)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "13:07",
        "url": TH2,
    },
    {
        "account": "@wjddlfdid",
        "brief": ("파워에이드 제로, 600ml, 20개(1번과 같은 상품) · 정가 29,400원 → 36% 18,600원 · "
                  "썸네일 1장 먼저 첨부 · 본문 263자 11줄(문단 6개, 반말투, 외부 링크·대가성 문구 없음) · "
                  "첫 댓글에 단축 링크(jQc1616qnA)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "13:12",
        "url": TH1,
    },
]
th["badge"] = str(int(th.get("badge", "0")) + 2)
th["note"] = (
    th["note"] + " · 13:07·13:12 12시 30분 인포크링크 특가 1종(파워에이드 제로 · 36% 18,600원) 스레드 @wjddlfdid47·@wjddlfdid — "
    "썸네일 1장 먼저 첨부 → 반말투 본문 263자 6문단(링크 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") → 첫 댓글에 단축 링크(jQc1616qnA)+대가성 문구(쿠팡 상품 카드 노출, "
    "@wjddlfdid47 댓글 13:09 · @wjddlfdid 댓글 13:13) · 세션 시작 시 스레드 @wjddlfdid47 로그인 상태로 게시 후 로그아웃 → 인스타 wjddlfdid 전환 → threads.com/login 원클릭 로그인으로 @wjddlfdid 게시 · 비로그인 HTTP 200"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "12"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>8건</b> 발행", "오늘 <b>12건</b> 발행")
new_line = (
    "13:03 <b>12시 30분 인포크링크 특가 1종</b> — <b>파워에이드 제로, 600ml, 20개</b> 29,400→<b>36% 18,600원</b>"
    "(100ml당 155원 · 한 병 930원꼴 · 상품평 24,006 · 인포크링크 최상단 강조·고정, 직전 곰곰 새우 볶음밥 카드 비공개), "
    "<b>@jiy4_7·@wjddlfdid47 릴스 + 스레드 @wjddlfdid·@wjddlfdid47</b> 4곳 모두 같은 상품으로 공개(스레드는 반말투 본문·첫 댓글 링크) · "
    "ko-kr-storyteller-1 목소리(38.2초 · -14.3 LUFS) · 유튜브는 12-20 지시로 미업로드 · 오늘 <b>12건</b> 발행,"
)
if len(lines) >= 1 and lines[-1].startswith("참고"):
    lines.insert(len(lines) - 1, new_line)
else:
    lines.append(new_line)

with open(path, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")

print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]},
      "| items:", {c["id"]: len(c.get("items", [])) for c in d["channels"]})
