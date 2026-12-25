#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.26 07시 인포크링크 특가 1종·4곳 게시 반영 (오늘 발행 2 → 6건)."""
import json, datetime

IG1 = "https://www.instagram.com/jiy4_7/reel/DhY2hBzJLRI/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DhY2K9QRIPa/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DhY2umMEnQA"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DhY3BuJk-nu"

path = "data.json"
d = json.load(open(path, encoding="utf-8"))
d["date"] = "12.26"

ig = [c for c in d["channels"] if c["id"] == "instagram"][0]
ig["badge"] = "2"
ig["items"].append({
    "account": "인스타 1번 jiy4_7",
    "brief": ("07시 인포크링크 특가 릴스 — 피지오겔 데일리 모이스쳐 테라피 페이셜 크림, 75ml, 1개 · 정가 25,500원 → 57% 10,900원 · "
              "33.3초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
              "캡션 457자 22줄(문단 11개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
    "time": "07:30",
    "url": IG1,
})
ig["items"].append({
    "account": "인스타 2번 wjddlfdid47",
    "brief": ("07시 인포크링크 특가 릴스(1번과 같은 상품·같은 영상) — 피지오겔 데일리 모이스쳐 테라피 페이셜 크림, 75ml, 1개 · 정가 25,500원 → 57% 10,900원 · "
              "33.3초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
              "캡션 457자 22줄(문단 11개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
    "time": "07:27",
    "url": IG2,
})
ig["note"] = (
    "12.26 — 07:27·07:30 07시 인포크링크 특가 1종(피지오겔 데일리 모이스쳐 테라피 페이셜 크림, 75ml, 1개 · 정가 25,500원 → 57% 10,900원 · "
    "33.3초 1080×1920 30fps · videos 명령으로 만든 움직이는 실사형 클립 4컷(각 10초) · ko-KR-InJoonNeural +12% 10구절 · -14.1 LUFS) "
    "인스타 2번 → 1번 순서로 동일 영상·동일 캡션 게시 · 인포크링크 최상단 강조·고정(link_id 9065211 · 코멧 옷걸이 블록 복제→편집 · 썸네일 1080×1080 · 공개 ON), "
    "직전 코멧 옷걸이 카드(9052305)는 비공개·고정 해제 · 단축 링크 jMvrCYdmw0(302 → lptag=AF2131179 · productId 6492007298 · itemId 12822350 · vendorItemId 3019823343) · "
    "쿠팡 상품 페이지 403 차단으로 파트너스 링크 생성 화면 수치(originPrice 25,500·salesPrice 10,900·discountRate 57)와 상품명·공식 이미지만 사용, 상품평·배송 문구 제외"
)

th = [c for c in d["channels"] if c["id"] == "threads"][0]
th["badge"] = "2"
th["items"].append({
    "account": "@wjddlfdid",
    "brief": ("피지오겔 데일리 모이스쳐 테라피 페이셜 크림, 75ml, 1개 · 정가 25,500원 → 57% 10,900원 · "
              "썸네일 1장 먼저 첨부 · 본문 286자 11줄(문단 6개, 외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요.\") · "
              "첫 댓글에 단축 링크(jMvrCYdmw0)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
    "time": "07:32",
    "url": TH1,
})
th["items"].append({
    "account": "@wjddlfdid47",
    "brief": ("피지오겔 데일리 모이스쳐 테라피 페이셜 크림, 75ml, 1개(1번과 같은 상품) · 정가 25,500원 → 57% 10,900원 · "
              "썸네일 1장 먼저 첨부 · 본문 286자 11줄(문단 6개, 외부 링크·대가성 문구 없음) · "
              "첫 댓글에 단축 링크(jMvrCYdmw0)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
    "time": "07:34",
    "url": TH2,
})
th["note"] = (
    "12.26 — 07:32·07:34 07시 인포크링크 특가 1종(피지오겔 데일리 모이스쳐 테라피 페이셜 크림, 75ml, 1개 · 57% 10,900원) 스레드 @wjddlfdid·@wjddlfdid47 — "
    "썸네일 1장 먼저 첨부 → 본문 286자 6문단(링크 없음, \"구매 링크는 첫 댓글에 남겨둘게요.\") → 첫 댓글에 단축 링크(jMvrCYdmw0)+대가성 문구(쿠팡 상품 카드 노출) · "
    "인스타 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 경로 · 비로그인 HTTP 200"
)

vd = [c for c in d["channels"] if c["id"] == "video"][0]
vd["note"] = (
    vd["note"] + " · 07시 특가 쇼츠(피지오겔 데일리 모이스쳐 테라피 페이셜 크림, 75ml, 1개 · 33.3초 · 1080×1920 · 30fps · ko-KR-InJoonNeural +12% · -14.1 LUFS · "
    "videos 명령으로 생성한 움직이는 실사형 클립 4컷(각 10초) · 말·자막 100% 일치 10구절)도 인스타 릴스로만 게시, 유튜브 미업로드 · "
    "파일 work/inpock-1226/shorts-physiogel-1226.mp4(경량본 work/inpock-1226/shorts-physiogel-1226-mobile.mp4 6.1MB)"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "6"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>2건</b>", "오늘 <b>6건</b>")
new_lines = [
    "07:30 <b>07시 인포크링크 특가 1종</b> — <b>피지오겔 데일리 모이스쳐 테라피 페이셜 크림, 75ml</b> 25,500→<b>57% 10,900원</b>(인포크링크 최상단 강조·고정),",
    "<b>@jiy4_7·@wjddlfdid47 릴스 + 스레드 @wjddlfdid·@wjddlfdid47</b> 4곳 모두 같은 상품으로 공개 · 유튜브는 12-20 지시로 미업로드 · 오늘 <b>6건</b> 발행,",
]
if lines and lines[-1].startswith("참고"):
    lines[len(lines) - 1:len(lines) - 1] = new_lines
else:
    lines.extend(new_lines)

d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")
json.dump(d, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]])
for c in d["channels"]:
    print(c["id"], c.get("badge"), len(c.get("items", [])))
for l in d["bubble"]["lines"]:
    print("-", l[:200])
