#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.27 07시 인포크링크 특가 1종·4곳 게시 반영 (새 날짜 12.27 · 오늘 발행 4건)."""
import json, datetime

IG1 = "https://www.instagram.com/jiy4_7/reel/DhbbLJOhg5q/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DhbbbgxRxqJ/"
TH1 = "https://www.threads.com/@wjddlfdid/post/Dhbbpu-kotH"
TH2 = "https://www.threads.com/@wjddlfdid47/post/Dhbb6Gmk0mG"

path = "data.json"
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["date"] = "12.27"
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

ig = ch["instagram"]
ig["items"] = [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": ("07시 인포크링크 특가 릴스 — 필립스 보풀제거기, GC-026, 블루 · 정가 25,000원 → 60% 9,900원 · "
                  "36.4초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 457자 19줄(문단 11개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "07:30",
        "url": IG1,
    },
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("07시 인포크링크 특가 릴스(1번과 같은 상품·같은 영상) — 필립스 보풀제거기, GC-026, 블루 · 정가 25,000원 → 60% 9,900원 · "
                  "36.4초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 457자 19줄(문단 11개)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "07:32",
        "url": IG2,
    },
]
ig["badge"] = "2"
ig["note"] = (
    "12.27 — 07:30·07:32 07시 인포크링크 특가 1종(필립스 보풀제거기, GC-026, 블루 · 정가 25,000원 → 60% 9,900원 · "
    "36.4초 1080×1920 30fps · videos 명령으로 만든 움직이는 실사형 클립 4컷(각 10초) · ko-KR-InJoonNeural +12% 10구절 · -14.1 LUFS) "
    "인스타 1번 → 2번 순서로 동일 영상·동일 캡션 게시 · 인포크링크 최상단 강조·고정(link_id 9085520 · 직전 스웨이 블록 복제→편집 · "
    "썸네일 1080×1080 · 공개 ON), 직전 스웨이 카드(9069854)는 비공개·고정 해제 · "
    "단축 링크 jN9QFYYxyK(302 → lptag=AF2131179 · productId 4947594003 · itemId 6529631478 · vendorItemId 91289787989) · "
    "쿠팡 상품 페이지 403 차단으로 파트너스 링크 생성 화면 수치(originPrice 25,000·salesPrice 9,900·discountRate 60)와 상품명·공식 이미지 사용, 상품평·배송 문구 제외 · "
    "공개 목록 상단의 새 카드 2개('겨울 타이어 공기압…' 9075653 · '잉크 없이 1초 출력 레트로 미니 라벨프린터' 9071215)는 내 카드가 아니라 손대지 않고 유지 · "
    "세션 시작 시 인스타가 4번 계정(wjddlfdid)으로 열려 있어 잘못 게시된 릴스 1건(DhbaveLNlci)은 즉시 삭제하고 1번 jiy4_7·2번 wjddlfdid47에 정상 게시 · "
    "인스타 업로드 용량 제한으로 1080×1920 원본을 CRF 22로 재인코딩(20.8MB)해 업로드"
)

th = ch["threads"]
th["items"] = [
    {
        "account": "@wjddlfdid",
        "brief": ("필립스 보풀제거기, GC-026, 블루 · 정가 25,000원 → 60% 9,900원 · "
                  "썸네일 1장 먼저 첨부 · 본문 272자 11줄(문단 6개, 반말투, 외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") · "
                  "첫 댓글에 단축 링크(jN9QFYYxyK)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "07:34",
        "url": TH1,
    },
    {
        "account": "@wjddlfdid47",
        "brief": ("필립스 보풀제거기, GC-026, 블루(1번과 같은 상품) · 정가 25,000원 → 60% 9,900원 · "
                  "썸네일 1장 먼저 첨부 · 본문 272자 11줄(문단 6개, 반말투, 외부 링크·대가성 문구 없음) · "
                  "첫 댓글에 단축 링크(jN9QFYYxyK)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "07:36",
        "url": TH2,
    },
]
th["badge"] = "2"
th["note"] = (
    "12.27 — 07:34·07:36 07시 인포크링크 특가 1종(필립스 보풀제거기, GC-026, 블루 · 60% 9,900원) 스레드 @wjddlfdid·@wjddlfdid47 — "
    "썸네일 1장 먼저 첨부 → 반말투 본문 272자 6문단(링크 없음, \"구매 링크는 첫 댓글에 남겨둘게.\") → 첫 댓글에 단축 링크(jN9QFYYxyK)+대가성 문구(쿠팡 상품 카드 노출) · "
    "세션 시작 시 스레드 @wjddlfdid 로그인 상태로 게시 후 로그아웃 → 인스타 2번(wjddlfdid47) 전환 → threads.com/login 원클릭 로그인으로 @wjddlfdid47 게시 · 비로그인 HTTP 200"
)

nv = ch["naver"]
nv["items"] = []
nv["badge"] = "0"
nv["note"] = "12.27 — 오늘 발행 없음(티스토리 승인 관리 14:00 회차 대기) · 애드센스 오늘 이슈 '주의 필요' · 오토 인사이드 '준비 중' 유지"

vd = ch["video"]
vd["items"] = []
vd["badge"] = "0"
vd["note"] = (
    "12.27 — 유튜브 쇼츠·커뮤니티 게시 중단(12-20 일양님 지시 \"유튜브 올리는건 정지해줘\")으로 오늘 유튜브 발행 없음 · "
    "업로드 대기 4건은 기존 초안 그대로(듄: 파트 3 초안 ghdm8G0X-b4 · 굿파트너2 초안 Ba1B_H-kMc4 · 호프 초안 yC-ty9rdyPQ · 크리넥스 초안 PRE-vWzJ-KM) · "
    "07시 특가 쇼츠(필립스 보풀제거기, GC-026, 블루 · 36.4초 · 1080×1920 · 30fps · ko-KR-InJoonNeural +12% · -14.1 LUFS · "
    "videos 명령으로 생성한 움직이는 실사형 클립 4컷(각 10초) · 말·자막 100% 일치 10구절)도 인스타 릴스로만 게시, 유튜브 미업로드 · "
    "파일 work/inpock-1227/shorts-philips-lint-1227.mp4(경량본 work/inpock-1227/shorts-philips-lint-1227-mobile.mp4 6.5MB · 인스타 업로드본 shorts-philips-lint-1227-ig.mp4 20.8MB)"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "4"
    if s.get("label") == "업로드 대기":
        s["value"] = "4"
    if s.get("label") == "임시저장":
        s["value"] = "0"

d["bubble"]["lines"] = [
    "07:30 <b>07시 인포크링크 특가 1종</b> — <b>필립스 보풀제거기, GC-026, 블루</b> 25,000→<b>60% 9,900원</b>(인포크링크 최상단 강조·고정, 직전 스웨이 카드 비공개),",
    "<b>@jiy4_7·@wjddlfdid47 릴스 + 스레드 @wjddlfdid·@wjddlfdid47</b> 4곳 모두 같은 상품으로 공개(스레드는 반말투 본문·첫 댓글 링크) · 유튜브는 12-20 지시로 미업로드 · 오늘 <b>4건</b> 발행,",
    "참고 — 업로드 대기 <b>4건</b>(듄: 파트 3 초안 ghdm8G0X-b4 · 굿파트너2 초안 Ba1B_H-kMc4 · 호프 초안 yC-ty9rdyPQ · 크리넥스 초안 PRE-vWzJ-KM)은 아직 공개 전",
]

with open(path, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")

print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]})
