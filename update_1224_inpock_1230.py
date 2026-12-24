#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.24 12시 30분 인포크링크 특가 1종·4곳 게시 반영 (오늘 발행 1 → 5건)."""
import json

IG1 = "https://www.instagram.com/jiy4_7/reel/DhUSpwIBOrK/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DhUS43VRk3C/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DhUTCIFEqLc"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DhUTPt3EtEA"

path = "data.json"
d = json.load(open(path, encoding="utf-8"))
d["date"] = "12.24"

ig = [c for c in d["channels"] if c["id"] == "instagram"][0]
ig["badge"] = "2"
ig["items"].append({
    "account": "인스타 1번 jiy4_7",
    "brief": ("12시 30분 인포크링크 특가 릴스 — 2026년형 NICESUN 고온 스팀청소기 1300W 7in1 멀티 스팀클리너(화이트·STM200) · 정가 148,000원 → 55% 65,450원 · "
              "34.5초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
              "캡션 447자 18줄(문단 8개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
    "time": "12:59",
    "url": IG1,
})
ig["items"].append({
    "account": "인스타 2번 wjddlfdid47",
    "brief": ("12시 30분 인포크링크 특가 릴스(1번과 같은 상품·같은 영상) — 2026년형 NICESUN 고온 스팀청소기 1300W 7in1 멀티 스팀클리너(화이트·STM200) · 정가 148,000원 → 55% 65,450원 · "
              "34.5초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
              "캡션 447자 18줄(문단 8개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
    "time": "13:01",
    "url": IG2,
})
ig["note"] = (
    "12.24 — 12:59·13:01 12시 30분 인포크링크 특가 1종(NICESUN 고온 스팀청소기 1300W 7in1 멀티 스팀클리너 · 정가 148,000원→55% 65,450원 · "
    "34.5초 1080×1920 30fps · videos 명령으로 만든 움직이는 실사형 클립 4컷(각 10초) · ko-KR-InJoonNeural +12% 10구절 · -14.16 LUFS) 인스타 1번·2번 순서로 동일 영상·동일 캡션 게시 · "
    "인포크링크 최상단 강조·고정(link_id 9032237 · 아모스 블록 복제→편집 · 썸네일 1080×1080 · 공개 ON · 고정·강조), 직전 아모스 카드(9007634)는 비공개·고정 해제 · "
    "단축 링크 jJzlzq53pQ(302 → lptag=AF2131179 · productId 9625166204 · itemId 28744812055 · vendorItemId 95659056340) · "
    "쿠팡 상품 페이지 403 차단으로 파트너스 링크 생성 화면 수치(originPrice 148,000·salesPrice 65,450·discountRate 55)와 상품명·이미지만 사용, 상품평·배송 문구 제외 · 07시 회차 없음"
)

th = [c for c in d["channels"] if c["id"] == "threads"][0]
th["badge"] = "2"
th["items"].append({
    "account": "@wjddlfdid",
    "brief": ("NICESUN 고온 스팀청소기 1300W 7in1 멀티 스팀클리너(화이트·STM200) · 정가 148,000원 → 55% 65,450원 · "
              "썸네일 1장 먼저 첨부 · 본문 273자 9줄(문단 5개, 외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요.\") · "
              "첫 댓글에 단축 링크(jJzlzq53pQ)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
    "time": "13:02",
    "url": TH1,
})
th["items"].append({
    "account": "@wjddlfdid47",
    "brief": ("NICESUN 고온 스팀청소기 1300W 7in1 멀티 스팀클리너(1번과 같은 상품) · 정가 148,000원 → 55% 65,450원 · "
              "썸네일 1장 먼저 첨부 · 본문 273자 9줄(문단 5개, 외부 링크·대가성 문구 없음) · "
              "첫 댓글에 단축 링크(jJzlzq53pQ)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
    "time": "13:04",
    "url": TH2,
})
th["note"] = (
    "12.24 — 13:02·13:04 12시 30분 인포크링크 특가 1종(NICESUN 고온 스팀청소기 1300W 7in1 멀티 스팀클리너 · 55% 65,450원) 스레드 @wjddlfdid·@wjddlfdid47 — "
    "썸네일 1장 먼저 첨부 → 본문 273자 5문단(링크 없음, \"구매 링크는 첫 댓글에 남겨둘게요.\") → 첫 댓글에 단축 링크(jJzlzq53pQ)+대가성 문구(쿠팡 상품 카드 노출) · "
    "인스타 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 경로 · 비로그인 HTTP 200 · 07시 회차 없음"
)

vd = [c for c in d["channels"] if c["id"] == "video"][0]
vd["note"] = (
    vd["note"] + " · 12:30 특가 쇼츠(NICESUN 고온 스팀청소기 1300W 7in1 · 34.5초 · 1080×1920 · 30fps · -14.16 LUFS · videos 클립 4컷 · 10구절)도 인스타 릴스로만 게시, 유튜브 미업로드 · "
    "파일 work/inpock-1224/shorts-steam-1224.mp4(경량본 work/inpock-1224/shorts-steam-1224-mobile.mp4 5.2MB)"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "5"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>1건</b>", "오늘 <b>5건</b>")
new_lines = [
    "12:59 <b>12시 30분 인포크링크 특가 1종</b> — <b>2026년형 NICESUN 고온 스팀청소기 1300W 7in1 멀티 스팀클리너(화이트·STM200)</b> 148,000→<b>55% 65,450원</b>(인포크링크 최상단 강조·고정),",
    "<b>@jiy4_7·@wjddlfdid47 릴스 + 스레드 @wjddlfdid·@wjddlfdid47</b> 4곳 모두 같은 상품으로 공개 · 유튜브는 12-20 지시로 미업로드 · 오늘 <b>5건</b> 발행,",
]
if lines and lines[-1].startswith("참고"):
    lines[len(lines) - 1:len(lines) - 1] = new_lines
else:
    lines.extend(new_lines)

d["updated"] = "2026-12-24T13:04:00+09:00"
json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]])
for c in d["channels"]:
    print(c["id"], c.get("badge"), len(c.get("items", [])))
print("bubble lines:", len(d["bubble"]["lines"]))
