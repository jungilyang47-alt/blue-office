#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json 갱신: 12.20 12:30 인포크링크 특가 2종·5곳 게시.

- 상품 A: 크리넥스 4겹 천연펄프 울트라클린 고급롤화장지, 25m, 30개입, 1개 · 정가 22,900원 → 24% 17,180원 (한 롤 573원꼴)
  → 유튜브 쇼츠(오늘이슈) + 인스타 1번 jiy4_7 릴스 + 스레드 @wjddlfdid
- 상품 B: 츠바키 프리미엄 볼륨 앤 리페어 샴푸, 2개, 450ml · 정가 23,000원 → 39% 13,820원 (한 통 6,910원꼴)
  → 인스타 2번 wjddlfdid47 릴스 + 스레드 @wjddlfdid47

mode:
- draft (기본): 유튜브 업로드가 22%에서 멈춰 공개 안 됨 → 오늘 발행 +4, 업로드 대기 +1
- published: 유튜브 쇼츠 공개 확인 → 오늘 발행 +5, 업로드 대기 유지
"""
import json, sys, datetime

IG1 = "https://www.instagram.com/jiy4_7/reel/DhJ-4f-seF4/"
IG2 = "https://www.instagram.com/wjddlfdid47/reel/DhJ_H23x9ss/"
TH1 = "https://www.threads.com/@wjddlfdid/post/DhJ_ig7EkhN"
TH2 = "https://www.threads.com/@wjddlfdid47/post/DhJ_SKUk6d0"
YT = "https://youtube.com/shorts/PRE-vWzJ-KM"

mode = sys.argv[1] if len(sys.argv) > 1 else "draft"
published = (mode == "published")

p = "data.json"
d = json.load(open(p, encoding="utf-8"))
ch = {c["id"]: c for c in d["channels"]}

delta_total = 5 if published else 4
delta_pending = 0 if published else 1

# ---- summary ----
for s in d["summary"]:
    if s.get("label") == "오늘 발행" and not any("12시 30분 인포크링크" in ln for ln in d["bubble"]["lines"]):
        s["value"] = str(int(s["value"]) + delta_total)
    if s.get("label") == "업로드 대기" and not any("12시 30분 인포크링크" in ln for ln in d["bubble"]["lines"]):
        s["value"] = str(int(s["value"]) + delta_pending)

# ---- instagram ----
ig = ch["instagram"]
if not any(it.get("url") == IG1 for it in ig["items"]):
    ig["items"].append({
        "account": "인스타 1번 jiy4_7",
        "brief": ("12시 30분 인포크링크 특가 릴스 A — 크리넥스 울트라클린 4겹 30롤 화장지(25m×30롤) · 정가 22,900원 → 24% 17,180원(한 롤 573원꼴) · "
                  "39.8초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 426자·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "12:45",
        "url": IG1,
    })
if not any(it.get("url") == IG2 for it in ig["items"]):
    ig["items"].append({
        "account": "인스타 2번 wjddlfdid47",
        "brief": ("12시 30분 인포크링크 특가 릴스 B — 츠바키 프리미엄 볼륨 앤 리페어 샴푸 450ml 2개 · 정가 23,000원 → 39% 13,820원(한 통 6,910원꼴) · "
                  "36.9초 · 1080×1920 · 9:16 원본 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · "
                  "캡션 413자·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200"),
        "time": "12:47",
        "url": IG2,
    })
ig["badge"] = str(len(ig["items"]))
if "12시 30분 인포크링크 특가 2종" not in ig.get("note", ""):
    ig["note"] = (ig.get("note", "").rstrip(" ·") +
                  " · 12:45·12:47 12시 30분 인포크링크 특가 2종 — 상품 A(크리넥스 울트라클린 4겹 30롤 화장지)는 인스타 1번 jiy4_7, 상품 B(츠바키 프리미엄 볼륨 앤 리페어 샴푸 450ml 2개)는 인스타 2번 wjddlfdid47로 서로 다른 제품 릴스 · "
                  "두 릴스 모두 9:16 원본 1080×1920·30fps, AI 레이블 OFF·FB 공유 OFF, 캡션에 프로필 링크 안내·대가성 문구·해시태그 10, 비로그인 HTTP 200 · "
                  "쿠팡 상품 페이지 403 차단으로 파트너스 확인값·계산값만 사용")

# ---- threads ----
th = ch["threads"]
if not any(it.get("url") == TH1 for it in th["items"]):
    th["items"].append({
        "account": "@wjddlfdid",
        "brief": ("크리넥스 울트라클린 4겹 30롤 화장지 25m · 정가 22,900원 → 24% 17,180원(한 롤 573원꼴) · "
                  "본문 229자 5문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요\") · "
                  "첫 댓글에 단축 링크(jCVemrZUSO)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "12:53",
        "url": TH1,
    })
if not any(it.get("url") == TH2 for it in th["items"]):
    th["items"].append({
        "account": "@wjddlfdid47",
        "brief": ("츠바키 프리미엄 볼륨 앤 리페어 샴푸 450ml 2개 · 정가 23,000원 → 39% 13,820원(한 통 6,910원꼴) · "
                  "본문 239자 5문단(외부 링크·대가성 문구 없음) · "
                  "첫 댓글에 단축 링크(jCVfQLN08q)+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · 비로그인 HTTP 200"),
        "time": "12:50",
        "url": TH2,
    })
th["badge"] = str(len(th["items"]))
if "12시 30분 회차" not in th.get("note", ""):
    th["note"] = (th.get("note", "").rstrip(" ·") +
                  " · 12:50·12:53 12시 30분 회차 — 상품 사진 1장 먼저 첨부 → 본문(링크·대가성 문구 없이 \"구매 링크는 첫 댓글에 남겨둘게요\") → 첫 댓글에 단축 링크+대가성 문구 · "
                  "@wjddlfdid 전환은 인스타 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 경로로 처리 · 두 게시물 비로그인 HTTP 200 확인")

# ---- video ----
vd = ch["video"]
if not any(it.get("url") == YT for it in vd["items"]):
    brief = ("12시 30분 인포크링크 특가 쇼츠 A — 크리넥스 울트라클린 4겹 30롤 화장지(25m×30롤) · 정가 22,900원 → 24% 17,180원(한 롤 573원꼴) · "
             "39.8초 · 1080×1920 · 30fps · ko-KR-InJoonNeural +12% · -14.1 LUFS · AI 연출컷 4장+쿠팡 상품 이미지 · "
             "제목·설명(#Shorts·프로필 링크 안내·대가성 문구·해시태그 10)·AI 고지 '아니요' · ")
    if published:
        brief += "공개 게시 · 채널 Shorts 목록·RSS·oEmbed 200 확인"
    else:
        brief += ("⚠️ 업로드가 22%에서 멈춰 공개 안 됨 · 초안 링크 PRE-vWzJ-KM · 업로드·처리 완료 시 공개로 전환되도록 '공개' 설정 상태 · "
                  "채널 RSS 미노출(공개 전) · oEmbed 200 · 폰 전달용 work/inpock-1220e/shorts-kleenex-1220-mobile.mp4 (1.80MB, 720×1280) · "
                  "제목·설명은 work/inpock-1220e/yt_title.txt·yt_desc.txt")
    vd["items"].append({
        "account": "유튜브 오늘이슈",
        "brief": brief,
        "time": "12:44",
        "url": YT,
    })
vd["badge"] = str(len(vd["items"]))
if "12시 30분 인포크링크 특가 쇼츠" not in vd.get("note", ""):
    vd["note"] = (vd.get("note", "").rstrip(" ·") +
                  " · 12:44 12시 30분 인포크링크 특가 쇼츠(크리넥스 울트라클린 4겹 30롤 화장지) — 유튜브 스튜디오 업로드 시작·제목/설명/AI 고지 '아니요' 입력·공개 설정 후 게시 클릭, " +
                  ("공개 확인(채널 Shorts 목록·RSS·oEmbed 200)" if published else
                   "업로드가 22%에서 멈춰 초안 대기(초안 링크 PRE-vWzJ-KM · RSS 미노출) · 경량본 work/inpock-1220e/shorts-kleenex-1220-mobile.mp4 (1.80MB)"))

# ---- bubble ----
lines = d["bubble"]["lines"]
if not any("12시 30분 인포크링크" in ln for ln in lines):
    total_txt = "15" if published else "14"
    lines.append(
        "12:45 <b>12시 30분 인포크링크 특가 2종</b> — <b>크리넥스 울트라클린 4겹 30롤 화장지</b> 22,900→<b>24% 17,180원</b>(한 롤 573원꼴 · 유튜브 쇼츠·@jiy4_7·@wjddlfdid),"
    )
    lines.append(
        "<b>츠바키 프리미엄 볼륨 앤 리페어 샴푸 450ml×2</b> 23,000→<b>39% 13,820원</b>(한 통 6,910원꼴 · @wjddlfdid47 릴스·스레드) · " +
        ("5곳 모두 공개" if published else "4곳 공개, 유튜브는 업로드 22% 멈춤으로 초안(PRE-vWzJ-KM)") +
        " · 오늘 <b>" + total_txt + "건</b> 발행"
    )
    if not published:
        # replace the old "참고 — 업로드 대기" line with the updated pending list
        for i, ln in enumerate(lines):
            if ln.startswith("참고 — 업로드 대기"):
                lines[i] = (
                    "참고 — 업로드 대기 <b>4건</b>(듄: 파트 3 초안 ghdm8G0X-b4 · 굿파트너2 초안 Ba1B_H-kMc4 · <b>호프</b> 초안 yC-ty9rdyPQ · <b>크리넥스</b> 초안 PRE-vWzJ-KM)은 아직 공개 전 · "
                    "크리넥스 쇼츠는 유튜브 업로드가 22%에서 멈춰 초안으로 남음(제목·설명·공개 설정 입력 후 게시 클릭 · 업로드·처리 완료 시 공개 전환 예정) · "
                    "폰 전달용 경량본 work/inpock-1220e/shorts-kleenex-1220-mobile.mp4 (1.80MB)"
                )
                break

d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("updated", d["updated"], "| mode", mode, "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]})
