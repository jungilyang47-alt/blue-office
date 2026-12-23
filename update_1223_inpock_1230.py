#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.23 12시 30분 인포크링크 특가 1종·4곳 게시 반영 (오늘 발행 8 → 12건)."""
import json

IG1 = "https://www.instagram.com/jiy4_7/reel/DhRtB3vuW07/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DhRszclxcU6/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DhRtd8jEoRo"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DhRtNVKErXn"

path = "data.json"
d = json.load(open(path, encoding="utf-8"))
d["date"] = "12.23"

ig = [c for c in d["channels"] if c["id"] == "instagram"][0]
ig["badge"] = "6"
ig["items"].append({
    "account": "인스타 1번 jiy4_7",
    "brief": ("12시 30분 인포크링크 특가 릴스 — 아모스 탱탱 아이클레이 스노우매직 벌크 800g · 정가 55,000원 → 59% 22,250원 · "
              "30.4초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
              "캡션 446자 19줄(문단 8개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
    "time": "12:53",
    "url": IG1,
})
ig["items"].append({
    "account": "인스타 2번 wjddlfdid47",
    "brief": ("12시 30분 인포크링크 특가 릴스(1번과 같은 상품·같은 영상) — 아모스 탱탱 아이클레이 스노우매직 벌크 800g · 정가 55,000원 → 59% 22,250원 · "
              "30.4초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
              "캡션 446자 19줄(문단 8개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
    "time": "12:50",
    "url": IG2,
})
ig["note"] = (
    ig["note"] + " · 12:50·12:53 12시 30분 인포크링크 특가 1종(아모스 탱탱 아이클레이 스노우매직 벌크 800g · 정가 55,000원→59% 22,250원 · "
    "30.4초 1080×1920 30fps · videos 명령으로 만든 움직이는 실사형 클립 4컷(각 10초) · ko-KR-InJoonNeural +12% 9구절 · -14.10 LUFS) 인스타 2번·1번 순서로 동일 영상·동일 캡션 게시 · "
    "인포크링크 최상단 강조·고정(link_id 9007634 · 센카 블록 복제→편집 · 썸네일 1080×1080 · 공개 ON · 고정·강조), 직전 07시 센카 카드(9001779)는 비공개·고정 해제 · "
    "단축 링크 jHTU0Ab5y0(302 → lptag=AF2131179 · productId 8535269393 · itemId 108954289 · vendorItemId 3211857176) · "
    "쿠팡 상품 페이지 403 차단으로 파트너스 링크 생성 화면 수치(originPrice 55,000·salesPrice 22,250·discountRate 59)와 상품명·이미지 표기(800g · Snow Magic Clay · 하얗고 부드러운)만 사용, 상품평·배송 문구 제외"
)

th = [c for c in d["channels"] if c["id"] == "threads"][0]
th["badge"] = "6"
th["items"].append({
    "account": "@wjddlfdid",
    "brief": ("아모스 탱탱 아이클레이 스노우매직 벌크 800g · 정가 55,000원 → 59% 22,250원 · "
              "썸네일 1장 먼저 첨부 · 본문 280자 10줄(문단 5개, 외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요.\") · "
              "첫 댓글에 단축 링크(jHTU0Ab5y0)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
    "time": "12:56",
    "url": TH1,
})
th["items"].append({
    "account": "@wjddlfdid47",
    "brief": ("아모스 탱탱 아이클레이 스노우매직 벌크 800g(1번과 같은 상품) · 정가 55,000원 → 59% 22,250원 · "
              "썸네일 1장 먼저 첨부 · 본문 280자 10줄(문단 5개, 외부 링크·대가성 문구 없음) · "
              "첫 댓글에 단축 링크(jHTU0Ab5y0)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
    "time": "12:54",
    "url": TH2,
})
th["note"] = (
    th["note"] + " · 12:54·12:56 12시 30분 인포크링크 특가 1종(아모스 탱탱 아이클레이 스노우매직 벌크 800g · 59% 22,250원) 스레드 @wjddlfdid47·@wjddlfdid — "
    "썸네일 1장 먼저 첨부 → 본문 280자 5문단(링크 없음, \"구매 링크는 첫 댓글에 남겨둘게요.\") → 첫 댓글에 단축 링크(jHTU0Ab5y0)+대가성 문구(쿠팡 상품 카드 노출) · "
    "인스타 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 경로 · 비로그인 HTTP 200"
)

vd = [c for c in d["channels"] if c["id"] == "video"][0]
vd["note"] = (
    vd["note"] + " · 12:30 특가 쇼츠(아모스 탱탱 아이클레이 스노우매직 벌크 800g · 30.4초 · 1080×1920 · 30fps · -14.10 LUFS · videos 클립 4컷 · 9구절)도 인스타 릴스로만 게시, 유튜브 미업로드 · "
    "파일 work/inpock-1223b/shorts-clay-1223.mp4(경량본 work/inpock-1223b/shorts-clay-1223-mobile.mp4 5.5MB)"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "12"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>8건</b>", "오늘 <b>12건</b>")
new_lines = [
    "12:50 <b>12시 30분 인포크링크 특가 1종</b> — <b>아모스 탱탱 아이클레이 스노우매직 벌크 800g</b> 55,000→<b>59% 22,250원</b>(하얗고 부드러운 클레이 · 인포크링크 최상단 강조·고정),",
    "<b>@jiy4_7·@wjddlfdid47 릴스 + 스레드 @wjddlfdid·@wjddlfdid47</b> 4곳 모두 같은 상품으로 공개 · 유튜브는 12-20 지시로 미업로드 · 오늘 <b>12건</b> 발행,",
]
if lines and lines[-1].startswith("참고"):
    lines[len(lines) - 1:len(lines) - 1] = new_lines
else:
    lines.extend(new_lines)

d["updated"] = "2026-12-23T12:56:00+09:00"
json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]])
for c in d["channels"]:
    print(c["id"], c.get("badge"), len(c.get("items", [])))
print("bubble lines:", len(d["bubble"]["lines"]))
