#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.31 오늘의 겜이슈 LCK 쇼츠 재업로드 반영
(-rbY-a7m6LY 업로드 중단 → 14:47 H22kHN7tvkM 재업로드·공개). 발행 건수 변동 없음."""
import json, datetime, shutil, os

OLD = "-rbY-a7m6LY"
NEW = "https://www.youtube.com/shorts/H22kHN7tvkM"

path = "data.json"
if not os.path.exists("data.json.bak_1231_yt_gameshort_fix"):
    shutil.copy(path, "data.json.bak_1231_yt_gameshort_fix")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}
cv = ch["video"]
for it in cv["items"]:
    if OLD in it.get("url", ""):
        it["url"] = NEW
        it["time"] = "14:47"
        it["brief"] = it["brief"].replace(
            "11시 쇼츠 — ",
            "10:30 정기 쇼츠(11:53 1차 업로드 중단 → 14:47 재업로드 H22kHN7tvkM) — ",
        ).replace(
            "게시 직전 Google 기기 확인(본인 인증 · 숫자 68) 승인 후 공개 · 비로그인 oEmbed 200",
            "11:53 1차 게시본(-rbY-a7m6LY)은 업로드가 끝나지 않아 Studio '업로드가 중단되었습니다' 상태·채널 Shorts 탭 미노출 → 중단 초안 2건(게시본 1·임시본 1) 삭제 후 14:47 0.92MB본 새 업로드·공개(H22kHN7tvkM) · 채널 Shorts 목록 3편·비로그인 노출·oEmbed 200·playabilityStatus OK·AI 라벨 확인",
        )
cv["note"] = cv["note"].replace(OLD, "H22kHN7tvkM") + (
    " — 이후 정정: 11:53 업로드본은 브라우저 세션 종료로 '업로드가 중단되었습니다' 상태로 남아 공개 페이지가 '동영상이 처리 중'·"
    "채널 Shorts 탭에 미노출이었다. 14:40~14:47 YouTube Studio 확인 후 중단된 게시본 1건·임시본 1건 삭제 → "
    "같은 0.92MB본 새 업로드 → 제목·설명 1,854자·태그 10·카테고리 게임·AI 고지 '예'·아동용 아님·유료 프로모션 아니요·공개 → "
    "14:47 공개 게시(H22kHN7tvkM) · 채널 Shorts 목록 3편·비로그인 oEmbed 200·playabilityStatus OK·AI 라벨 확인"
)

lines = d["bubble"]["lines"]
for i, l in enumerate(lines):
    if OLD in l or "11:53 <b>오늘의 겜이슈 쇼츠</b>" in l:
        l = l.replace("11:53 <b>오늘의 겜이슈 쇼츠</b>", "14:47 <b>오늘의 겜이슈 쇼츠(재업로드)</b>")
        l = l.replace("비로그인 oEmbed 200 · 게시 직전 Google 기기 확인(68) 승인 ·",
                      "11:53 1차 업로드(-rbY-a7m6LY)는 업로드 중단으로 Shorts 탭 미노출 → 14:47 0.92MB본 재업로드·공개(H22kHN7tvkM) · 비로그인 oEmbed 200 · 채널 Shorts 목록 노출 ·")
        lines[i] = l

with open(path, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")

print("updated", d["updated"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| video items:", [(it["time"], it["url"]) for it in cv["items"]])
