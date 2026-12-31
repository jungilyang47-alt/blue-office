#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 01.01 07:00 인포크링크 특가 1종·4곳 게시 반영 (오늘 발행 1→5건, 인스타 2·스레드 2)."""
import json, datetime, shutil, os

IG1 = "https://www.instagram.com/jiy4_7/reel/DhoTIrZOzMz/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DhoTcQrxJm4/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DhoUDd8EiSn"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DhoTwMPk7zj"

path = "data.json"
if not os.path.exists("data.json.bak_0101_inpock0700"):
    shutil.copy(path, "data.json.bak_0101_inpock0700")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = ig["items"] + [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": ("07시 인포크링크 특가 릴스 — 깨끗한나라 데일리 천연펄프 키친타월 8롤 · 정가 8,500원 → 28% 6,060원 · "
                  "37.8초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 423자 18줄(문단 7개)·프로필 링크 안내·대가성 문구·해시태그 9 · 비로그인 HTTP 200"),
        "time": "07:28",
        "url": IG1,
    },
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("07시 인포크링크 특가 릴스(1번과 같은 상품·같은 영상) — 깨끗한나라 데일리 천연펄프 키친타월 8롤 · 정가 8,500원 → 28% 6,060원 · "
                  "37.8초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 423자 18줄(문단 7개)·프로필 링크 안내·대가성 문구·해시태그 9 · 비로그인 HTTP 200"),
        "time": "07:30",
        "url": IG2,
    },
]
ig["badge"] = str(int(ig.get("badge", "0")) + 2)
ig["note"] = (
    ig["note"].replace("01.01 — 오늘 발행 없음(07:00 인포크링크 회차 전)",
                       "01.01 — 07:28·07:30 07시 인포크링크 특가 1종(깨끗한나라 데일리 천연펄프 키친타월 8롤 · 정가 8,500원 → 28% 6,060원) 릴스 게시")
    + " · 07시 특가: 37.8초 1080×1920 30fps · videos 명령으로 만든 움직이는 실사형 클립 4컷(각 10초, 40대 남성이 주방에서 기름 튄 인덕션을 키친타월로 닦고, 물 묻은 손을 닦고, 제품을 들어 보임) · "
    "speech ko-kr-storyteller-1(남성 스토리텔러) 1호흡 10구절 개별 생성 · -14.21 LUFS · 자체 합성 로파이 BGM -25dB · AI 연출 영상 푸터 · "
    "인포크링크 최상단 강조·고정(link_id 9206531 · 직전 티피링크 RE305 카드 9191783 블록 복제→편집 · 썸네일 1080×1080 · 공개 ON), 직전 티피링크 카드(9191783)는 비공개·고정 해제 · "
    "단축 링크 jWsFNmG7AO(302 lptag=AF2131179 · productId 7660554607 · itemId 24566083969 · vendorItemId 3000140916 · 파트너스 화면 originPrice 8,500 · salesPrice 6,060 · discountRate 28 · 골드박스 1번) · "
    "쿠팡 상품 페이지는 차단돼 파트너스 수치와 공식 상품 이미지(150매×8롤·100% 천연펄프·무형광·더블에어홀·평평한 원단)에서 확인된 사실만 사용, 상품평·배송 문구 없음 · "
    "세션 시작 인스타 wjddlfdid47 로그인 상태 → 사이드바 전환으로 jiy4_7 확인 후 게시 → wjddlfdid47 전환 후 게시(4번 wjddlfdid 오게시 없음)"
)

th = ch["threads"]
th["items"] = th["items"] + [
    {
        "account": "@wjddlfdid",
        "brief": ("깨끗한나라 데일리 천연펄프 키친타월 8롤 · 정가 8,500원 → 28% 6,060원 · "
                  "썸네일 1장 먼저 첨부 · 본문 251자 10줄(문단 4개, 반말투, 외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글에 단축 링크(jWsFNmG7AO)+쿠팡 파트너스 대가성 문구 · 비로그인 HTTP 200"),
        "time": "07:35",
        "url": TH1,
    },
    {
        "account": "@wjddlfdid47",
        "brief": ("깨끗한나라 데일리 천연펄프 키친타월 8롤(같은 상품) · 정가 8,500원 → 28% 6,060원 · "
                  "썸네일 1장 먼저 첨부 · 본문 251자 10줄(문단 4개, 반말투, 외부 링크·대가성 문구 없음) · "
                  "첫 댓글에 단축 링크(jWsFNmG7AO)+쿠팡 파트너스 대가성 문구 · 비로그인 HTTP 200"),
        "time": "07:32",
        "url": TH2,
    },
]
th["badge"] = str(int(th.get("badge", "0")) + 2)
th["note"] = (
    th["note"].replace("01.01 — 오늘 발행 없음(07:00 인포크링크 회차 전)",
                       "01.01 — 07:35·07:32 07시 인포크링크 특가 1종(깨끗한나라 데일리 천연펄프 키친타월 8롤 · 28% 6,060원) 스레드 @wjddlfdid·@wjddlfdid47 게시")
    + " · 썸네일 1장 먼저 첨부 → 반말투 본문 251자 4문단(링크 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") → 첫 댓글에 단축 링크(jWsFNmG7AO)+대가성 문구 · "
    "스레드 @wjddlfdid47 세션으로 먼저 게시 → 인스타 wjddlfdid 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인(@wjddlfdid)으로 게시 · 비로그인 HTTP 200"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "5"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>1건</b> 발행", "오늘 <b>5건</b> 발행")
new_line = (
    "07:28 <b>07:00 인포크링크 특가 1종</b> — <b>깨끗한나라 데일리 천연펄프 키친타월, 8롤</b> 8,500→<b>28% 6,060원</b>"
    "(150매×8롤·100% 천연펄프·무형광 · 인포크링크 최상단 강조·고정 link_id 9206531, 직전 티피링크 RE305 카드 9191783 비공개), "
    "<b>@jiy4_7·@wjddlfdid47 릴스 + 스레드 @wjddlfdid·@wjddlfdid47</b> 4곳 모두 같은 상품으로 공개(스레드는 반말투 본문·첫 댓글 링크) · "
    "ko-kr-storyteller-1 목소리(37.8초 · 1080×1920 · -14.2 LUFS) · 쿠팡 상품 페이지 차단 → 파트너스 수치·공식 이미지 확인값만 사용 · 유튜브는 12-20 지시로 미업로드 · 오늘 <b>5건</b> 발행,"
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
