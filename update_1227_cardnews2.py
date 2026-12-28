#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.27 08:15 2번 wjddlfdid47 연예 제휴 카드뉴스 게시 반영 (오늘 발행 6→8건, 인스타 4·스레드 4)."""
import json, datetime, shutil, os

IG2 = "https://www.instagram.com/wjddlfdid47/p/DhbmV15EqM7/"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DhbnDzzEwj_"
TH2C = "https://www.threads.com/@wjddlfdid47/post/DhbnKyrkxCh"

path = "data.json"
if not os.path.exists("data.json.bak_1227_card2"):
    shutil.copy(path, "data.json.bak_1227_card2")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = ig["items"] + [
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("08시 2번 연예 제휴 카드뉴스 ㉛ — 블랙핑크 제니가 장거리 비행 가방에 늘 챙긴 '기내 온열 안대'(GQ '10 Things JENNIE Can't Live Without' 2025.3.5 · 에스콰이어 코리아 2026.12.23 '기내 필수템 5' 재조명) · "
                  "5장 4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · 캡션 850자 14줄(빈 줄 유지)·프로필 링크 안내·대가성 문구·해시태그 10 · "
                  "제휴 카오 메구리즘(멕리듬) 스팀 아이마스크 무향 12매입 9,480원(로켓배송·정가 14,900원·1매당 790원·꿀타임 12.27 00:07) · 비로그인 HTTP 200"),
        "time": "09:05",
        "url": IG2,
    }
]
ig["badge"] = str(int(ig.get("badge", "0")) + 1)
ig["note"] = (
    ig["note"] + " · 09:05 2번 '제니의 기내 온열 안대'(카오 메구리즘 스팀 아이마스크 무향 12매입) 카드뉴스 5장 게시(4:5 원본 1080×1350 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
    "캡션 850자 14줄 빈 줄 유지·해시태그 10·프로필 링크 안내·대가성 문구) · 인포크링크 3번째(다르다팝콘 아래)에 추가(link_id 9086729 · 썸네일 photos/ink_1227_2_sq.png 1080×1080 · 공개 ON · 강조·고정 안 함 · 기존 99개 카드 순서 그대로) · "
    "단축 링크 https://link.coupang.com/a/jOh6QiDsEC(302 → lptag=AF2131179 · 상품명 검색결과 URL '멕리듬 스팀 아이마스크 무향' — 개별 상품 링크는 판매자 요청 제한으로 거부됨(7102268645·9392190749 모두)) · "
    "쿠팡 상품 페이지 403 차단이라 가격은 꿀타임 12.27 00:07 관측값(9,480원·로켓배송·정가 14,900원·1매당 790원)과 랭킹박스 12.26(9,480원·리뷰 9,999+·평점 4.5) 확인 · 이미지는 카오(KAO) 공식 제품컷·연출컷(모델은 제니 아님 · 제니 SNS·영상 캡처 미사용)"
)

th = ch["threads"]
th["items"] = th["items"] + [
    {
        "account": "@wjddlfdid47",
        "brief": ("제니의 '기내 온열 안대' · 카오 메구리즘(멕리듬) 스팀 아이마스크 무향 12매입 9,480원(로켓배송·정가 14,900원) · 카드뉴스 5장 먼저 첨부 · 반말투 본문 487자 5문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글 " + TH2C + " 에 단축 링크(jOh6QiDsEC)+쿠팡 파트너스 대가성 문구(쿠팡 상품 카드 노출) · 비로그인 HTTP 200"),
        "time": "09:11",
        "url": TH2,
    }
]
th["badge"] = str(int(th.get("badge", "0")) + 1)
th["note"] = (
    th["note"] + " · 09:11 @wjddlfdid47 2번 '제니의 기내 온열 안대' 카드뉴스 5장 → 반말투 본문 487자 5문단 → 첫 댓글 단축 링크(jOh6QiDsEC)+대가성 문구(쿠팡 상품 카드 노출, " + TH2C + ") · "
    "인스타 wjddlfdid47 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 · 비로그인 HTTP 200"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "8"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>6건</b> 발행", "오늘 <b>8건</b> 발행")
new_line = (
    "09:11 <b>08:15 2번 연예 제휴 카드뉴스 ㉛</b> — <b>블랙핑크 제니의 '기내 온열 안대'</b>(GQ '10 Things' 2025.3.5 · 에스콰이어 코리아 2026.12.23 '기내 필수템 5') · 5장 4:5 · 제휴 "
    "<b>카오 메구리즘 스팀 아이마스크 무향 12매입</b> 9,480원(로켓배송·정가 14,900원) · "
    "인스타 2번 + 스레드 @wjddlfdid47(반말투 본문·첫 댓글 링크) · 인포크링크 3번째(다르다팝콘 아래) · 오늘 <b>8건</b> 발행,"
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
