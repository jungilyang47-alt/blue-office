#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.19 새벽 요청 쇼츠 1편(정은채·김충재 결별):
   유튜브 쇼츠 1건 + 인스타 1번 릴스 1건 = 오늘 2건."""
import json

KST_TS = "2026-12-19T01:05:00+09:00"
P = "/workspace/work/blue-office-repo/data.json"
d = json.load(open(P, encoding="utf-8"))

YT_URL = "https://youtube.com/shorts/y5_93_wnHYU"
IG_URL = "https://www.instagram.com/jiy4_7/reel/DhGIyKgBZY9/"

d["date"] = "12.19"
d["updated"] = KST_TS

d["bubble"] = {
    "speaker": "블루",
    "lines": [
        "01:00 <b>쇼츠 1편 공개</b> — <b>정은채·김충재 3년 열애 끝 결별</b>(\"서로의 앞날 응원\") · 43.6초 · AI 무드컷 9장+CC 초상 1장,",
        "유튜브 <b>오늘이슈</b> 쇼츠 + 인스타 1번 <b>jiy4_7</b> 릴스(9:16·AI 레이블 OFF·해시태그 10) 동시 게시,",
        "오늘 <b>2건</b> 발행 · 유튜브 쇼츠는 12-14 중단 뒤 요청받은 1편만 게시"
    ]
}

for s in d["summary"]:
    if s["label"] == "오늘 발행":
        s["value"] = "2"

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["badge"] = "1"
ig["items"] = [{
    "account": "인스타 1번 jiy4_7",
    "brief": "요청 쇼츠 릴스 — 배우 정은채·디자이너 김충재 3년 열애 끝 결별(12.18 소속사 공식) · 43.6초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · 캡션 658자 8문단(빈 줄 유지)·프로필 링크 안내·댓글 유도·해시태그 10",
    "time": "01:01",
    "url": IG_URL
}]
ig["note"] = (
    "12.19 01시 요청 쇼츠(\"지금 쇼츠하나올려줘\") — 유튜브·인스타 1번 두 곳 게시. "
    "정은채·김충재 결별: 12.18 소속사 프로젝트 호수 \"두 사람이 결별한 것이 맞다·서로의 앞날을 응원하기로\" · 2023 교제 시작, 2024.3 열애 공식 인정, 1986년생 동갑내기 · "
    "9월 재벌X형사2 종영 인터뷰 \"늘 응원하고 각자 일에 존중\" · 최근 바쁜 일정으로 소원해져 결별 · "
    "이미지: AI 생성 무드컷 9장(실제 인물 아님)+위키미디어 공용 CC BY 3.0 초상(정은채·티비텐) · 방송사 화면·언론사 사진 없음 · "
    "릴스 9:16 원본·전체 공개·AI 레이블 OFF·FB 공유 OFF·캡션 문단 간격 유지·프로필 링크 안내·해시태그 10 · 비로그인 HTTP 200·og:description 확인"
)

th = ch["threads"]
th["badge"] = "0"
th["items"] = []
th["note"] = "12.19 — 오늘 스레드 게시 없음(쇼츠·릴스는 스레드 미게시 유지)"

nv = ch["naver"]
nv["badge"] = "0"
nv["items"] = []
nv["note"] = "12.19 — 오늘 발행 없음"

vd = ch["video"]
vd["badge"] = "1"
vd["items"] = [{
    "account": "유튜브 오늘이슈",
    "brief": "쇼츠 1편 공개(요청분) — 정은채·김충재 3년 열애 끝 결별 · 43.6초 · 1080×1920 · AI 생성 무드컷 9장+위키미디어 공용 CC BY 3.0 초상(정은채·티비텐) · 제목·설명(#Shorts·프로필 링크 안내) 저장 확인 · 공개",
    "time": "01:00",
    "url": YT_URL
}]
vd["note"] = (
    "12.19 01시 요청 쇼츠 1편 — 12-14 09:37 \"앞으로 유튜브쇼츠랑 게시물은 올리지마\" 이후 첫 유튜브 게시(일양님 \"지금 쇼츠하나올려줘\" 요청분, 정기 발행은 계속 없음) · "
    "유튜브 스튜디오 업로드·공개 게시 완료(SD 처리 대기 안내 뒤 공개 상태 확인) · 비로그인 oEmbed·watch 200 확인 · "
    "제목 \"정은채·김충재, 3년 열애 끝 결별…'서로의 앞날 응원'\" · 설명 #Shorts·출처·프로필 링크 안내 포함"
)

with open(P, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print(d["date"], d["updated"])
print([(s["label"], s["value"]) for s in d["summary"]])
for c in d["channels"]:
    print(c["id"], c["badge"], len(c["items"]))
