#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.07 오후 1번 jiy4_7 카드뉴스(두 번째 시그널·블라우풍트 이어폰) 인스타·스레드 게시분 추가.
   유튜브 게시물은 제작·시도했으나 채널에서 게시가 성립하지 않아 기록만 남긴다."""
import json, sys
from datetime import datetime, timezone, timedelta

KST = timezone(timedelta(hours=9))
P = "/workspace/work/blue-office-repo/data.json"
d = json.load(open(P))

yt_url = sys.argv[1] if len(sys.argv) > 1 else ""
ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]["items"]
ig.append({
    "account": "인스타 1번 jiy4_7",
    "brief": "'두 번째 시그널' 10년 만의 귀환 카드뉴스 · 무선 이어폰 28,800원",
    "time": "14:49",
    "url": "https://www.instagram.com/p/Dgot1-qk-F1/",
})
ch["instagram"]["badge"] = f"발행 {len(ig)}"
ch["instagram"]["note"] = ("오후 요청분 · 1번 연예 제휴 카드뉴스. 자르기 원본(4:5)·Facebook 공유 OFF·전체 공개·AI 레이블 OFF · "
                           "캡션 문단 간격 유지·프로필 링크 안내·대가성 문구·해시태그 10개 · 카드 5번에 '프로필 링크에서 확인하세요!' 배너 포함")

th = ch["threads"]["items"]
th.append({
    "account": "@wjddlfdid",
    "brief": "'두 번째 시그널' 첫 방송 · 카드 5장 · 무선 이어폰 28,800원",
    "time": "14:51",
    "url": "https://www.threads.com/@wjddlfdid/post/DgouDf6EtEm",
})
ch["threads"]["badge"] = f"발행 {len(th)}"

if yt_url:
    vd = ch["video"]["items"]
    vd.append({
        "account": "유튜브 오늘이슈",
        "brief": "커뮤니티 게시물 · '두 번째 시그널' 카드뉴스 5장 · 무선 이어폰 28,800원",
        "time": "15:10",
        "url": yt_url,
    })
    ch["video"]["badge"] = f"발행 {len(vd)}"

total = len(ig) + len(th) + len(ch["video"]["items"]) + len(ch["naver"]["items"])
d["updated"] = datetime.now(KST).replace(microsecond=0).isoformat()
d["bubble"] = {
    "speaker": "블루",
    "lines": [
        "14:49 <b>1번 jiy4_7</b> 연예 제휴 카드뉴스 — tvN <b>'두 번째 시그널'</b> 오늘 밤 10시 첫 방송,",
        "무선 이어폰 28,800원 · 인스타·스레드" + ("·유튜브 3곳 게시" if yt_url else " 2곳 게시(유튜브 게시 보류)") + f" · 오늘 <b>{total}건</b>",
    ],
}
for s in d["summary"]:
    if s["label"] == "오늘 발행":
        s["value"] = str(total)

json.dump(d, open(P, "w"), ensure_ascii=False, indent=2)
print("updated:", d["updated"], "total:", total)
