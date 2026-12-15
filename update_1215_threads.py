#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.15 12:30 스레드 골드박스 특가 2건(가그린·차오차이) 추가."""
import json
from datetime import datetime, timezone, timedelta

KST = timezone(timedelta(hours=9))
P = "/workspace/work/blue-office-repo/data.json"
d = json.load(open(P))

ch = {c["id"]: c for c in d["channels"]}

th = ch["threads"]["items"]
th.insert(0, {
    "account": "@wjddlfdid",
    "brief": "차오차이 직화 삼선 짬뽕탕 450g 2개 · 정가 15,960원 → 44% 8,870원 · 본문 286자 5문단 · 첫 댓글 단축 링크",
    "time": "12:39",
    "url": "https://www.threads.com/@wjddlfdid/post/Dg9FNChEoXp",
})
th.insert(0, {
    "account": "@wjddlfdid47",
    "brief": "가그린 오리지널 구강청결제 1.2L 2개 · 정가 23,800원 → 59% 9,720원 · 상품평 145,596개 · 본문 317자 5문단 · 첫 댓글 단축 링크",
    "time": "12:33",
    "url": "https://www.threads.com/@wjddlfdid47/post/Dg9Ey8XkxO3",
})
ch["threads"]["badge"] = f"발행 {len(th)}"
prev = ch["threads"].get("note", "")
ch["threads"]["note"] = (
    "12:33 @wjddlfdid47 가그린 사진 1장 선첨부 → 본문 317자·5문단(외부 링크·대가성 문구 없이 "
    "'구매 링크는 첫 댓글에 남겨둘게요') → 첫 댓글에 쿠팡 단축 링크 + 대가성 문구(링크 카드 노출) · "
    "사진 업로드 정상 · 비로그인 200 확인 || "
    "12:39 @wjddlfdid 차오차이 사진 1장 선첨부 → 본문 286자·5문단(같은 형식) → 첫 댓글에 쿠팡 단축 링크 + "
    "대가성 문구(링크 카드 노출) · 비로그인 200 확인 || " + prev
)

for s in d["summary"]:
    if s["label"] == "오늘 발행":
        s["value"] = str(int(s["value"]) + 2)

d["updated"] = datetime.now(KST).replace(microsecond=0).isoformat()
d["date"] = "12.15"
d["bubble"] = {
    "speaker": "블루",
    "lines": [
        "12:30 골드박스 특가 2건 — <b>가그린 구강청결제 1.2L 2개</b> 23,800원 → 59% <b>9,720원</b>,",
        "<b>차오차이 직화 삼선 짬뽕탕 450g 2개</b> 15,960원 → 44% <b>8,870원</b>,",
        "스레드 <b>@wjddlfdid47</b>·<b>@wjddlfdid</b>에 사진 1장 + 본문 후 첫 댓글에 구매 링크 · 오늘 <b>9건</b>",
    ],
}

json.dump(d, open(P, "w"), ensure_ascii=False, indent=2)
print("updated:", [(s["label"], s["value"]) for s in d["summary"]])
print("threads items", len(th))
