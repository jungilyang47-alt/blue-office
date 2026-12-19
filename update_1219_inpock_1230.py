#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json 갱신: 12.19 12:30 인포크링크 특가 2종·5곳 게시.

- 상품 A: 햇반 잡곡밥 210g 16개 · 정가 34,560원 → 52% 16,580원 (한 개 1,036원꼴)
  → 유튜브 쇼츠(오늘이슈) + 인스타 1번 jiy4_7 릴스 + 스레드 @wjddlfdid
- 상품 B: 헤인느 먼지없는 프리미엄 호텔 수건 10개 샌드크림 · 정가 220,000원 → 88% 24,800원 (한 장 2,480원꼴)
  → 인스타 2번 wjddlfdid47 릴스 + 스레드 @wjddlfdid47

요약: 오늘 발행 15 → 20건 (유튜브 쇼츠 1 + 인스타 2 + 스레드 2) · 업로드 대기 2건 유지.
"""
import json, datetime

IG1 = "https://www.instagram.com/jiy4_7/reel/DhHZohtMgUw/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DhHZ4Xsxa5r/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DhHaVHBErJg"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DhHaCJKkzc9"
YT = "https://youtube.com/shorts/TRpXgtvcUpM"

p = "data.json"
d = json.load(open(p, encoding="utf-8"))

ch = {c["id"]: c for c in d["channels"]}

# ---- install items (idempotent) ----
ig = ch["instagram"]
if not any(it.get("url") == IG1 for it in ig["items"]):
    ig["items"].append({
        "account": "인스타 1번 jiy4_7",
        "brief": ("12시 30분 인포크링크 특가 릴스 A — 햇반 잡곡밥 210g 16개 · 정가 34,560원 → 52% 16,580원(한 개 1,036원꼴) · "
                  "41.3초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 444자·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "12:52",
        "url": IG1,
    })
if not any(it.get("url") == IG2 for it in ig["items"]):
    ig["items"].append({
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("12시 30분 인포크링크 특가 릴스 B — 헤인느 먼지없는 프리미엄 호텔 수건 10개 샌드크림 · 정가 220,000원 → 88% 24,800원(한 장 2,480원꼴) · "
                  "37.8초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 443자·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "12:55",
        "url": IG2,
    })
ig["badge"] = str(len(ig["items"]))
ig["note"] = (ig.get("note", "").rstrip(" ·") +
              " · 12:52·12:55 12시 30분 인포크링크 특가 2종 — 상품 A(햇반 잡곡밥)는 인스타 1번 jiy4_7, 상품 B(헤인느 호텔 수건)는 인스타 2번 wjddlfdid47로 서로 다른 제품 릴스 · "
              "두 릴스 모두 9:16 원본 1080×1920·30fps, AI 레이블 OFF·FB 공유 OFF, 캡션에 프로필 링크 안내·대가성 문구·해시태그 10, 비로그인 HTTP 200 · "
              "쿠팡 상품 페이지 403 차단으로 파트너스 확인값·계산값만 사용")

th = ch["threads"]
if not any(it.get("url") == TH1 for it in th["items"]):
    th["items"].append({
        "account": "@wjddlfdid",
        "brief": ("햇반 잡곡밥 210g 16개 · 정가 34,560원 → 52% 16,580원(한 개 1,036원꼴) · "
                  "본문 271자 5문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요\") · "
                  "첫 댓글에 단축 링크(jBggLZIcTs)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "13:02",
        "url": TH1,
    })
if not any(it.get("url") == TH2 for it in th["items"]):
    th["items"].append({
        "account": "@wjddlfdid47",
        "brief": ("헤인느 먼지없는 프리미엄 호텔 수건 10개 샌드크림 · 정가 220,000원 → 88% 24,800원(한 장 2,480원꼴) · "
                  "본문 258자 5문단(외부 링크·대가성 문구 없음) · "
                  "첫 댓글에 단축 링크(jBghPVyIJU)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "12:58",
        "url": TH2,
    })
th["badge"] = str(len(th["items"]))
th["note"] = (th.get("note", "").rstrip(" ·") +
              " · 12:58·13:02 12시 30분 회차 — 상품 사진 1장 먼저 첨부 → 본문(링크·대가성 문구 없이 \"구매 링크는 첫 댓글에 남겨둘게요\") → 첫 댓글에 단축 링크+대가성 문구 · "
              "@wjddlfdid 전환은 인스타 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 경로로 처리 · 두 게시물 비로그인 HTTP 200 확인")

vd = ch["video"]
if not any(it.get("url") == YT for it in vd["items"]):
    vd["items"].append({
        "account": "유튜브 오늘이슈",
        "brief": ("12시 30분 인포크링크 특가 쇼츠 A — 햇반 잡곡밥 210g 16개 · 정가 34,560원 → 52% 16,580원(한 개 1,036원꼴) · "
                  "41.3초 · 1080×1920 · 30fps · ko-KR-InJoonNeural +12% · -14.2 LUFS · AI 연출컷 4장+쿠팡 상품 이미지 · "
                  "제목·설명(#Shorts·프로필 링크 안내·대가성 문구·해시태그 10)·AI 고지 '아니요' · 고정 댓글 확인(@iyJung님이 고정함) · 채널 Shorts 목록 최상단 공개 · oEmbed 200"),
        "time": "13:04",
        "url": YT,
    })
vd["badge"] = str(len(vd["items"]))
vd["note"] = (vd.get("note", "").rstrip(" ·") +
              " · 13:04 12시 30분 인포크링크 특가 쇼츠(햇반 잡곡밥 210g 16개) — 유튜브 스튜디오 업로드 완료 후 공개 게시·채널 Shorts 목록 최상단 노출 확인, "
              "고정 댓글 \"제품 정보와 특가 링크는 채널 프로필 링크에서 확인하세요!\" · 경량본 work/inpock-1219c/shorts-hetbahn-1219-mobile.mp4 (2.24MB)")

# ---- summary ----
for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "20"
    if s.get("label") == "업로드 대기":
        s["value"] = "2"

# ---- bubble ----
lines = d["bubble"]["lines"]
if not any("12시 30분 인포크링크" in ln for ln in lines):
    lines.append(
        "12:52 <b>12시 30분 인포크링크 특가 2종</b> — <b>햇반 잡곡밥 210g×16</b> 34,560→<b>52% 16,580원</b>(한 개 1,036원꼴 · 유튜브 쇼츠·@jiy4_7·@wjddlfdid),"
    )
    lines.append(
        "<b>헤인느 호텔 수건 10개 샌드크림</b> 220,000→<b>88% 24,800원</b>(한 장 2,480원꼴 · @wjddlfdid47 릴스·스레드) · "
        "5곳 모두 공개(유튜브 고정 댓글 포함) · 오늘 <b>20건</b> 발행"
    )

d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("updated", d["updated"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]})
