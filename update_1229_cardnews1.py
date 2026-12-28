#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.29 08:15 1번 jiy4_7 연예 제휴 카드뉴스 게시 반영 (오늘 발행 5→7건, 인스타 3·스레드 3)."""
import json, datetime, shutil, os

IG1 = "https://www.instagram.com/jiy4_7/p/Dhgt_hfk9-G/"
TH1 = "https://www.threads.com/@wjddlfdid/post/Dhguby8khNK"
TH1C = "https://www.threads.com/@wjddlfdid/post/DhguiNVEsxF"

path = "data.json"
if not os.path.exists("data.json.bak_1229_card1"):
    shutil.copy(path, "data.json.bak_1229_card1")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = ig["items"] + [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": ("08시 1번 연예 제휴 카드뉴스 — 디즈니+ '현혹' 첫 언론 리뷰 · 수지, 늙지 않는 뱀파이어로 '인생 캐릭터' 갱신"
                  "(12.28 첫 리뷰 1~4회 선공개 · 한재림 감독 · 9부작 1/6 1~4화·13일 5~7화·20일 8~9화 · 원작 홍작가 웹툰 · 구글 트렌드 '현혹' 2만+·엔터 11위) · "
                  "5장 4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 1,179자 18줄(빈 줄 8 유지)·프로필 링크 안내·대가성 문구·해시태그 10 · "
                  "제휴 조이제이 36종 40×50 DIY 유화그리기 세트(004 장미) 14,460원(로켓배송 · 상품평 718·평점 4.5 · 로우차트 관측 12.28) · 비로그인 HTTP 200"),
        "time": "08:48",
        "url": IG1,
    }
]
ig["badge"] = str(int(ig.get("badge", "0")) + 1)
ig["note"] = (
    ig["note"] + " · 08:48 1번 '디즈니+ 현혹 첫 리뷰 — 수지, 뱀파이어로 인생 캐릭터 갱신' 카드뉴스 5장 게시(4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
    "캡션 1,179자 18줄 빈 줄 8 유지·해시태그 10·프로필 링크 안내·대가성 문구) · 인포크링크 2번째(얼라이브 멀티비타민 아래)에 추가(link_id 9133615 · 썸네일 photos/ink_1229_1.png 1080×1080 · 공개 ON · 강조·고정 안 함 · 기존 카드 순서 그대로, 공개 110개) · "
    "단축 링크 https://link.coupang.com/a/jRAtREQv81(302 → lptag=AF2131179 · productId 8565547239 · itemId 24809908908 · vendorItemId 91817472879) · "
    "상품은 파트너스 검색 0건·쿠팡 페이지 403 차단으로 로우차트 관측 12.28 기준(14,460원 · 로켓배송 · 상품평 718개 · 평점 4.5 · 최근 3주 평균 수준, 최저 13,900원) · "
    "사진은 위키미디어 공용 CC 실사진 3장(수지 — K-POPIT CC BY 3.0 2024.11 CELINE 포토콜 · 티비텐 TV1 CC BY 3.0 2024.06 원더랜드 시사회 · 김선호 — @_TV10 CC BY 4.0 2026.01 프레스콘퍼런스·보테가 베네타 행사)"
)

th = ch["threads"]
th["items"] = th["items"] + [
    {
        "account": "@wjddlfdid",
        "brief": ("디즈니+ '현혹' 첫 리뷰 · 수지·김선호 · 카드뉴스 5장 먼저 첨부 · 반말투 본문 434자 9줄 5문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글 " + TH1C + " 에 단축 링크(jRAtREQv81)+쿠팡 파트너스 대가성 문구(쿠팡 상품 카드 노출) · 비로그인 HTTP 200"),
        "time": "08:52",
        "url": TH1,
    }
]
th["badge"] = str(int(th.get("badge", "0")) + 1)
th["note"] = (
    th["note"] + " · 08:52 @wjddlfdid 1번 '디즈니+ 현혹 첫 리뷰 — 수지·김선호' 카드뉴스 5장 → 반말투 본문 434자 5문단 → 첫 댓글 단축 링크(jRAtREQv81)+대가성 문구(쿠팡 상품 카드 노출, " + TH1C + ") · "
    "인스타 wjddlfdid 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 · 비로그인 HTTP 200"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "7"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>5건</b> 발행", "오늘 <b>7건</b> 발행")
new_line = (
    "08:48 <b>08:15 1번 연예 제휴 카드뉴스</b> — <b>디즈니+ '현혹' 첫 언론 리뷰 · 수지, 뱀파이어로 '인생 캐릭터' 갱신</b>"
    "(12.28 리뷰 1~4회 선공개 · 김선호 1인 2역 · 한재림 감독 · 9부작 1/6 1~4화·13일 5~7화·20일 8~9화 · 원작 홍작가 웹툰 · 구글 트렌드 '현혹' 2만+·엔터 11위) · 5장 4:5 · 제휴 "
    "<b>조이제이 36종 40×50 DIY 유화그리기 세트(004 장미)</b> 14,460원(로켓배송 · 상품평 718·평점 4.5 · 로우차트 관측 12.28) · "
    "인스타 1번 + 스레드 @wjddlfdid(반말투 본문 434자·첫 댓글 링크) · 인포크링크 2번째(얼라이브 아래) · 오늘 <b>7건</b> 발행,"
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
