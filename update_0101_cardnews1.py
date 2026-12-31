#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 01.01 08:15 1번 jiy4_7 연예 제휴 카드뉴스 게시 반영 (오늘 발행 5→7건, 인스타 3·스레드 3)."""
import json, datetime, shutil, os

IG1 = "https://www.instagram.com/jiy4_7/p/Dhoaxthk9sq/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DhobG_pkkir"
TH1C = "https://www.threads.com/@wjddlfdid/post/DhobPBuEtFR"

path = "data.json"
if not os.path.exists("data.json.bak_0101_card1"):
    shutil.copy(path, "data.json.bak_0101_card1")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = ig["items"] + [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": ("08시 1번 연예 제휴 카드뉴스 — 2026 KBS 연기대상 남궁민·장혁 공동 대상(남궁민 남자 배우 최초 지상파 3사 석권 · 고두심 이후 26년 만 · 2020 SBS 스토브리그·2021 MBC 검은 태양·2023 MBC 연인·2026 KBS 결혼의 완성 · 장혁 2010 추노→2026 문무 16년 만 두 번째 · "
                  "12.31 여의도 KBS홀 · 실검위젯 일간 3위·최고 1위) · "
                  "5장 4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 1,051자 18줄(빈 줄 8 유지)·프로필 링크 안내·대가성 문구·해시태그 10 · "
                  "제휴 비타그램 파워 온열 미니 종아리 발마사지기 VG-IB1030 32,900원(로켓배송 · 상품평 1,910·평점 4.5 · 로우차트 관측 1.1 · 남궁민 '아버지 쾌차하시라·공격적 효도' 매칭) · 비로그인 HTTP 200"),
        "time": "08:34",
        "url": IG1,
    }
]
ig["badge"] = str(int(ig.get("badge", "0")) + 1)
ig["note"] = (
    ig["note"] + " · 08:34 1번 '2026 KBS 연기대상 남궁민·장혁 공동 대상, 남자 배우 최초 지상파 3사 석권' 카드뉴스 5장 게시(4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
    "캡션 1,051자 18줄 빈 줄 8 유지·해시태그 10·프로필 링크 안내·대가성 문구) · 인포크링크 2번째(07시 키친타월 아래)에 추가(link_id 9207330 · 썸네일 photos/ink_0101_1.png 1080×1080 · 공개 ON · 강조·고정 안 함 · 기존 카드 순서 그대로) · "
    "단축 링크 https://link.coupang.com/a/jWyfxb6o2u(302 → lptag=AF2131179 · ctag=7778398303 · itemId 21016961008 · vendorItemId 88144645285) · "
    "상품은 파트너스 검색 0건·쿠팡 페이지 403 차단으로 로우차트 관측 1.1 기준(32,900원 · 로켓배송 · 상품평 1,910개 · 평점 4.5 · 최근 3주 평균보다 9% 저렴) · "
    "사진은 위키미디어 공용 CC 실사진(남궁민 — Marie Claire Korea CC BY 3.0 2025.06 · dispatchsns CC BY 3.0 2019.01 / 장혁 — K-POPIT CC BY 3.0 2017.02)"
)

th = ch["threads"]
th["items"] = th["items"] + [
    {
        "account": "@wjddlfdid",
        "brief": ("2026 KBS 연기대상 남궁민·장혁 공동 대상 · 카드뉴스 5장 먼저 첨부 · 반말투 본문 457자 9줄 5문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글 " + TH1C + " 에 단축 링크(jWyfxb6o2u)+쿠팡 파트너스 대가성 문구(쿠팡 상품 카드 노출) · 비로그인 HTTP 200"),
        "time": "08:37",
        "url": TH1,
    }
]
th["badge"] = str(int(th.get("badge", "0")) + 1)
th["note"] = (
    th["note"] + " · 08:37 @wjddlfdid 1번 '2026 KBS 연기대상 남궁민·장혁 공동 대상' 카드뉴스 5장 → 반말투 본문 457자 5문단 → 첫 댓글 단축 링크(jWyfxb6o2u)+대가성 문구(쿠팡 상품 카드 노출, " + TH1C + ") · "
    "인스타 jiy4_7 게시 후 wjddlfdid 전환 → 스레드 세션 @wjddlfdid 그대로 게시 · 비로그인 HTTP 200"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "7"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>5건</b> 발행", "오늘 <b>7건</b> 발행")
new_line = (
    "08:34 <b>08:15 1번 연예 제휴 카드뉴스</b> — <b>2026 KBS 연기대상 남궁민·장혁 공동 대상</b>"
    "(남궁민 남자 배우 최초 지상파 3사 석권 · 고두심 이후 26년 만 · 장혁 2010 추노→2026 문무 16년 만 두 번째 · 12.31 여의도 KBS홀) · 5장 4:5 · 제휴 "
    "<b>비타그램 파워 온열 미니 종아리 발마사지기</b> VG-IB1030 32,900원(로켓배송 · 상품평 1,910·평점 4.5 · 로우차트 관측 1.1 · 남궁민 '아버지 쾌차하시라·공격적 효도' 매칭) · "
    "인스타 1번 + 스레드 @wjddlfdid(반말투 본문 457자·첫 댓글 링크) · 인포크링크 2번째(키친타월 아래, link_id 9207330) · 오늘 <b>7건</b> 발행,"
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
