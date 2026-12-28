#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.27 08:15 1번 jiy4_7 연예 제휴 카드뉴스 게시 반영 (오늘 발행 4→6건, 인스타 3·스레드 3)."""
import json, datetime

IG1 = "https://www.instagram.com/jiy4_7/p/Dhbjp4Hk3Ds/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DhbkFkskp_m"
TH1C = "https://www.threads.com/@wjddlfdid/post/DhbkKOJEh86"

path = "data.json"
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = ig["items"] + [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": ("08시 1번 연예 제휴 카드뉴스 — 40주년 2026 KBS 연예대상 · '말자 할매' 김영희 생애 첫 대상(2010 KBS 25기 공채 16년 만 · 여성 예능인 대상 2020 김숙 이후 6년 만 · 1·2부 시청률 4.5% · 통합 실검 1위) · "
                  "5장 4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · 캡션 2,080자 22줄(빈 줄 10 유지)·프로필 링크 안내·대가성 문구·해시태그 10 · "
                  "제휴 다르다팝콘 오리지널 버터 팝콘 170g×2개 6,650원(로켓배송·상품평 2,735·평점 5.0·로우차트 12.27) · 비로그인 HTTP 200"),
        "time": "08:43",
        "url": IG1,
    }
]
ig["badge"] = str(int(ig.get("badge", "0")) + 1)
ig["note"] = (
    ig["note"] + " · 08:43 1번 '40주년 KBS 연예대상 — 말자 할매 김영희 생애 첫 대상' 카드뉴스 5장 게시(4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
    "캡션 2,080자 22줄 빈 줄 10 유지·해시태그 10·프로필 링크 안내·대가성 문구) · 인포크링크 2번째(필립스 아래)에 추가(link_id 9086403 · 썸네일 photos/ink_1227_1.png 1080×1080 · 공개 ON · 강조·고정 안 함 · 기존 98개 카드 순서 그대로) · "
    "단축 링크 https://link.coupang.com/a/jOfArUMBTE(302 → lptag=AF2131179 · productId 6778098233 · itemId 27317135142 · vendorItemId 94283555052) · "
    "쿠팡 상품 페이지 403 차단·파트너스 키워드 검색 0건으로 가격은 로우차트 12.27 관측값(6,650원·로켓배송·상품평 2,735·평점 5.0·최근 3주 평균보다 1% 비쌈·관측 최저 4,900원) · "
    "사진은 위키미디어 공용 CC 실사진 7장(김영희·신동엽·나연·성시경·김재중·김종국·전현무)"
)

th = ch["threads"]
th["items"] = th["items"] + [
    {
        "account": "@wjddlfdid",
        "brief": ("40주년 KBS 연예대상 · '말자 할매' 김영희 생애 첫 대상 · 카드뉴스 5장 먼저 첨부 · 반말투 본문 487자 5문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글 " + TH1C + " 에 단축 링크(jOfArUMBTE)+쿠팡 파트너스 대가성 문구(쿠팡 상품 카드 노출) · 비로그인 HTTP 200"),
        "time": "08:46",
        "url": TH1,
    }
]
th["badge"] = str(int(th.get("badge", "0")) + 1)
th["note"] = (
    th["note"] + " · 08:46 @wjddlfdid 1번 '40주년 KBS 연예대상 김영희 대상' 카드뉴스 5장 → 반말투 본문 487자 5문단 → 첫 댓글 단축 링크(jOfArUMBTE)+대가성 문구(쿠팡 상품 카드 노출, " + TH1C + ") · "
    "인스타 wjddlfdid 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 · 비로그인 HTTP 200"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "6"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>4건</b> 발행", "오늘 <b>6건</b> 발행")
new_line = (
    "08:43 <b>08:15 1번 연예 제휴 카드뉴스</b> — <b>40주년 KBS 연예대상 · '말자 할매' 김영희 생애 첫 대상</b>"
    "(2010 KBS 25기 공채 16년 만 · 여성 예능인 대상 2020 김숙 이후 6년 만 · 1·2부 시청률 4.5% · 통합 실검 1위) · 5장 4:5 · 제휴 "
    "<b>다르다팝콘 오리지널 버터 팝콘 170g×2개</b> 6,650원(로켓배송·상품평 2,735·평점 5.0) · "
    "인스타 1번 + 스레드 @wjddlfdid(반말투 본문·첫 댓글 링크) · 인포크링크 2번째(필립스 아래) · 오늘 <b>6건</b> 발행,"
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
