#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.29 08:15 2번 wjddlfdid47 잇템 카드뉴스 게시 반영 (오늘 발행 7→9건, 인스타 3→4·스레드 3→4)."""
import json, datetime, shutil, os

IG2 = "https://www.instagram.com/wjddlfdid47/p/DhgwU1lkmI_/"
TH2 = "https://www.threads.com/@wjddlfdid47/post/Dhgw5SZE0HF"
TH2C = "https://www.threads.com/@wjddlfdid47/post/DhgxFUJE8vR"

path = "data.json"
if not os.path.exists("data.json.bak_1229_card2"):
    shutil.copy(path, "data.json.bak_1229_card2")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = ig["items"] + [
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("08시 2번 연예인 잇템 제휴 카드뉴스 ㉝ — 배우 문채원의 '조말론 헤어 미스트' × 조 말론 런던 잉글리쉬 페어 앤 프리지아 헤어 미스트 30ml"
                  "(셀럽월드 12.28 「문채원이 향수 대신 뿌린다는 조말론 헤어 미스트」 · 스포츠조선·뉴스1 7.9 유튜브 '신혼여행 짐 싸기'에서 '가장 좋아하는 조 말론 헤어 미스트'·'없으면 안 되는 아이템' · "
                  "정가 72,000원 · 쿠팡 로켓배송 64,800원(12-29 관측가, 상품평 209) · 30ml · 아르간 커넬 오일·프로비타민 B5 · 배+흰 프리지아) · "
                  "5장 4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 988/2200자 16줄(빈 줄 8 유지·<br> 15)·프로필 링크 안내·대가성 문구·해시태그 10 · "
                  "단축 링크 https://link.coupang.com/a/jRB9YHfoIK(간편 링크 생성 → 302 lptag=AF2131179·ctag=8584467824·itemId=24885560952) · 비로그인 HTTP 200"),
        "time": "09:08",
        "url": IG2,
    }
]
ig["badge"] = str(int(ig.get("badge", "0")) + 1)
ig["note"] = (
    ig["note"] + " · 09:08 2번 '문채원의 조말론 헤어 미스트' 카드뉴스 5장 게시(4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
    "캡션 988/2200자 16줄 빈 줄 8 유지·<br> 15·해시태그 10·프로필 링크 안내·대가성 문구) · 인포크링크 3번째(현혹 DIY 유화그리기 아래)에 추가(link_id 9134195 · 썸네일 photos/ink_1229_2_sq.png 1080×1080 · 공개 ON · 강조·고정 안 함 · 기존 카드 순서 그대로) · "
    "단축 링크 https://link.coupang.com/a/jRB9YHfoIK(파트너스 검색 0건 → 간편 링크 만들기로 상품 URL 8584467824·itemId 24885560952 입력 → 302 lptag=AF2131179 확인) · "
    "쿠팡 페이지 403 차단으로 가격은 12-29 관측가 기준(로우차트·프라이스로그·다나와 64,800원 · 로켓배송 · 상품평 209 · 정가 72,000원) · "
    "사진은 조 말론 런던 공식 제품컷(패션프레스 2019.7.4 게재, 브랜드 제공 · 문채원 SNS·영상 캡처 미사용)"
)

th = ch["threads"]
th["items"] = th["items"] + [
    {
        "account": "@wjddlfdid47",
        "brief": ("배우 문채원 × 조 말론 잉글리쉬 페어 앤 프리지아 헤어 미스트 30ml · 카드뉴스 5장 먼저 첨부 · 반말투 본문 399자 9줄 5문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글 " + TH2C + " 에 단축 링크(jRB9YHfoIK)+쿠팡 파트너스 대가성 문구(쿠팡 상품 카드 노출) · 비로그인 HTTP 200"),
        "time": "09:13",
        "url": TH2,
    }
]
th["badge"] = str(int(th.get("badge", "0")) + 1)
th["note"] = (
    th["note"] + " · 09:13 @wjddlfdid47 2번 '문채원의 조말론 헤어 미스트' 카드뉴스 5장 → 반말투 본문 399자 5문단 → 첫 댓글 단축 링크(jRB9YHfoIK)+대가성 문구(쿠팡 상품 카드 노출, " + TH2C + ") · "
    "인스타 wjddlfdid47 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 · 비로그인 HTTP 200"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "9"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>7건</b> 발행", "오늘 <b>9건</b> 발행")
new_line = (
    "09:08 <b>08:15 2번 연예인 잇템 제휴 카드뉴스 ㉝</b> — <b>배우 문채원의 '조말론 헤어 미스트'</b>"
    "(셀럽월드 12.28 「문채원이 향수 대신 뿌린다는 조말론 헤어 미스트」 · 스포츠조선·뉴스1 7.9 유튜브 '신혼여행 짐 싸기'에서 '가장 좋아하는 조 말론 헤어 미스트'·'없으면 안 되는 아이템' · "
    "'20대 때 향수광… 나이 들면서 향 호불호 더 생겨' · 질리지 않는 향) · 5장 4:5 · 제휴 "
    "<b>조 말론 런던 잉글리쉬 페어 앤 프리지아 헤어 미스트 30ml</b> 64,800원(로켓배송 · 정가 72,000원 · 상품평 209 · 12-29 관측가 기준) · "
    "인스타 2번 wjddlfdid47 + 스레드 @wjddlfdid47(반말투 본문 399자·첫 댓글 링크) · 인포크링크 3번째(현혹 아래) · 오늘 <b>9건</b> 발행,"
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
