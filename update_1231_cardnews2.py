#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.31 08:15 2번 wjddlfdid47 연예인 잇템 제휴 카드뉴스 게시 반영 (오늘 발행 7→9건, 인스타 4·스레드 4)."""
import json, datetime, shutil, os

IG2 = "https://www.instagram.com/wjddlfdid47/p/Dhl6ADmklqG/"
TH2 = "https://www.threads.com/@wjddlfdid47/post/Dhl6yyvE36Q"
TH2C = "https://www.threads.com/@wjddlfdid47/post/Dhl68C2EzfG"

path = "data.json"
if not os.path.exists("data.json.bak_1231_card2"):
    shutil.copy(path, "data.json.bak_1231_card2")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = ig["items"] + [
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("08시 2번 연예인 잇템 카드뉴스 — 배우 수지의 '얼굴 라인 리프팅 밴드' × 약손명가헬스케어 골기 프로그램 리프팅 밴드 "
                  "(TEO 살롱드립 170회 예고 12.29 · 스포츠조선·텐아시아·OSEN·뉴스엔 12.30 · 수지 \"저의 완전 비법이다\" · 김선호 자다가 밴드 미끄러져 멍 · "
                  "수지가 쓴 브랜드 비공개 → 같은 용도 매칭 명시) · "
                  "5장 4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 926자 16줄(빈 줄 7 유지)·프로필 링크 안내·대가성 문구·해시태그 10 · "
                  "제휴 약손명가 골기 프로그램 리프팅 밴드 (핑크 1개) 30,460원(정가 59,800원 · 로켓배송 · 리뷰 3,000개+ · 평점 4.7 · 로우차트·살때 관측 12.30 · 자두픽 12.31 06:47) · 비로그인 HTTP 200"),
        "time": "09:09",
        "url": IG2,
    }
]
ig["badge"] = str(int(ig.get("badge", "0")) + 1)
ig["note"] = (
    ig["note"] + " · 09:09 2번 '수지 × 약손명가 골기 프로그램 리프팅 밴드' 카드뉴스 5장 게시(4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
    "캡션 926자 16줄 빈 줄 7 유지·해시태그 10·프로필 링크 안내·대가성 문구) · 인포크링크 3번째(합격기원초콜릿 아래)에 추가(link_id 9187396 · 썸네일 photos/ink_1231_2_sq.png 1080×1080 · 공개 ON · 강조·고정 안 함 · 기존 카드 순서 그대로) · "
    "단축 링크 https://link.coupang.com/a/jUVRBQlz3I(302 → lptag=AF2131179 · ctag=7425166899 · itemId 19272139278) · "
    "상품은 파트너스 간편 링크로 발급·쿠팡 페이지 403 차단으로 로우차트·살때 관측 12.30 및 자두픽 12.31 06:47 기준(30,460원 · 로켓배송 · 판매자 쿠팡(주) · 리뷰 3,000개+ · 평점 4.7 · 정가 59,800원) · "
    "사진은 약손명가헬스케어 공식몰·공식 상세페이지 제품컷(© YAKSON) · 수지 SNS·영상 캡처·언론사 사진 없음"
)

th = ch["threads"]
th["items"] = th["items"] + [
    {
        "account": "@wjddlfdid47",
        "brief": ("수지의 '리프팅 밴드' · 카드뉴스 5장 먼저 첨부 · 반말투 본문 365자 9줄 5문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글 " + TH2C + " 에 단축 링크(jUVRBQlz3I)+쿠팡 파트너스 대가성 문구(쿠팡 상품 카드 노출) · 비로그인 HTTP 200"),
        "time": "09:16",
        "url": TH2,
    }
]
th["badge"] = str(int(th.get("badge", "0")) + 1)
th["note"] = (
    th["note"] + " · 09:16 @wjddlfdid47 2번 '수지 × 약손명가 골기 프로그램 리프팅 밴드' 카드뉴스 5장 → 반말투 본문 365자 5문단 → 첫 댓글 단축 링크(jUVRBQlz3I)+대가성 문구(쿠팡 상품 카드 노출, " + TH2C + ") · "
    "인스타 wjddlfdid47 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 · 비로그인 HTTP 200"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "9"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>7건</b> 발행", "오늘 <b>9건</b> 발행")
new_line = (
    "09:09 <b>08:15 2번 연예인 잇템 카드뉴스</b> — <b>배우 수지 × 약손명가헬스케어 골기 프로그램 리프팅 밴드</b>"
    "(TEO 살롱드립 170회 예고 12.29에서 수지가 \"저의 완전 비법\"으로 꼽은 얼굴 라인 리프팅 밴드 · 김선호가 자다가 밴드가 미끄러져 멍이 들었다는 일화 · 12.30 스포츠조선·텐아시아·OSEN·뉴스엔 보도 · "
    "수지가 쓴 브랜드는 비공개 → 같은 용도로 매칭 명시) · 5장 4:5 · 제휴 "
    "<b>약손명가 골기 프로그램 리프팅 밴드 (핑크 1개)</b> 30,460원(정가 59,800원 · 로켓배송 · 리뷰 3,000개+ · 평점 4.7 · 로우차트·살때 관측 12.30 · 자두픽 12.31 06:47 · 단축 링크 jUVRBQlz3I) · "
    "인스타 2번 + 스레드 @wjddlfdid47(반말투 본문 365자·첫 댓글 링크) · 인포크링크 3번째(합격기원초콜릿 아래, link_id 9187396) · 오늘 <b>9건</b> 발행,"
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
