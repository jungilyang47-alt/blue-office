#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.14 밤 2번(wjddlfdid47) 잇템 카드뉴스
   고현정 하객룩(막스마라 '테누타' 드레스) 주제
   인스타 2번 + 스레드 @wjddlfdid47 게시분 2건 추가, 인포크링크 카드 등록 반영."""
import json
from datetime import datetime, timezone, timedelta

KST = timezone(timedelta(hours=9))
P = "/workspace/work/blue-office-repo/data.json"
d = json.load(open(P))

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]["items"]
ig.append({
    "account": "인스타 2번 wjddlfdid47",
    "brief": "고현정 하객룩 — 막스마라 '테누타' 니트 드레스(338만원, 총 9,000만원대) · 쿠팡 39,800원",
    "time": "22:58",
    "url": "https://www.instagram.com/p/Dg7nab_kn7I/",
})
ch["instagram"]["badge"] = f"발행 {len(ig)}"
prev_ig_note = ch["instagram"].get("note", "")
ch["instagram"]["note"] = (
    "22:58 2번 잇템 카드뉴스(고현정 하객룩 — 막스마라 테누타 버진울 니트 드레스 338만원, "
    "지안비토 로시 부츠·에르메스 클러치·티파니 주얼리 포함 9,000만원대). 자르기 원본(4:5)·"
    "Facebook 공유 OFF(이 게시물만)·Threads 토글 OFF·전체 공개 · 캡션 880자 7문단 간격 유지·"
    "프로필 링크 안내·대가성 문구·해시태그 10 · 카드 5번 '프로필 링크에서 확인하세요!' 배너 · "
    "1차 공유 실패 1회 후 재시도 성공 || " + prev_ig_note
)

th = ch["threads"]["items"]
th.append({
    "account": "@wjddlfdid47",
    "brief": "고현정 하객룩 막스마라 테누타 드레스 · 카드 5장 · 본문 342자 4문단 · 첫 댓글 단축 링크",
    "time": "23:01",
    "url": "https://www.threads.com/@wjddlfdid47/post/Dg7nnhmE43G",
})
ch["threads"]["badge"] = f"발행 {len(th)}"
prev_th_note = ch["threads"].get("note", "")
ch["threads"]["note"] = (
    "23:01 2번 카드뉴스 5장 선첨부 → 본문 342자·4문단(링크·대가성 없이 '구매 링크는 첫 댓글에') → "
    "첫 댓글에 쿠팡 단축 링크 + 대가성 문구(상품 링크 카드 노출) · 사진 업로드 정상 || " + prev_th_note
)

for s in d["summary"]:
    if s["label"] == "오늘 발행":
        s["value"] = str(int(s["value"]) + 2)

d["updated"] = datetime.now(KST).replace(microsecond=0).isoformat()
d["date"] = "12.14"
d["bubble"] = {
    "speaker": "블루",
    "lines": [
        "22:58 인스타 2번 <b>wjddlfdid47</b> 카드뉴스 — 고현정 하객룩, 막스마라 ‘테누타’ 니트 드레스 <b>338만원</b>,",
        "부츠·클러치·주얼리까지 <b>9,000만원대</b> · 스레드 <b>@wjddlfdid47</b> 5장 + 첫 댓글 링크,",
        "인포크링크 맨 위에 ‘고현정이 입은 브라운 니트 원피스 · 쿠팡 39,800원’ 카드 추가 · 오늘 18건",
    ],
}

json.dump(d, open(P, "w"), ensure_ascii=False, indent=1)
print("updated:", [(s["label"], s["value"]) for s in d["summary"]])
print("ig items", len(ig), "threads items", len(th))
