#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.30 12:30 인포크링크 특가 1종·4곳 게시 반영 (오늘 발행 8→12건, 인스타 6·스레드 6)."""
import json, datetime, shutil, os

IG1 = "https://www.instagram.com/jiy4_7/reel/Dhjv0gPvRWV/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DhjwDC1xSYm/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DhjwhJykpoF"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DhjwNTVI_ve"

path = "data.json"
if not os.path.exists("data.json.bak_1230_inpock1230"):
    shutil.copy(path, "data.json.bak_1230_inpock1230")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = ig["items"] + [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": ("12시 30분 인포크링크 특가 릴스 — 조지아 저당라떼 커피 470ml×24개 · 정가 46,000원 → 56% 20,170원(한 병 약 840원꼴) · "
                  "39.7초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 449자 18줄(문단 8개)·프로필 링크 안내·대가성 문구·해시태그 9 · 비로그인 HTTP 200"),
        "time": "13:02",
        "url": IG1,
    },
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("12시 30분 인포크링크 특가 릴스(1번과 같은 상품·같은 영상) — 조지아 저당라떼 커피 470ml×24개 · 정가 46,000원 → 56% 20,170원 · "
                  "39.7초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 449자 18줄(문단 8개)·프로필 링크 안내·대가성 문구·해시태그 9 · 비로그인 HTTP 200"),
        "time": "13:04",
        "url": IG2,
    },
]
ig["badge"] = str(int(ig.get("badge", "0")) + 2)
ig["note"] = (
    ig["note"] + " · 13:02·13:04 12시 30분 인포크링크 특가 1종(조지아 저당라떼 커피 470ml×24개 · 정가 46,000원 → 56% 20,170원 · 한 병 약 840원꼴) 릴스 게시"
    "(39.7초 1080×1920 30fps · videos 명령으로 만든 움직이는 실사형 클립 4컷(각 10초, 40대 남성이 냉장고에서 꺼내고, 얼음 잔에 붓고, 사무실에서 마시고, 24병 냉장고를 보여줌) · "
    "speech ko-kr-storyteller-1(남성 스토리텔러) 1호흡 10구절 개별 생성 · -14.5 LUFS · 자체 합성 로파이 BGM -25dB · AI 연출 영상 푸터) · "
    "인포크링크 최상단 강조·고정(link_id 9164987 · 직전 르무통 메이트 운동화 카드 9157279 블록 복제→편집 · 썸네일 1080×1080 · 공개 ON), 직전 르무통 카드(9157279)는 비공개·고정 해제 · "
    "단축 링크 jTxbdFVo1A(200 랜딩 lptag=AF2131179 · productId 7320179472 · itemId 19647395145 · vendorItemId 93867177523 · 파트너스 화면 originPrice 46,000 · salesPrice 20,170 · discountRate 56 · 골드박스 7번) · "
    "쿠팡 상품 페이지는 차단돼 공식 상품 이미지 라벨 확인값(470ml·61kcal·고카페인 총 275mg·식약처 평균값 대비 당류 89% 라이트·커피 14.92%·콜드브루커피추출액 0.75%)만 사용, 상품평·배송 문구 없음 · "
    "게시 전 사이드바 전환으로 jiy4_7 → wjddlfdid47 확인 후 게시(4번 wjddlfdid 오게시 없음)"
)

th = ch["threads"]
th["items"] = th["items"] + [
    {
        "account": "@wjddlfdid47",
        "brief": ("조지아 저당라떼 커피 470ml×24개 · 정가 46,000원 → 56% 20,170원 · "
                  "썸네일 1장 먼저 첨부 · 본문 278자 10줄(문단 4개, 반말투, 외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글에 단축 링크(jTxbdFVo1A)+쿠팡 파트너스 대가성 문구 · 비로그인 HTTP 200"),
        "time": "13:05",
        "url": TH2,
    },
    {
        "account": "@wjddlfdid",
        "brief": ("조지아 저당라떼 커피 470ml×24개(같은 상품) · 정가 46,000원 → 56% 20,170원 · "
                  "썸네일 1장 먼저 첨부 · 본문 278자 10줄(문단 4개, 반말투, 외부 링크·대가성 문구 없음) · "
                  "첫 댓글에 단축 링크(jTxbdFVo1A)+쿠팡 파트너스 대가성 문구 · 비로그인 HTTP 200"),
        "time": "13:08",
        "url": TH1,
    },
]
th["badge"] = str(int(th.get("badge", "0")) + 2)
th["note"] = (
    th["note"] + " · 13:05·13:08 12시 30분 인포크링크 특가 1종(조지아 저당라떼 커피 470ml×24개 · 56% 20,170원) 스레드 @wjddlfdid47·@wjddlfdid — "
    "썸네일 1장 먼저 첨부 → 반말투 본문 278자 4문단(링크 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") → 첫 댓글에 단축 링크(jTxbdFVo1A)+대가성 문구 · "
    "인스타 wjddlfdid 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 · 비로그인 HTTP 200"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "12"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>8건</b> 발행", "오늘 <b>12건</b> 발행")
new_line = (
    "13:02 <b>12:30 인포크링크 특가 1종</b> — <b>조지아 저당라떼 커피 470ml×24개</b> 46,000→<b>56% 20,170원</b>"
    "(한 병 약 840원꼴 · 470ml 61kcal · 당류 89% 라이트 · 고카페인 275mg · 인포크링크 최상단 강조·고정 link_id 9164987, 직전 르무통 카드 9157279 비공개), "
    "<b>@jiy4_7·@wjddlfdid47 릴스 + 스레드 @wjddlfdid·@wjddlfdid47</b> 4곳 모두 같은 상품으로 공개(스레드는 반말투 본문·첫 댓글 링크) · "
    "ko-kr-storyteller-1 목소리(39.7초 · 1080×1920 · -14.5 LUFS) · 유튜브는 12-20 지시로 미업로드 · 오늘 <b>12건</b> 발행,"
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
