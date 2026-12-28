#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.28 08:15 2번 wjddlfdid47 연예인 잇템 제휴 카드뉴스 게시 반영 (오늘 발행 6→8건, 인스타 4·스레드 4)."""
import json, datetime, shutil, os

IG2 = "https://www.instagram.com/wjddlfdid47/p/DheMW3AEmvd/"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DheM0xUkmGh"
TH2C = "https://www.threads.com/@wjddlfdid47/post/DheM9dYEksL"

path = "data.json"
if not os.path.exists("data.json.bak_1228_card2"):
    shutil.copy(path, "data.json.bak_1228_card2")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = ig["items"] + [
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("08시 2번 연예인 잇템 제휴 카드뉴스 — 아이유의 '아이유 립밤' × 에스티로더 퓨어 컬러 젤리 글로우 밤 3g"
                  "(에스티 로더 글로벌 앰버서더 아이유 — 한국인 최초 2024.4 · 2024.7 출시 화보 컬러 02 벨 마카롱 · "
                  "12.27 Idol Closet 재조명 · 12.28 0시 정규 6집 'Unknown Person' 타이틀곡 MV 티저 · 공식몰 #아이유립밤) · "
                  "5장 4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 944자 14줄(빈 줄 유지)·프로필 링크 안내·대가성 문구·해시태그 10 · "
                  "제휴 에스티로더 퓨어컬러 젤리 글로우 밤 3g 39,000원(로켓배송·브랜드 본사 정품·상품평 167 · "
                  "아이유 화보 컬러 02는 쿠팡 로켓에 없어 같은 제품 라벤더 키스 한정 컬러 07·08·09 매칭 명시) · 비로그인 HTTP 200"),
        "time": "09:16",
        "url": IG2,
    }
]
ig["badge"] = str(int(ig.get("badge", "0")) + 1)
ig["note"] = (
    ig["note"] + " · 09:16 2번 '아이유의 아이유 립밤 × 에스티로더 퓨어 컬러 젤리 글로우 밤 3g' 카드뉴스 5장 게시(4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
    "캡션 944자 14줄 빈 줄 유지·해시태그 10·프로필 링크 안내·대가성 문구) · 인포크링크 3번째(1번 배구공 카드 아래)에 추가(link_id 9109323 · 썸네일 photos/ink_1228_2_sq.png 1080×1080 · 공개 ON · 강조·고정 안 함 · 기존 105개 카드 순서 그대로, 공개 106개) · "
    "단축 링크 https://link.coupang.com/a/jPXMT1ENWe(302 → lptag=AF2131179 · productId 9071595948 · itemId 27796444539 · vendorItemId 94756580595) · "
    "쿠팡 상품 페이지 열림: 에스티로더 퍼퓨어컬러 젤리 글로우 밤, 07 라일락 참, 3g · 정가·판매가 39,000원 · 로켓배송(내일 12/29 도착·무료배송) · 브랜드 본사 정품 · 상품평 167 · 옵션 07 라일락 참·08 라벤더 판타지·09 서브틀 멀베리 · "
    "02 벨 마카롱은 쿠팡 로켓에 없음(재판매자 배송 9428356930: 33,900원+배송비·유통기한 26.2 임박·단 5개) · "
    "사진은 에스티 로더 공식 화보·제품컷(PR TIMES 2024.12.6 ©Estée Lauder) + 쿠팡 상품 이미지(07 라일락 참)"
)

th = ch["threads"]
th["items"] = th["items"] + [
    {
        "account": "@wjddlfdid47",
        "brief": ("아이유의 '아이유 립밤' × 에스티로더 퓨어 컬러 젤리 글로우 밤 3g · 카드뉴스 5장 먼저 첨부 · 반말투 본문 487자 11줄 6문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글 " + TH2C + " 에 단축 링크(jPXMT1ENWe)+쿠팡 파트너스 대가성 문구(쿠팡 상품 카드 노출) · 비로그인 HTTP 200"),
        "time": "09:20",
        "url": TH2,
    }
]
th["badge"] = str(int(th.get("badge", "0")) + 1)
th["note"] = (
    th["note"] + " · 09:20 @wjddlfdid47 2번 '아이유의 아이유 립밤 × 에스티로더 퓨어 컬러 젤리 글로우 밤 3g' 카드뉴스 5장 → 반말투 본문 487자 6문단 → 첫 댓글 단축 링크(jPXMT1ENWe)+대가성 문구(쿠팡 상품 카드 노출, " + TH2C + ") · "
    "인스타 wjddlfdid47 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 · 비로그인 HTTP 200"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "8"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>6건</b> 발행", "오늘 <b>8건</b> 발행")
new_line = (
    "09:16 <b>08:15 2번 연예인 잇템 카드뉴스</b> — <b>아이유의 '아이유 립밤' × 에스티로더 퓨어 컬러 젤리 글로우 밤 3g</b>"
    "(글로벌 앰버서더 아이유 · 한국인 최초 2024.4 · 2024.7 화보 컬러 02 벨 마카롱 · 12.27 Idol Closet 재조명 · 12.28 0시 정규 6집 티저 · 공식몰 #아이유립밤) · 5장 4:5 · 제휴 "
    "<b>에스티로더 퓨어컬러 젤리 글로우 밤 3g</b> 39,000원(로켓배송 · 브랜드 본사 정품 · 상품평 167 · 쿠팡 로켓은 07·08·09 한정 컬러) · "
    "인스타 2번 + 스레드 @wjddlfdid47(반말투 본문 487자·첫 댓글 링크) · 인포크링크 3번째(1번 배구공 아래) · 오늘 <b>8건</b> 발행,"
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
