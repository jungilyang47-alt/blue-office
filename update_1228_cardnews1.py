#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.28 08:15 1번 jiy4_7 연예 제휴 카드뉴스 게시 반영 (오늘 발행 4→6건, 인스타 3·스레드 3)."""
import json, datetime, shutil, os

IG1 = "https://www.instagram.com/jiy4_7/p/DheJcfck5nF/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DheKD2_Eiq8"
TH1C = "https://www.threads.com/@wjddlfdid/post/DheKLZsEr4Z"

path = "data.json"
if not os.path.exists("data.json.bak_1228_card1"):
    shutil.copy(path, "data.json.bak_1228_card1")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = ig["items"] + [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": ("08시 1번 연예 제휴 카드뉴스 — MBC '신인감독 김연경2' 최종회 · 필승 원더독스 77일 대장정 끝에 프로구단 창단 무산"
                  "(12.27 최종회 · 최종 7전 5승 2패 · 2054 3.6%·수도권 6.0%·분당 최고 7.8% 시즌1·2 통합 자체 최고 · 12주 연속 일요 예능 2054 1위 · "
                  "구글 트렌드 '원더독스' 최고 1위) · 5장 4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 1,521자 20줄(빈 줄 9 유지)·프로필 링크 안내·대가성 문구·해시태그 10 · "
                  "제휴 스타스포츠 뉴 그레이스 배구공 5호 CB695-33 11,550원(정가 20,400원 → 43% · 로켓배송 · 상품평 144·평점 4.5 · 쿠팡 페이지 12.28) · 비로그인 HTTP 200"),
        "time": "08:50",
        "url": IG1,
    }
]
ig["badge"] = str(int(ig.get("badge", "0")) + 1)
ig["note"] = (
    ig["note"] + " · 08:50 1번 'MBC 신인감독 김연경2 최종회 — 원더독스 창단 무산' 카드뉴스 5장 게시(4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
    "캡션 1,521자 20줄 빈 줄 9 유지·해시태그 10·프로필 링크 안내·대가성 문구) · 인포크링크 2번째(곰곰 새우 볶음밥 아래)에 추가(link_id 9108906 · 썸네일 photos/ink_1228_1.png 1080×1080 · 공개 ON · 강조·고정 안 함 · 기존 104개 카드 순서 그대로, 공개 105개) · "
    "단축 링크 https://link.coupang.com/a/jPVdcuXj6y(302 → lptag=AF2131179 · productId 9514077941 · itemId 28354156705 · vendorItemId 95306235505) · "
    "쿠팡 상품 페이지 열림: 정가 20,400원 · 일반할인가 43% 11,550원 · 로켓배송(내일 도착) · 상품평 144개·평점 4.5 · '한 달간 100명 이상 구매' · 5호 CB695-33 · 화이트+블루+옐로우 · KC 인증(파트너스 화면 salesPrice는 12,550원으로 구버전이어서 상품 페이지 값 11,550원 사용) · "
    "사진은 위키미디어 공용 CC 실사진 3장(김연경 — TV10 CC BY 4.0 2025 MBC 연예대상 레드카펫 · Minerva97 CC BY-SA 4.0 2016 리우 올림픽)"
)

th = ch["threads"]
th["items"] = th["items"] + [
    {
        "account": "@wjddlfdid",
        "brief": ("MBC '신인감독 김연경2' 최종회 · 원더독스 창단 무산 · 카드뉴스 5장 먼저 첨부 · 반말투 본문 483자 9줄 5문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글 " + TH1C + " 에 단축 링크(jPVdcuXj6y)+쿠팡 파트너스 대가성 문구(쿠팡 상품 카드 노출) · 비로그인 HTTP 200"),
        "time": "08:55",
        "url": TH1,
    }
]
th["badge"] = str(int(th.get("badge", "0")) + 1)
th["note"] = (
    th["note"] + " · 08:55 @wjddlfdid 1번 'MBC 신인감독 김연경2 최종회 — 원더독스 창단 무산' 카드뉴스 5장 → 반말투 본문 483자 5문단 → 첫 댓글 단축 링크(jPVdcuXj6y)+대가성 문구(쿠팡 상품 카드 노출, " + TH1C + ") · "
    "인스타 wjddlfdid 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 · 비로그인 HTTP 200"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "6"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>4건</b> 발행", "오늘 <b>6건</b> 발행")
new_line = (
    "08:50 <b>08:15 1번 연예 제휴 카드뉴스</b> — <b>MBC '신인감독 김연경2' 최종회 · 원더독스 창단 무산</b>"
    "(77일 대장정 · 7전 5승 2패 · 최종회 2054 3.6%·수도권 6.0%·분당 7.8% 자체 최고 · 12주 연속 일요 예능 2054 1위 · 구글 트렌드 '원더독스' 최고 1위) · 5장 4:5 · 제휴 "
    "<b>스타스포츠 뉴 그레이스 배구공 5호 CB695-33</b> 11,550원(43% · 로켓배송 · 상품평 144·평점 4.5) · "
    "인스타 1번 + 스레드 @wjddlfdid(반말투 본문 483자·첫 댓글 링크) · 인포크링크 2번째(곰곰 아래) · 오늘 <b>6건</b> 발행,"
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
