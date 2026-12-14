#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.14 밤 1번(jiy4_7) 카드뉴스
   '듄: 파트 3' × '어벤져스: 둠스데이' 12.16 동시 개봉(예매 131만) 주제
   인스타 1번 + 스레드 @wjddlfdid 게시분 2건 추가, 인포크링크 카드 등록 반영."""
import json
from datetime import datetime, timezone, timedelta

KST = timezone(timedelta(hours=9))
P = "/workspace/work/blue-office-repo/data.json"
d = json.load(open(P))

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]["items"]
ig.append({
    "account": "인스타 1번 jiy4_7",
    "brief": "‘듄: 파트 3’ × ‘어벤져스: 둠스데이’ 12.16 동시 개봉 · 예매 131만 7,856장 · 쿠팡 6,590원",
    "time": "22:43",
    "url": "https://www.instagram.com/p/Dg7lmvMEztz/",
})
ch["instagram"]["badge"] = f"발행 {len(ig)}"
ch["instagram"]["note"] = (
    "22:43 1번 연예·영화 카드뉴스(듄스데이 — 두 대작 12.16 동시 개봉, 둠스데이 예매 131만). "
    "자르기 원본(4:5)·Facebook 공유 OFF·AI 레이블 OFF·전체 공개 · 캡션 9문단 간격 유지·프로필 링크 안내·"
    "대가성 문구·해시태그 10개 · 카드 5번에 '프로필 링크에서 확인하세요!' 배너 포함 · 08:48 2번(김채원)과 별건"
)

th = ch["threads"]["items"]
th.append({
    "account": "@wjddlfdid",
    "brief": "듄스데이 12.16 동시 개봉 · 카드 5장 · 본문 329자 4문단 · 첫 댓글 단축 링크",
    "time": "22:51",
    "url": "https://www.threads.com/@wjddlfdid/post/Dg7l3REErrM",
})
ch["threads"]["badge"] = f"발행 {len(th)}"
prev_note = ch["threads"].get("note", "")
ch["threads"]["note"] = (
    "22:51 1번 카드뉴스 5장 선첨부 → 본문 329자·4문단(링크·대가성 없이 '구매 링크는 첫 댓글에') → "
    "첫 댓글에 쿠팡 단축 링크 + 대가성 문구(링크 카드 노출) · 사진 업로드 정상(오후 rupload_igphoto 장애 회복) || "
    + prev_note
)

if "오늘 발행" in {s["label"] for s in d["summary"]}:
    for s in d["summary"]:
        if s["label"] == "오늘 발행":
            s["value"] = str(int(s["value"]) + 2)

d["updated"] = datetime.now(KST).replace(microsecond=0).isoformat()
d["date"] = "12.14"
d["bubble"] = {
    "speaker": "블루",
    "lines": [
        "22:43 인스타 1번 <b>jiy4_7</b> 카드뉴스 — 12월 16일 ‘어벤져스: 둠스데이’·‘듄: 파트 3’ 동시 개봉,",
        "둠스데이 사전 예매 <b>131만 7,856장</b>(예매율 74.8%·역대 2위) · 스레드 <b>@wjddlfdid</b> 5장 + 첫 댓글 링크,",
        "인포크링크 르샤트라 아래에 ‘똑딱이 무릎 담요 6,590원’ 카드 추가 · 오늘 16건",
    ],
}

json.dump(d, open(P, "w"), ensure_ascii=False, indent=1)
print("updated:", d["summary"])
print("ig items", len(ig), "threads items", len(th))
