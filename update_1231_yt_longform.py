# -*- coding: utf-8 -*-
"""12.31 새벽(05:33 KST) 유튜브 '오늘이슈' 롱폼 공개 업로드 반영 + 12.31 날짜 롤오버.
- 12-30 18:00 정기 회차가 크레딧 소진으로 지연되어 12-31 04:00 초기화 후 제작·05:33 공개됨(12-30 지연분).
- data.json: date 12.30 → 12.31, 오늘 발행 16 → 1(12.31 첫 발행 = 이 영상), 유튜브·클립 0 → 발행 1.
"""
import json, datetime, os, shutil

BASE = "/workspace/work/blue-office-repo"
URL = "https://www.youtube.com/watch?v=uGGXF6pf6Yk"
VID = "uGGXF6pf6Yk"
TIME = "05:33"
TITLE = "2027년 자동차보험 대개편! 8주룰·향후치료비·스마트워치 보상·견인비 총정리"
DUR = "4분 57.8초"
MB = 4.86
DESC_LEN = 3782

d = json.load(open(os.path.join(BASE, "data.json"), encoding="utf-8"))
shutil.copyfile(os.path.join(BASE, "data.json"), os.path.join(BASE, "data.json.bak_1230_yt_longform_rollover"))

d["date"] = "12.31"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}
vd = ch["video"]

item = {
    "account": "유튜브 오늘이슈",
    "brief": (
        "12-30 18:00 정기 회차 지연분(12-31 05:33 업로드) — 자동차·전기차 롱폼: 2027년 자동차보험 대개편! "
        "8주룰·향후치료비·스마트워치 보상·견인비 총정리"
        "(원고: 오토 인사이드 30번째 ilyang-auto.tistory.com/30) · "
        "8주룰(2026.9.10 시행): 상해등급 12~14급 경상환자 8주 초과 치료 시 자배원 장기치료 검토 필수·1~11급·임산부·만 7세 이하 제외 · "
        "시행 석 달(12.14까지) 신청 2만 1,118건 — 전부 승인 17.5%·일부 19.5%·불승인 62.8% · "
        "향후치료비(2026.10.25 이후 개시 계약): 1~11급 중상환자만 지급, 경상환자는 실제 치료비 · "
        "12·7 약관 개선: 스마트워치 소지품 보상·대물배상 견인비 기준·운전자보험(법원·종료 후 합의·MRA) · "
        "2027년 보험료 1% 인하 논의(12.29 미확정)·11월 손해율 81.6%·정비공임 3.4%·도장재료대 17% 인상 · "
        f"{DUR} · 960×540 · 24fps · 5MB 이하 경량본 {MB}MB · -14.4 LUFS · AI 사용 고지 '예' · "
        "AI 연출 영상 클립 4종 4컷(비 오는 도로 추돌·의사 X-ray 상담·스마트워치 파손·견인차 견인) · "
        "음성 speech ko-kr-storyteller-1 · 재생목록 자동차·전기차 이슈 · 챕터 6개 · 카테고리 자동차/교통 · "
        "맞춤 썸네일 thumb.jpg(1280×720) · 아동용 아님 · 유료 프로모션 아니요 · 태그 15개 · 쿠팡·제휴 0건"
    ),
    "time": TIME,
    "url": URL,
}
vd["items"] = [item]
vd["badge"] = "발행 1"
vd["note"] = (
    f"12.31 — {TIME} 유튜브 '오늘이슈' 롱폼 공개 업로드(12-30 18:00 정기 회차 지연분 · 12-30 18:14 크레딧 소진으로 불발 → 12-31 04:00 일일 크레딧 초기화 후 v3·v4 AI 클립·48컷 TTS·빌드·업로드) — "
    f"‘{TITLE}’({DUR}, {VID}) · 업로드본 work/yt-longform-autoins-1230/autoins-2027-longform-5mb.mp4(960×540 · 24fps · {MB}MB · 2-pass 76k+AAC 48k mono · -14.4 LUFS) · "
    "원본 work/yt-longform-autoins-1230/autoins-2027-longform.mp4(1920×1080 · 30fps · 297.8초) · 썸네일 work/yt-longform-autoins-1230/thumb.jpg(1280×720) · "
    f"설명란 {DESC_LEN}자(타임스탬프 6개·1차 자료 출처 14건·CC 크레딧 6장·AI 연출 고지·해시태그 5개) · 태그 15개 · AI 사용 고지 '예' · "
    "재생목록 자동차·전기차 이슈 · 카테고리 자동차/교통 · 아동용 아님 · 유료 프로모션 아니요 · 맞춤 썸네일 적용 · "
    "비로그인 watch HEAD HTTP 200·oEmbed 정상(오늘이슈 @iyJung) · 스크린샷 work/yt-longform-autoins-1230/yt-published-watch.png · "
    "업로드 대기 4건은 기존 초안 그대로"
)

# 12.31 롤오버: 다른 채널은 첫 회차(07:00 인포크링크) 전이라 빈 상태로 초기화
ch["instagram"]["items"] = []
ch["instagram"]["badge"] = "0"
ch["instagram"]["note"] = "12.31 — 오늘 발행 없음(07:00 인포크링크 회차 전)"
ch["threads"]["items"] = []
ch["threads"]["badge"] = "0"
ch["threads"]["note"] = "12.31 — 오늘 발행 없음(07:00 인포크링크 회차 전)"
ch["naver"]["items"] = []
ch["naver"]["badge"] = "0"
ch["naver"]["note"] = "12.31 — 오늘 발행 없음(티스토리 승인 관리 14:00 회차 대기)"

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "1"

lines = d["bubble"]["lines"]
ref_note = ""
for l in lines:
    if l.startswith("참고 — 업로드 대기"):
        ref_note = l
new_lines = [
    f"{TIME} <b>유튜브 '오늘이슈' 롱폼 공개 업로드(12-30 18:00 회차 지연분)</b> — <b>{TITLE}</b>({DUR} · {VID} · 960×540 24fps · 5MB 이하 경량본 {MB}MB · -14.4 LUFS · AI 사용 고지 '예' · "
    "AI 연출 영상 클립 4종 4컷(추돌·의사 상담·스마트워치 파손·견인차) · 음성 ko-kr-storyteller-1 · 재생목록 자동차·전기차 이슈 · 카테고리 자동차/교통 · 챕터 6개 · 맞춤 썸네일 thumb.jpg · 쿠팡·제휴 0건), 오늘 <b>1건</b> 발행,",
    f"<b>설명란</b> {DESC_LEN}자(타임스탬프 6개·1차 자료 출처 14건·CC 크레딧 6장·AI 연출 고지·해시태그 5개) · 태그 15개 · 원본 297.8초 1920×1080 30fps · 비로그인 watch HEAD HTTP 200·oEmbed 정상(오늘이슈 @iyJung) · 스크린샷 work/yt-longform-autoins-1230/yt-published-watch.png,",
]
if ref_note:
    new_lines.append(ref_note)
d["bubble"]["lines"] = new_lines

with open(os.path.join(BASE, "data.json"), "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]})
print("video items:", len(vd["items"]), "| bubble lines:", len(new_lines))
