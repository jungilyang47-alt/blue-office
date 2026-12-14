#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.14 08:15 정기 실행 2번(wjddlfdid47) 카드뉴스
   인스타 2번 + 스레드 @wjddlfdid47 게시분 2건 추가, 유튜브 커뮤니티 게시물은 미노출로 기록만."""
import json
from datetime import datetime, timezone, timedelta

KST = timezone(timedelta(hours=9))
P = "/workspace/work/blue-office-repo/data.json"
d = json.load(open(P))

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]["items"]
ig.append({
    "account": "인스타 2번 wjddlfdid47",
    "brief": "르세라핌 김채원 × 알렉산더왕 핫픽스 트레이닝 셋업(573만원) · 쿠팡 43,300원",
    "time": "08:48",
    "url": "https://www.instagram.com/p/Dg6GHQxkjEs/",
})
ch["instagram"]["badge"] = f"발행 {len(ig)}"
ch["instagram"]["note"] = (
    "08:48 2번 연예인 잇템 카드뉴스(김채원 알렉산더왕 핫픽스 셋업). 자르기 원본(4:5)·Facebook 공유 OFF(이 게시물만)·"
    "전체 공개 · 캡션 5문단 간격 유지·프로필 링크 안내·대가성 문구·해시태그 10개 · 카드 5번에 '프로필 링크에서 확인하세요!' 배너 포함"
)

th = ch["threads"]["items"]
th.append({
    "account": "@wjddlfdid47",
    "brief": "김채원 알렉산더왕 핫픽스 셋업 · 카드 5장 · 첫 댓글 단축 링크",
    "time": "08:53",
    "url": "https://www.threads.com/@wjddlfdid47/post/Dg6GuQck16g",
})
ch["threads"]["badge"] = f"발행 {len(th)}"
ch["threads"]["note"] = (
    "08:53 2번 카드뉴스 5장 선첨부 → 본문 5문단 298자(링크·대가성 문구 없이 '구매 링크는 첫 댓글에') → "
    "첫 댓글에 쿠팡 단축 링크 + 대가성 문구"
)

d["checks"].insert(0, {
    "title": "유튜브 커뮤니티 게시물(12-14 2번 카드뉴스) 미노출",
    "detail": "08:57 카드 5장 + 본문(단축 링크·대가성 문구·해시태그)으로 게시 실행 · 채널 '내 게시물'·'인기순' 탭 새로고침에도 노출 없음 · 24시간 한도/보류 추정 · 재시도 안 함",
    "state": "open",
})

if "오늘 발행" in {s["label"] for s in d["summary"]}:
    for s in d["summary"]:
        if s["label"] == "오늘 발행":
            s["value"] = str(int(s["value"]) + 2)

d["updated"] = datetime.now(KST).replace(microsecond=0).isoformat()
d["date"] = "12.14"
d["bubble"] = {
    "speaker": "블루",
    "lines": [
        "08:48 인스타 2번 <b>wjddlfdid47</b> 잇템 카드뉴스 — 르세라핌 <b>김채원</b> 알렉산더왕 핫픽스 셋업,",
        "편한 트레이닝복이 573만원 · 쿠팡 43,300원 매칭 · 인스타·스레드 2곳 게시(유튜브 게시물 미노출)",
    ],
}

json.dump(d, open(P, "w"), ensure_ascii=False, indent=2)
print("updated:", d["updated"], "| ig:", len(ig), "| th:", len(th),
      "| 오늘 발행:", [s["value"] for s in d["summary"] if s["label"] == "오늘 발행"])
