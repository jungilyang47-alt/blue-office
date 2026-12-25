#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.25 12시 30분 인포크링크 특가 1종·4곳 게시 반영 (오늘 발행 8 → 12건)."""
import json, datetime

IG1 = "https://www.instagram.com/jiy4_7/reel/DhW3ybPNAAe/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DhW3ihMxRNq/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DhW4TakEvcK"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DhW3-qoI1W1"

path = "data.json"
d = json.load(open(path, encoding="utf-8"))
d["date"] = "12.25"

ig = [c for c in d["channels"] if c["id"] == "instagram"][0]
ig["badge"] = "6"
ig["items"].append({
    "account": "인스타 1번 jiy4_7",
    "brief": ("12시 30분 인포크링크 특가 릴스 — 코멧 코팅 논슬립 옷걸이, 그레이, 30개 · 정가 21,000원 → 71% 6,090원 · "
              "31.7초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
              "캡션 421자 21줄(문단 11개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
    "time": "13:02",
    "url": IG1,
})
ig["items"].append({
    "account": "인스타 2번 wjddlfdid47",
    "brief": ("12시 30분 인포크링크 특가 릴스(1번과 같은 상품·같은 영상) — 코멧 코팅 논슬립 옷걸이, 그레이, 30개 · 정가 21,000원 → 71% 6,090원 · "
              "31.7초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
              "캡션 421자 21줄(문단 11개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
    "time": "12:59",
    "url": IG2,
})
ig["note"] = (
    ig["note"] + " · 12:59·13:02 12시 30분 인포크링크 특가 1종(코멧 코팅 논슬립 옷걸이, 그레이, 30개 · 정가 21,000원 → 71% 6,090원 · "
    "31.7초 1080×1920 30fps · videos 명령으로 만든 움직이는 실사형 클립 4컷(각 10초) · ko-KR-InJoonNeural +12% 10구절 · -14.20 LUFS) "
    "인스타 2번 → 1번 순서로 동일 영상·동일 캡션 게시 · 인포크링크 최상단 강조·고정(link_id 9052305 · 액츠 블록 복제→편집 · 썸네일 1080×1080 · 공개 ON), "
    "직전 액츠 카드(9047834)는 비공개·고정 해제 · 단축 링크 jLd3pFKxI4(302 → lptag=AF2131179 · productId 256738242 · itemId 1073330934 · vendorItemId 5565470969) · "
    "쿠팡 상품 페이지 403 차단으로 파트너스 링크 생성 화면 수치(originPrice 21,000·salesPrice 6,090·discountRate 71)와 상품명·공식 이미지만 사용, 상품평·배송 문구 제외"
)

th = [c for c in d["channels"] if c["id"] == "threads"][0]
th["badge"] = "6"
th["items"].append({
    "account": "@wjddlfdid",
    "brief": ("코멧 코팅 논슬립 옷걸이, 그레이, 30개 · 정가 21,000원 → 71% 6,090원 · "
              "썸네일 1장 먼저 첨부 · 본문 233자 11줄(문단 6개, 외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요.\") · "
              "첫 댓글에 단축 링크(jLd3pFKxI4)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
    "time": "13:06",
    "url": TH1,
})
th["items"].append({
    "account": "@wjddlfdid47",
    "brief": ("코멧 코팅 논슬립 옷걸이, 그레이, 30개(1번과 같은 상품) · 정가 21,000원 → 71% 6,090원 · "
              "썸네일 1장 먼저 첨부 · 본문 233자 11줄(문단 6개, 외부 링크·대가성 문구 없음) · "
              "첫 댓글에 단축 링크(jLd3pFKxI4)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
    "time": "13:04",
    "url": TH2,
})
th["note"] = (
    th["note"] + " · 13:04·13:06 12시 30분 인포크링크 특가 1종(코멧 코팅 논슬립 옷걸이, 그레이, 30개 · 71% 6,090원) 스레드 @wjddlfdid47·@wjddlfdid — "
    "썸네일 1장 먼저 첨부 → 본문 233자 6문단(링크 없음, \"구매 링크는 첫 댓글에 남겨둘게요.\") → 첫 댓글에 단축 링크(jLd3pFKxI4)+대가성 문구(쿠팡 상품 카드 노출) · "
    "인스타 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 경로 · 비로그인 HTTP 200"
)

vd = [c for c in d["channels"] if c["id"] == "video"][0]
vd["note"] = (
    vd["note"] + " · 12:30 특가 쇼츠(코멧 코팅 논슬립 옷걸이, 그레이, 30개 · 31.7초 · 1080×1920 · 30fps · ko-KR-InJoonNeural +12% · -14.20 LUFS · "
    "videos 명령으로 생성한 움직이는 실사형 클립 4컷(각 10초) · 말·자막 100% 일치 10구절)도 인스타 릴스로만 게시, 유튜브 미업로드 · "
    "파일 work/inpock-1225-pm/shorts-hanger-1225.mp4(경량본 work/inpock-1225-pm/shorts-hanger-1225-mobile.mp4 4.5MB)"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "12"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>8건</b>", "오늘 <b>12건</b>")
new_lines = [
    "13:02 <b>12시 30분 인포크링크 특가 1종</b> — <b>코멧 코팅 논슬립 옷걸이, 그레이, 30개</b> 21,000→<b>71% 6,090원</b>(인포크링크 최상단 강조·고정),",
    "<b>@jiy4_7·@wjddlfdid47 릴스 + 스레드 @wjddlfdid·@wjddlfdid47</b> 4곳 모두 같은 상품으로 공개 · 유튜브는 12-20 지시로 미업로드 · 오늘 <b>12건</b> 발행,",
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
