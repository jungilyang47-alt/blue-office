#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.29 07:00 인포크링크 특가 1종·4곳 게시 반영 (오늘 발행 1→5건, 인스타 0→2·스레드 0→2)."""
import json, datetime, shutil, os

IG1 = "https://www.instagram.com/jiy4_7/reel/DhglFLEhZvN/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DhglYxzRngD/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DhglmAzEtSl"
TH2 = "https://www.threads.com/@wjddlfdid47/post/Dhgl2zBE5aj"

path = "data.json"
if not os.path.exists("data.json.bak_1229_inpock0700"):
    shutil.copy(path, "data.json.bak_1229_inpock0700")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = ig["items"] + [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": ("07시 인포크링크 특가 릴스 — 얼라이브 원스데일리 포 맨 멀티비타민, 60정, 1개 · 정가 35,000원 → 47% 18,320원(한 정당 305원꼴 · 60정=두 달 가까이) · "
                  "38.7초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 479자 19줄(문단 10개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "07:30",
        "url": IG1,
    },
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("07시 인포크링크 특가 릴스(1번과 같은 상품·같은 영상) — 얼라이브 원스데일리 포 맨 멀티비타민, 60정, 1개 · 정가 35,000원 → 47% 18,320원 · "
                  "38.7초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 479자 19줄(문단 10개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "07:33",
        "url": IG2,
    },
]
ig["badge"] = str(int(ig.get("badge", "0")) + 2)
ig["note"] = (
    "12.29 — 07:30·07:33 07시 인포크링크 특가 1종(얼라이브 원스데일리 포 맨 멀티비타민, 60정, 1개 · 정가 35,000원 → 47% 18,320원 · 한 정당 305원꼴 · "
    "38.7초 1080×1920 30fps · videos 명령으로 만든 움직이는 실사형 클립 4컷(각 10초, 성인 남성 1인 · 아침 주방에서 병을 살펴보고 한 정을 덜어 물과 함께 먹고 엄지척) · "
    "speech ko-kr-storyteller-1(남성 스토리텔러) 1호흡 10구절 개별 생성 · -14.2 LUFS · 자체 합성 로파이 BGM -25dB) "
    "인스타 1번 → 2번 순서로 동일 영상·동일 캡션 게시 · 인포크링크 최상단 강조·고정(link_id 9132415 · 직전 12-28 낮 파워에이드 제로 블록 9114362 복제→편집 · 썸네일 1080×1080 · 공개 ON), "
    "직전 파워에이드 카드(9114362)는 비공개·고정 해제 · 단축 링크 jRufhEdmxy(302 → lptag=AF2131179 · productId 9405085004 · itemId 27689992950 · vendorItemId 3000065023) · "
    "쿠팡 상품 페이지는 차단(사용권한 없음·Access Denied)돼 파트너스 화면 수치(originPrice 35,000 · salesPrice 18,320 · discountRate 47)와 공식 썸네일 확인값(내용량 95.2g = 1,586mg×60정 · "
    "건강기능식품 멀티비타민&미네랄 · MADE IN USA)만 사용, 상품평·배송 문구 없음 · 공개 목록 상단의 새 카드 '충전선 세 개가 하나로 3in1 무선충전기'(9121812)·'젖은 신발 냄새까지 싹 신발건조기'(9115704) 등 "
    "내 카드가 아닌 카드는 손대지 않고 유지 · 세션 시작 시 인스타가 4번 wjddlfdid로 열려 있어 게시 전 사이드바 전환으로 jiy4_7→wjddlfdid47 확인 후 게시"
)

th = ch["threads"]
th["items"] = th["items"] + [
    {
        "account": "@wjddlfdid",
        "brief": ("얼라이브 원스데일리 포 맨 멀티비타민, 60정, 1개 · 정가 35,000원 → 47% 18,320원 · "
                  "썸네일 1장 먼저 첨부 · 본문 281자 11줄(문단 6개, 반말투, 외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글에 단축 링크(jRufhEdmxy)+쿠팡 파트너스 대가성 문구 · 비로그인 HTTP 200"),
        "time": "07:34",
        "url": TH1,
    },
    {
        "account": "@wjddlfdid47",
        "brief": ("얼라이브 원스데일리 포 맨 멀티비타민, 60정, 1개(같은 상품) · 정가 35,000원 → 47% 18,320원 · "
                  "썸네일 1장 먼저 첨부 · 본문 281자 11줄(문단 6개, 반말투, 외부 링크·대가성 문구 없음) · "
                  "첫 댓글에 단축 링크(jRufhEdmxy)+쿠팡 파트너스 대가성 문구 · 비로그인 HTTP 200"),
        "time": "07:37",
        "url": TH2,
    },
]
th["badge"] = str(int(th.get("badge", "0")) + 2)
th["note"] = (
    "12.29 — 07:34·07:37 07시 인포크링크 특가 1종(얼라이브 멀티비타민 60정 · 47% 18,320원) 스레드 @wjddlfdid·@wjddlfdid47 — "
    "썸네일 1장 먼저 첨부 → 반말투 본문 281자 6문단(링크 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") → 첫 댓글에 단축 링크(jRufhEdmxy)+대가성 문구 · "
    "세션 시작 시 스레드 @wjddlfdid 로그인 상태로 게시 후 로그아웃 → 인스타 wjddlfdid47 전환 → threads.com/login 원클릭 로그인으로 @wjddlfdid47 게시 · 비로그인 HTTP 200"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "5"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>1건</b> 발행", "오늘 <b>5건</b> 발행")
new_line = (
    "07:30 <b>07시 인포크링크 특가 1종</b> — <b>얼라이브 원스데일리 포 맨 멀티비타민, 60정, 1개</b> 35,000→<b>47% 18,320원</b>"
    "(한 정당 305원꼴 · 내용량 95.2g 1,586mg×60정 · 미국산 멀티비타민&미네랄 · 인포크링크 최상단 강조·고정 link_id 9132415, 직전 파워에이드 카드 9114362 비공개), "
    "<b>@jiy4_7·@wjddlfdid47 릴스 + 스레드 @wjddlfdid·@wjddlfdid47</b> 4곳 모두 같은 상품으로 공개(스레드는 반말투 본문·첫 댓글 링크) · "
    "ko-kr-storyteller-1 목소리(38.7초 · 1080×1920 · -14.2 LUFS) · 유튜브는 12-20 지시로 미업로드 · 오늘 <b>5건</b> 발행,"
)
if len(lines) >= 1 and lines[-1].startswith("참고"):
    lines.insert(len(lines) - 1, new_line)
else:
    lines.append(new_line)

with open(path, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")

print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]},
      "| items:", {c["id"]: len(c.get("items", [])) for c in d["channels"]})
