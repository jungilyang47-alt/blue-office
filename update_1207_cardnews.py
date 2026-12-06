#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.07 08:15 인스타·스레드 제휴 카드뉴스 1번 게시분 추가 (기존 기록 유지)"""
import json, sys, os
from datetime import datetime, timezone, timedelta

KST = timezone(timedelta(hours=9))
P = "/workspace/work/blue-office-repo/data.json"
d = json.load(open(P))

yt_url = sys.argv[1] if len(sys.argv) > 1 else ""

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]["items"]
ig.append({
    "account": "인스타 1번 jiy4_7",
    "brief": "음문석 'AAA 2026' 5만 명 앞 청혼 카드뉴스 · 각인 커플링 9,900원",
    "time": "08:29",
    "url": "https://www.instagram.com/p/DgoCIy5k3Q3/",
})
ch["instagram"]["badge"] = f"발행 {len(ig)}"
ch["instagram"]["note"] = ("08:15 정기 실행 · 1번 연예 제휴 카드뉴스. 자르기 원본(4:5)·Facebook 공유 OFF·전체 공개·AI 레이블 OFF · "
                           "캡션 문단 간격 유지·프로필 링크 안내·대가성 문구·해시태그 10개 · 카드 5번에 '프로필 링크에서 확인하세요!' 배너 포함")

th = ch["threads"]["items"]
th.append({
    "account": "@wjddlfdid",
    "brief": "음문석 5만 명 앞 청혼 → 내년 1월 결혼 · 카드 5장",
    "time": "08:32",
    "url": "https://www.threads.com/@wjddlfdid/post/DgoCjk-ko85",
})
ch["threads"]["badge"] = f"발행 {len(th)}"

if yt_url:
    vd = ch["video"]["items"]
    vd.append({
        "account": "유튜브 오늘이슈",
        "brief": "커뮤니티 게시물 · 음문석 청혼 카드뉴스 5장 · 각인 커플링 9,900원",
        "time": "08:35",
        "url": yt_url,
    })
    ch["video"]["badge"] = f"발행 {len(vd)}"

total = len(ig) + len(th) + len(ch["video"]["items"]) + len(ch["naver"]["items"])
d["updated"] = datetime.now(KST).replace(microsecond=0).isoformat()
d["bubble"] = {
    "speaker": "블루",
    "lines": [
        "08:15 <b>1번 jiy4_7</b> 연예 제휴 카드뉴스 — 배우 <b>음문석</b> 'AAA 2026' 5만 명 앞 청혼,",
        "내년 1월 결혼 · 각인 커플링 9,900원 · 인스타·스레드" + ("·유튜브 3곳 게시" if yt_url else " 2곳 게시") + f" · 오늘 <b>{total}건</b>",
    ],
}
for s in d["summary"]:
    if s["label"] == "오늘 발행":
        s["value"] = str(total)

json.dump(d, open(P, "w"), ensure_ascii=False, indent=2)
print("updated:", d["updated"], "total:", total)
