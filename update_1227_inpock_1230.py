#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.27 12:30 인포크링크 특가 1종·4곳 게시 반영 (오늘 발행 8→12건, 인스타 4→6·스레드 4→6)."""
import json, datetime, shutil, os

IG1 = "https://www.instagram.com/jiy4_7/reel/DhcAUt3h9Lr/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DhcAFjJRnaD/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DhcAyQ5kqI2"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DhcAfn-o-S5"

path = "data.json"
if not os.path.exists("data.json.bak_1227_inpock1230"):
    shutil.copy(path, "data.json.bak_1227_inpock1230")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = ig["items"] + [
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("12:30 인포크링크 특가 릴스 — 2장세트 남자 기모 트레이닝바지(남녀공용, Tanlz-609) · 정가 49,800원 → 65% 17,090원 · "
                  "33.5초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 423자 20줄(문단 10개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "12:50",
        "url": IG2,
    },
    {
        "account": "인스타 1번 jiy4_7",
        "brief": ("12:30 인포크링크 특가 릴스(2번과 같은 상품·같은 영상) — 2장세트 남자 기모 트레이닝바지(남녀공용, Tanlz-609) · 정가 49,800원 → 65% 17,090원 · "
                  "33.5초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 423자 20줄(문단 10개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "12:52",
        "url": IG1,
    },
]
ig["badge"] = str(int(ig.get("badge", "0")) + 2)
ig["note"] = (
    ig["note"] + " · 12:50·12:52 12:30 인포크링크 특가 1종(2장세트 남자 기모 트레이닝바지 가을 겨울 츄리닝바지 스트레이트 일자 팬츠 남녀공용 Tanlz-609 · 정가 49,800원 → 65% 17,090원 · "
    "33.47초 1080×1920 30fps · videos 명령으로 만든 움직이는 실사형 클립 4컷(각 10초) · ko-KR-InJoonNeural +12% 10구절 · -14.2 LUFS · 한 벌당 8,545원꼴) "
    "인스타 2번 → 1번 순서로 동일 영상·동일 캡션 게시 · 인포크링크 최상단 강조·고정(link_id 9090240 · 직전 필립스 블록 복제→편집 · 썸네일 1080×1080 · 공개 ON), 직전 필립스 카드(9085520)는 비공개·고정 해제 · "
    "단축 링크 jOxnPfzU6u(302 → lptag=AF2131179 · productId 9072743191 · itemId 26646919938 · vendorItemId 93619507276) · "
    "쿠팡 상품 페이지 403 차단으로 파트너스 링크 생성 화면 수치(originPrice 49,800·salesPrice 17,090·discountRate 65)와 상품명·공식 이미지 사용, 상품평·배송 문구 제외 · "
    "공개 목록의 새 카드('무딘 칼, 홈에 넣고 당기면 끝 4in1 논슬립 칼갈이' 9087483)는 내 카드가 아니라 손대지 않고 유지 · 공개 전후 102개·제거 9085520·추가 9090240·나머지 100개 순서 보존"
)

th = ch["threads"]
th["items"] = th["items"] + [
    {
        "account": "@wjddlfdid47",
        "brief": ("2장세트 남자 기모 트레이닝바지(남녀공용) · 정가 49,800원 → 65% 17,090원 · "
                  "썸네일 1장 먼저 첨부 · 본문 250자 11줄(문단 6개, 반말투, 외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글에 단축 링크(jOxnPfzU6u)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "12:53",
        "url": TH2,
    },
    {
        "account": "@wjddlfdid",
        "brief": ("2장세트 남자 기모 트레이닝바지(남녀공용, 1번과 같은 상품) · 정가 49,800원 → 65% 17,090원 · "
                  "썸네일 1장 먼저 첨부 · 본문 250자 11줄(문단 6개, 반말투, 외부 링크·대가성 문구 없음) · "
                  "첫 댓글에 단축 링크(jOxnPfzU6u)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "12:56",
        "url": TH1,
    },
]
th["badge"] = str(int(th.get("badge", "0")) + 2)
th["note"] = (
    th["note"] + " · 12:53·12:56 12:30 인포크링크 특가 1종(2장세트 남자 기모 트레이닝바지 · 65% 17,090원) 스레드 @wjddlfdid47·@wjddlfdid — "
    "썸네일 1장 먼저 첨부 → 반말투 본문 250자 6문단(링크 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") → 첫 댓글에 단축 링크(jOxnPfzU6u)+대가성 문구(쿠팡 상품 카드 노출, @wjddlfdid47 댓글 12:54 · @wjddlfdid 댓글 12:57) · "
    "세션 시작 시 스레드 @wjddlfdid47 로그인 상태로 게시 후 로그아웃 → 인스타 wjddlfdid 전환 → threads.com/login 원클릭 로그인으로 @wjddlfdid 게시 · 비로그인 HTTP 200"
)

vd = ch["video"]
vd["note"] = (
    vd["note"] + " · 12:30 특가 쇼츠(2장세트 남자 기모 트레이닝바지 · 33.5초 · 1080×1920 · 30fps · ko-KR-InJoonNeural +12% · -14.2 LUFS · videos 명령으로 생성한 움직이는 실사형 클립 4컷(각 10초) · 말·자막 100% 일치 10구절)도 "
    "인스타 릴스로만 게시, 유튜브 미업로드 · 파일 work/inpock-1227-pm/shorts-fleece-pants-1227pm.mp4(경량본 work/inpock-1227-pm/shorts-fleece-pants-1227pm-mobile.mp4 3.5MB)"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "12"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>8건</b> 발행", "오늘 <b>12건</b> 발행")
new_line = (
    "12:52 <b>12:30 인포크링크 특가 1종</b> — <b>2장세트 남자 기모 트레이닝바지(남녀공용, Tanlz-609)</b> 49,800→<b>65% 17,090원</b>(한 벌당 8,545원꼴 · 인포크링크 최상단 강조·고정, 직전 필립스 카드 비공개), "
    "<b>@jiy4_7·@wjddlfdid47 릴스 + 스레드 @wjddlfdid·@wjddlfdid47</b> 4곳 모두 같은 상품으로 공개(스레드는 반말투 본문·첫 댓글 링크) · 유튜브는 12-20 지시로 미업로드 · 오늘 <b>12건</b> 발행,"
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
