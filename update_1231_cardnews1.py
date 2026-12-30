#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.31 08:15 1번 jiy4_7 연예 제휴 카드뉴스 게시 반영 (오늘 발행 5→7건, 인스타 3·스레드 3)."""
import json, datetime, shutil, os

IG1 = "https://www.instagram.com/jiy4_7/p/Dhl3bFqE8Sa/"
TH1 = "https://www.threads.com/@wjddlfdid/post/Dhl318gEkN6"
TH1C = "https://www.threads.com/@wjddlfdid/post/Dhl39ahEp1i"

path = "data.json"
if not os.path.exists("data.json.bak_1231_card1"):
    shutil.copy(path, "data.json.bak_1231_card1")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = ig["items"] + [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": ("08시 1번 연예 제휴 카드뉴스 — 2026 SBS 연예대상 유재석, 통산 22번째 대상(SBS 9번째 · 지상파 3사 20번째 · 백상 포함 22번째 · 런닝맨 800회 · 틈만 나면, 5시즌 · "
                  "12.30 상암 · 디마툴즈 통합 실검 1위) · "
                  "5장 4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 1,190자 18줄(빈 줄 8 유지)·프로필 링크 안내·대가성 문구·해시태그 10 · "
                  "제휴 꼬모쎔쁘레 합격기원초콜릿 20입 27,270원(로켓배송 · 상품평 1,751·평점 4.5 · 로우차트 관측 12.30 · 차태현 '수찬아 수고 많았고 사랑한다' 매칭) · 비로그인 HTTP 200"),
        "time": "08:46",
        "url": IG1,
    }
]
ig["badge"] = str(int(ig.get("badge", "0")) + 1)
ig["note"] = (
    ig["note"] + " · 08:46 1번 '2026 SBS 연예대상 유재석, 통산 22번째 대상' 카드뉴스 5장 게시(4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
    "캡션 1,190자 18줄 빈 줄 8 유지·해시태그 10·프로필 링크 안내·대가성 문구) · 인포크링크 2번째(족저근 깔창 아래)에 추가(link_id 9186965 · 썸네일 photos/ink_1231_1.png 1080×1080 · 공개 ON · 강조·고정 안 함 · 기존 카드 순서 그대로) · "
    "단축 링크 https://link.coupang.com/a/jUT4MhpXsO(302 → lptag=AF2131179 · ctag=7709807230 · itemId 4417557 · vendorItemId 3005359072) · "
    "상품은 파트너스 검색 0건·쿠팡 페이지 403 차단으로 로우차트 관측 12.30 기준(27,270원 · 로켓배송 · 상품평 1,751개 · 평점 4.5) · "
    "사진은 위키미디어 공용 CC 실사진(유재석 — Korea.net CC BY-SA 4.0 2026.05 · 문근영 — 뉴스패치ENT CC BY-SA 4.0 2019.10)"
)

th = ch["threads"]
th["items"] = th["items"] + [
    {
        "account": "@wjddlfdid",
        "brief": ("2026 SBS 연예대상 유재석, 통산 22번째 대상 · 카드뉴스 5장 먼저 첨부 · 반말투 본문 412자 10줄 5문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글 " + TH1C + " 에 단축 링크(jUT4MhpXsO)+쿠팡 파트너스 대가성 문구(쿠팡 상품 카드 노출) · 비로그인 HTTP 200"),
        "time": "08:51",
        "url": TH1,
    }
]
th["badge"] = str(int(th.get("badge", "0")) + 1)
th["note"] = (
    th["note"] + " · 08:51 @wjddlfdid 1번 '2026 SBS 연예대상 유재석 대상' 카드뉴스 5장 → 반말투 본문 412자 5문단 → 첫 댓글 단축 링크(jUT4MhpXsO)+대가성 문구(쿠팡 상품 카드 노출, " + TH1C + ") · "
    "인스타 wjddlfdid 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 · 비로그인 HTTP 200"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "7"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>5건</b> 발행", "오늘 <b>7건</b> 발행")
new_line = (
    "08:46 <b>08:15 1번 연예 제휴 카드뉴스</b> — <b>2026 SBS 연예대상 유재석, 통산 22번째 대상</b>"
    "(SBS 9번째 · 지상파 3사 20번째 · 백상 포함 22번째 · 런닝맨 800회 · 틈만 나면, 5시즌 · 12.30 상암 · 디마툴즈 통합 실검 1위) · 5장 4:5 · 제휴 "
    "<b>꼬모쎔쁘레 합격기원초콜릿</b> 20입 27,270원(로켓배송 · 상품평 1,751·평점 4.5 · 로우차트 관측 12.30 · 차태현 '수찬아 수고 많았고 사랑한다' 매칭) · "
    "인스타 1번 + 스레드 @wjddlfdid(반말투 본문 412자·첫 댓글 링크) · 인포크링크 2번째(족저근 깔창 아래, link_id 9186965) · 오늘 <b>7건</b> 발행,"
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
