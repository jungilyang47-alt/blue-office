#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.21 12시 30분 인포크링크 특가 1종·4곳 게시 반영 (오늘 발행 8 → 12건).

- 상품: 하이뮨 프로틴 밸런스 액티브 오리지널, 250ml, 18개 · 정가 28,000원 → 14% 24,000원 (10ml당 53원꼴)
  → 인포크링크 최상단 강조·고정(link_id 8960327) + 인스타 1번 jiy4_7 릴스 + 인스타 2번 wjddlfdid47 릴스
  + 스레드 @wjddlfdid + 스레드 @wjddlfdid47
- 유튜브 쇼츠·커뮤니티 미업로드(12-20 지시), 4곳 모두 같은 상품.
"""
import json, datetime

IG1 = "https://www.instagram.com/jiy4_7/reel/DhMjbDmhhv4/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DhMjqIFRxQb/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DhMj-lrEq9e"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DhMkT9uE5fI"

p = "data.json"
d = json.load(open(p, encoding="utf-8"))
d["date"] = "12.21"
ch = {c["id"]: c for c in d["channels"]}

# ---- instagram ----
ig = ch["instagram"]
ig["items"] = ig["items"] + [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": ("12시 30분 인포크링크 특가 릴스 — 하이뮨 프로틴 밸런스 액티브 오리지널, 250ml, 18개 · 정가 28,000원 → 14% 24,000원(10ml당 53원꼴) · "
                  "48.6초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 548자 20줄·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "12:52",
        "url": IG1,
    },
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("12시 30분 인포크링크 특가 릴스(1번과 같은 상품·같은 영상) — 하이뮨 프로틴 밸런스 액티브 오리지널, 250ml, 18개 · 정가 28,000원 → 14% 24,000원(10ml당 53원꼴) · "
                  "48.6초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 548자 20줄·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "12:54",
        "url": IG2,
    },
]
ig["badge"] = str(len(ig["items"]))
ig["note"] = (
    ig["note"] +
    " · 12:52·12:54 12시 30분 인포크링크 회차 — 인스타 1번 jiy4_7·2번 wjddlfdid47 모두 오늘의 특가 1종(하이뮨 프로틴 밸런스 액티브 오리지널 250ml×18개, 정가 28,000원 → 14% 24,000원·10ml당 53원꼴)을 "
    "같은 쇼츠 영상·같은 캡션으로 게시(12-20 지시 \"한 가지 제품으로 통일\" 반영) · 두 릴스 모두 9:16 원본 1080×1920·30fps, AI 레이블 OFF·FB 공유 OFF, 캡션에 프로필 링크 안내·대가성 문구·해시태그 10, 비로그인 HTTP 200 · "
    "쿠팡 상품 페이지 정상 확인(상품평 29,055개·한 달간 7,000명 이상 구매·소비기한 2027-02-28 이후·단백질 20g·BCAA 4,500mg·130kcal·밀크쉐이크 맛·무료배송) · 유튜브는 12-20 지시로 미업로드"
)

# ---- threads ----
th = ch["threads"]
th["items"] = th["items"] + [
    {
        "account": "@wjddlfdid",
        "brief": ("하이뮨 프로틴 밸런스 액티브 오리지널, 250ml, 18개 · 정가 28,000원 → 14% 24,000원(10ml당 53원꼴) · "
                  "본문 368자 7문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요\") · "
                  "첫 댓글에 단축 링크(jEAwOJpYTA)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "12:56",
        "url": TH1,
    },
    {
        "account": "@wjddlfdid47",
        "brief": ("하이뮨 프로틴 밸런스 액티브 오리지널, 250ml, 18개(1번과 같은 상품) · 정가 28,000원 → 14% 24,000원(10ml당 53원꼴) · "
                  "본문 368자 7문단(외부 링크·대가성 문구 없음) · "
                  "첫 댓글에 단축 링크(jEAwOJpYTA)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "12:58",
        "url": TH2,
    },
]
th["badge"] = str(len(th["items"]))
th["note"] = (
    th["note"] +
    " · 12:56·12:58 12시 30분 회차 — 상품 사진 1장 먼저 첨부 → 본문(외부 링크·대가성 문구 없이 \"구매 링크는 첫 댓글에 남겨둘게요\") → 첫 댓글에 단축 링크(jEAwOJpYTA)+쿠팡 파트너스 대가성 문구 · "
    "두 계정 모두 같은 상품(하이뮨 프로틴 밸런스 액티브 오리지널 250ml×18개) · @wjddlfdid47 전환은 인스타 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 경로로 처리 · 두 게시물 비로그인 HTTP 200 확인"
)

# ---- video ----
vd = ch["video"]
vd["note"] = (
    vd["note"] +
    " · 12시 30분 특가 쇼츠(하이뮨 프로틴 밸런스 액티브 오리지널 250ml×18개 · 48.6초 · 1080×1920 · 30fps · ko-KR-InJoonNeural +12% · -14.14 LUFS · 14컷 AI 연출컷 4장+쿠팡 상품 이미지)도 "
    "인스타 릴스로만 게시, 유튜브 미업로드 · 파일 work/inpock-1221b/shorts-himune-1221b.mp4(경량본 work/inpock-1221b/shorts-himune-1221b-mobile.mp4 4.5MB)"
)

# ---- summary ----
for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "12"
    if s.get("label") == "업로드 대기":
        s["value"] = "4"
    if s.get("label") == "임시저장":
        s["value"] = "0"

# ---- bubble ----
lines = d["bubble"]["lines"]
new_line = (
    "12:52 <b>12시 30분 인포크링크 특가 1종</b> — <b>하이뮨 프로틴 밸런스 액티브 250ml×18개</b> 28,000→<b>14% 24,000원</b>(10ml당 53원꾼 · "
    "인포크링크 최상단 강조·고정), <b>@jiy4_7·@wjddlfdid47 릴스 + 스레드 @wjddlfdid·@wjddlfdid47</b> 4곳 모두 같은 상품으로 공개 · "
    "유튜브는 12-20 지시로 미업로드 · 오늘 <b>12건</b> 발행,"
)
new_line = new_line.replace("53원꾼", "53원꼴")
if len(lines) >= 1 and lines[-1].startswith("참고"):
    lines.insert(len(lines) - 1, new_line)
else:
    lines.append(new_line)

d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]})
print("bubble lines:", len(d["bubble"]["lines"]))
for i, l in enumerate(d["bubble"]["lines"]):
    print(i, l[:110])
