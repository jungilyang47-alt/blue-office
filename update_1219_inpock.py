#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.19 07시 인포크링크 특가 2종·5곳 게시 반영.
   기존 01:00 정은채 쇼츠 2건 유지 + 유튜브 쇼츠 1 + 인스타 2 + 스레드 2 = 오늘 7건."""
import json

KST_TS = "2026-12-19T07:45:00+09:00"
P = "/workspace/work/blue-office-repo/data.json"
d = json.load(open(P, encoding="utf-8"))

IG1 = "https://www.instagram.com/jiy4_7/reel/DhG0dEMh9Rv/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DhG0vHZR5g0/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DhG08PNEjrz"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DhG1KwekxJz"
YT = "https://youtube.com/shorts/nmumllTVGDA"

d["date"] = "12.19"
d["updated"] = KST_TS

for s in d["summary"]:
    if s["label"] == "오늘 발행":
        s["value"] = "7"

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
old_items = [it for it in ig.get("items", []) if "DhGIyKgBZY9" in it.get("url", "")]
ig["badge"] = str(len(old_items) + 2)
ig["items"] = old_items + [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": "07시 인포크링크 특가 릴스 A — 평창수 무라벨 생수 500ml 40개 · 정가 15,900원 → 44% 8,820원(한 병 220원꼴) · 38.9초 · AI 레이블 OFF",
        "time": "07:22",
        "url": IG1,
    },
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": "07시 인포크링크 특가 릴스 B — 쿤달 허니 앤 마카다미아 퓨어 퍼퓸 바디워시 베이비파우더 1.058L 2개 · 정가 51,000원 → 59% 20,720원(한 통 10,360원꼴) · 38.3초 · AI 레이블 OFF",
        "time": "07:25",
        "url": IG2,
    },
]
ig["note"] = (
    "12.19 — 01시 요청 쇼츠(정은채·김충재 결별, 1번 jiy4_7 릴스) · 07시 인포크링크 회차 — 상품 A(평창수 무라벨 생수)는 1번 jiy4_7, 상품 B(쿤달 바디워시)는 2번 wjddlfdid47로 서로 다른 제품 릴스 "
    "· 두 릴스 모두 9:16 원본 1080×1920·30fps, AI 레이블 OFF, 캡션에 프로필 링크 안내·제휴 대가성 문구·해시태그 10개, 비로그인 HTTP 200 확인 "
    "· 쿠팡 상품 페이지가 오늘도 '사용권한이 없습니다'(403)로 차단돼 상품평 수·배송 문구는 넣지 않고 파트너스 확인값·계산값만 사용"
)

th = ch["threads"]
th["badge"] = "2"
th["items"] = [
    {
        "account": "@wjddlfdid",
        "brief": "평창수 무라벨 생수 500ml 40개 · 정가 15,900원 → 44% 8,820원 · 본문 276자 5문단(링크·대가성 문구 없음) · 첫 댓글에 단축 링크+대가성 문구(상품 링크 카드 노출)",
        "time": "07:28",
        "url": TH1,
    },
    {
        "account": "@wjddlfdid47",
        "brief": "쿤달 허니 앤 마카다미아 바디워시 1.058L 2개 · 정가 51,000원 → 59% 20,720원 · 본문 255자 5문단(링크·대가성 문구 없음) · 첫 댓글에 단축 링크+대가성 문구(상품 링크 카드 노출)",
        "time": "07:31",
        "url": TH2,
    },
]
th["note"] = (
    "12.19 07시 회차 — 상품 사진 1장 먼저 첨부 → 본문(외부 링크·대가성 문구 없이 \"구매 링크는 첫 댓글에 남겨둘게요\") → 첫 댓글에 단축 링크+쿠팡 파트너스 대가성 문구 "
    "· @wjddlfdid47 전환은 인스타 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 경로로 처리 · 두 게시물 비로그인 HTTP 200 확인"
)

vd = ch["video"]
old_v = [it for it in vd.get("items", []) if "y5_93_wnHYU" in it.get("url", "")]
vd["badge"] = str(len(old_v) + 1)
vd["items"] = old_v + [
    {
        "account": "유튜브 오늘이슈",
        "brief": "07시 인포크링크 특가 쇼츠 A — 평창수 무라벨 생수 500ml 40개 · 정가 15,900원 → 44% 8,820원 · 38.9초 · 1080×1920 · AI 연출컷 4장+쿠팡 상품 이미지 · 제목·설명(#Shorts·프로필 링크 안내)",
        "time": "07:19",
        "url": YT,
    }
]
vd["note"] = (
    "12.19 — 01시 요청 쇼츠 1편(정은채·김충재 결별) · 07시 인포크링크 특가 쇼츠 1편(평창수 무라벨 생수) — 유튜브 쇼츠 다시 포함 첫 회차 "
    "(유튜브 스튜디오 공개 게시, 제목·설명 #Shorts·프로필 링크 안내·대가성 문구·해시태그 10개) · 비로그인 oEmbed 200 확인"
)

nv = ch["naver"]
nv["badge"] = "0"
nv["note"] = "12.19 — 오늘 발행 없음"

d["bubble"]["lines"] = [
    "01:00 <b>요청 쇼츠 1편</b> — <b>정은채·김충재 3년 열애 끝 결별</b> · 유튜브 오늘이슈 쇼츠 + 인스타 1번 jiy4_7 릴스,",
    "07:22 <b>07시 인포크링크 특가 2종</b> — <b>평창수 무라벨 생수 500ml×40</b> 15,900→<b>44% 8,820원</b>(유튜브 쇼츠·@jiy4_7·@wjddlfdid),",
    "<b>쿤달 허니 앤 마카다미아 바디워시 1.058L×2</b> 51,000→<b>59% 20,720원</b>(@wjddlfdid47 릴스·스레드) · 오늘 <b>7건</b> 발행"
]

with open(P, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print(d["date"], d["updated"])
print([(s["label"], s["value"]) for s in d["summary"]])
for c in d["channels"]:
    print(c["id"], c["badge"], len(c["items"]))
