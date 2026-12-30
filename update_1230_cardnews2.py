#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.30 08:15 2번 wjddlfdid47 연예인 잇템 제휴 카드뉴스 게시 반영 (오늘 발행 6→8건, 인스타 4·스레드 4)."""
import json, datetime, shutil, os

IG2 = "https://www.instagram.com/wjddlfdid47/p/DhjUbslEpA2/"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DhjU0vxE1MN"
TH2C = "https://www.threads.com/@wjddlfdid47/post/DhjU5S4k8VA"

path = "data.json"
if not os.path.exists("data.json.bak_1230_card2"):
    shutil.copy(path, "data.json.bak_1230_card2")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = ig["items"] + [
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("08시 2번 연예인 잇템 카드뉴스 — 뷰티 크리에이터 이사배 × 에뛰드 컨트롤 슬라이드 브로우 0.17g 05 더스티 토프 "
                  "(유튜브 RISABAE 9.30 제품정보 · 12.29 셀럽월드 「메이크업 전문가 이사배가 인정한 아이브로우」) · "
                  "5장 4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 1,074자 16줄(빈 줄 7 유지)·프로필 링크 안내·대가성 문구·해시태그 10 · "
                  "제휴 에뛰드 컨트롤 슬라이드 브로우 05 더스티 토프 6,820원(정가 12,000원 · 로켓배송 · 상품평 518 · 로우차트 관측 12.28) · 비로그인 HTTP 200"),
        "time": "09:03",
        "url": IG2,
    }
]
ig["badge"] = str(int(ig.get("badge", "0")) + 1)
ig["note"] = (
    ig["note"] + " · 09:03 2번 '이사배 × 에뛰드 컨트롤 슬라이드 브로우' 카드뉴스 5장 게시(4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
    "캡션 1,074자 16줄 빈 줄 7 유지·해시태그 10·프로필 링크 안내·대가성 문구) · 인포크링크 3번째(베이스알파에센셜 발레슈즈 아래)에 추가(link_id 9158808 · 썸네일 photos/ink_1230_2_sq.png 1080×1080 · 공개 ON · 강조·고정 안 함 · 기존 카드 순서 그대로) · "
    "단축 링크 https://link.coupang.com/a/jTgOeSRAxE(302 → lptag=AF2131179 · ctag=9264645850 · itemId 27415209115) · "
    "상품은 파트너스 검색 0건·쿠팡 페이지 403 차단으로 로우차트 관측 12.28 기준(6,820원 · 로켓배송 · 상품평 518 · 정가 12,000원) · "
    "사진은 에뛰드 ETUDE 공식 제품컷(5컬러 연출컷·3면 심 클로즈업·모델컷·5컬러 제품컷·05 더스티 토프 스와치컷) · 이사배 SNS·영상 캡처·언론사 사진 없음"
)

th = ch["threads"]
th["items"] = th["items"] + [
    {
        "account": "@wjddlfdid47",
        "brief": ("이사배의 '컨트롤 슬라이드 브로우' · 카드뉴스 5장 먼저 첨부 · 반말투 본문 311자 7줄 4문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글 " + TH2C + " 에 단축 링크(jTgOeSRAxE)+쿠팡 파트너스 대가성 문구(쿠팡 상품 카드 노출) · 비로그인 HTTP 200"),
        "time": "09:06",
        "url": TH2,
    }
]
th["badge"] = str(int(th.get("badge", "0")) + 1)
th["note"] = (
    th["note"] + " · 09:06 @wjddlfdid47 2번 '이사배 × 에뛰드 컨트롤 슬라이드 브로우 05 더스티 토프' 카드뉴스 5장 → 반말투 본문 311자 4문단 → 첫 댓글 단축 링크(jTgOeSRAxE)+대가성 문구(쿠팡 상품 카드 노출, " + TH2C + ") · "
    "인스타 wjddlfdid47 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 · 비로그인 HTTP 200"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "8"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>6건</b> 발행", "오늘 <b>8건</b> 발행")
new_line = (
    "09:03 <b>08:15 2번 연예인 잇템 카드뉴스</b> — <b>뷰티 크리에이터 이사배 × 에뛰드 컨트롤 슬라이드 브로우 0.17g 05 더스티 토프</b>"
    "(유튜브 RISABAE 9.30 제품정보에 이사배가 쓴 컬러 · 12.29 셀럽월드 「메이크업 전문가 이사배가 인정한 아이브로우」 · 커터칼처럼 밀어 올리는 슬라이드 · 3면 심) · 5장 4:5 · 제휴 "
    "<b>에뛰드 컨트롤 슬라이드 브로우 05 더스티 토프</b> 6,820원(정가 12,000원 · 로켓배송 · 상품평 518 · 로우차트 관측 12.28) · "
    "인스타 2번 + 스레드 @wjddlfdid47(반말투 본문 311자·첫 댓글 링크) · 인포크링크 3번째(발레슈즈 아래) · 오늘 <b>8건</b> 발행,"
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
