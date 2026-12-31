#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Blue Office data.json — 12.31 11:53 오늘의 겜이슈 쇼츠 공개 게시 반영 (오늘 발행 9→10건, 유튜브·클립 배지 발행 1→2)."""
import json, datetime, shutil, os

URL = "https://www.youtube.com/shorts/-rbY-a7m6LY"

path = "data.json"
if not os.path.exists("data.json.bak_1231_yt_gameshort"):
    shutil.copy(path, "data.json.bak_1231_yt_gameshort")
d = json.load(open(path, encoding="utf-8"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
d["updated"] = now.isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}
cv = ch["video"]
cv["items"].append({
    "account": "유튜브 오늘의 겜이슈",
    "brief": ("11시 쇼츠 — 2027 LCK 로스터 전원 확정! 제우스 T1 복귀·바이퍼 DRX · "
              "2027 LCK 10개 팀 최종 로스터(12.04 확정 · 제우스 3년 계약 T1 복귀 · 기인·캐니언 HLE · 도란·카나비·딜라이트 DK · "
              "키움 DRX 5인 전원 새 얼굴(바이퍼 합류) · 농심 2022 월즈 챔프 3인방 · kt 랩터·태윤·켈린 · BNK·DN·브리온)과 2026 LCK 어워드(쵸비 5관왕) 총정리 · "
              "52.6초 · 540×960 30fps · 업로드본 0.92MB 2-pass · -14.5 LUFS · 음성 speech ko-kr-storyteller-1 11구절 · 라이엇 공식 스킬 영상 3컷(제이스·아지르·카이사 / 오리아나·아리 / 리신·야스오) + "
              "공식 스플래시 기반 로스터 카드 7컷 · AI 사용 고지 '예' · 카테고리 게임 · 태그 10개 · 설명 1,854자 · 공개 · 아동용 아님 · 유료 프로모션 아니요 · 쿠팡·제휴 0건 · "
              "게시 직전 Google 기기 확인(본인 인증 · 숫자 68) 승인 후 공개 · 비로그인 oEmbed 200"),
    "time": "11:53",
    "url": URL,
})
cv["badge"] = "발행 %d" % (int(cv["badge"].replace("발행", "").strip()) + 1)
cv["note"] = (
    cv["note"] + " · 11:53 오늘의 겜이슈 쇼츠 공개 게시 '제우스 T1 복귀! 2027 LCK 10개 팀 로스터 전원 확정 총정리 #Shorts'(-rbY-a7m6LY · 52.6초 · 540×960 · 0.92MB 업로드본 · -14.5 LUFS · "
    "음성 ko-kr-storyteller-1 11구절 · 라이엇 공식 챔피언 스킬 영상 3컷 + 공식 스플래시 로스터 카드 7컷 · 자체 합성 BGM -25dB · 고지 '예' · 카테고리 게임 · 태그 10개 · "
    "설명 1,854자 · 아동용 아님 · 유료 프로모션 아니요 · 쿠팡·제휴 0건 · 4.79MB/3.49MB 경량본은 업로더가 약 1.05MB에서 정지·리셋돼 취소 → 0.92MB 초경량본으로 100% 완주 · "
    "게시 직전 Google 본인 인증(기기 확인: Galaxy Z Fold8·Galaxy Tab S10 FE+ 5G 알림 '예' → 숫자 68) 승인 후 공개 · 비로그인 oEmbed 200(오늘의 겜이슈 @todaygameissue) · 공개 페이지 AI 라벨 확인)"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "10"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>9건</b> 발행", "오늘 <b>10건</b> 발행")
new_line = (
    "11:53 <b>오늘의 겜이슈 쇼츠</b> — <b>2027 LCK 로스터 전원 확정! 제우스 T1 복귀·바이퍼 DRX</b>"
    "(제우스 3년 계약 T1 복귀 · 도란 DK · 기인·캐니언 HLE · 키움 DRX 5인 전원 새 얼굴(바이퍼 합류) · 농심 2022 월즈 챔프 3인방 · "
    "2026 LCK 어워드 쵸비 5관왕) · 52.6초 · 540×960 · 업로드본 0.92MB · -14.5 LUFS · 음성 ko-kr-storyteller-1 · "
    "라이엇 공식 스킬 영상 3컷 + 공식 스플래시 로스터 카드 7컷 · AI 고지 '예' · 댓글 유도 질문 · 비로그인 oEmbed 200 · 게시 직전 Google 기기 확인(68) 승인 · 오늘 <b>10건</b> 발행,"
)
if len(lines) >= 1 and lines[-1].startswith("참고"):
    lines.insert(len(lines) - 1, new_line)
else:
    lines.append(new_line)

with open(path, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")

print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]}, "| items:", {c["id"]: len(c.get("items", [])) for c in d["channels"]})
