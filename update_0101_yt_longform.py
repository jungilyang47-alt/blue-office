# -*- coding: utf-8 -*-
"""01.01 새벽(05:31 KST) 유튜브 '오늘이슈' 롱폼 공개 업로드 반영 + 01.01 날짜 롤오버.
- 12-31 18:00 정기 회차가 크레딧 소진으로 지연되어 01-01 04:00 초기화 후 제작·05:31 공개됨(12-31 지연분).
- data.json: date 12.31 → 01.01, 오늘 발행 16 → 1(01.01 첫 발행 = 이 영상), 유튜브 발행 0 → 발행 1.
"""
import json, datetime, os, shutil

BASE = "/workspace/work/blue-office-repo"
URL = "https://www.youtube.com/watch?v=tIASDx62KDA"
VID = "tIASDx62KDA"
TIME = "05:31"
TITLE = "2027년 7월 1일 전기차 사용후 배터리 성능평가 재제조 재사용 재활용 3등급 과태료 300만 원 정리"
DUR = "4분 31.7초"
MB = 4.63
DESC_LEN = 3584

d = json.load(open(os.path.join(BASE, "data.json"), encoding="utf-8"))
shutil.copyfile(os.path.join(BASE, "data.json"), os.path.join(BASE, "data.json.bak_0101_yt_longform_rollover"))

d["date"] = "01.01"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}
vd = ch["video"]

item = {
    "account": "유튜브 오늘이슈",
    "brief": (
        "12-31 18:00 정기 회차 지연분(01-01 05:31 업로드) — 자동차·전기차 롱폼: 2027년 7월 1일 전기차 사용후 배터리 성능평가 "
        "재제조 재사용 재활용 3등급 과태료 300만 원 정리"
        "(원고: 오토 인사이드 31번째 ilyang-auto.tistory.com/31) · "
        "자동차관리법 개정(법률 제21412호, 2026.2.27 공포·2027.7.1 시행) 제35조의13~19 — 전기·하이브리드·수소전기차 사용후 배터리를 떼기 전 성능평가 의무(지자체 반납만 제외) · "
        "폐차는 해체업체가 소유자를 대신해 분리 전 평가(2027.7.1 이후 폐차 요청분), 리콜·무상수리→제작자, 사고→정비·해체업자, 교환→소유자 · "
        "3등급: 재제조(구동축전지·국토부), 재사용(ESS 등 저장매체·산업통상부), 재활용(기후에너지환경부) · 등급 외 사용 금지, 상위 등급의 하위 용도 사용만 허용 · "
        "제재: 성능평가 미이행 300만 원 이하 과태료, 결과 위조·등급 외 사용 1년 이하 징역 또는 1천만 원 이하 벌금, 안전성시험 거짓 3년 이하 징역 또는 3천만 원 이하 벌금, 유통 전 안전검사 미합격 차 판매·운행 100만 원 이하 과태료 · "
        "재제조: 부품제작자등 등록→안전성시험→유통 전 안전검사→정기 자동차검사로 갈음 · "
        "사용후배터리법(법률 제21683호, 2027.5.27 시행): 유통·재사용사업자 등록, 거래 상대방 제한·성능평가 결과 제공, 공제·보험(미가입 300만 원 이하 과태료), 미등록 영업 1년 이하 징역 또는 1천만 원 이하 벌금 · "
        "재생원료 인증제·함유율 목표제 늦어도 2029.5.26 · "
        "인프라: 2027년 성능평가 인프라 구축비 158억 원 신규 편성, 한국교통안전공단 자동차검사소 51곳 장비 구축(향후 3년), 사용후 배터리 종합안전관리센터 2027~2029년 245억 원 · "
        f"{DUR} · 960×540 · 24fps · 5MB 이하 경량본 {MB}MB · -14.5 LUFS · AI 사용 고지 '예' · "
        "AI 연출 영상 클립 3종 3컷(정비소 리프트 배터리 탈거·시험대 배터리 진단 검사·재제조 모듈 조립 라인) · "
        "음성 speech ko-kr-storyteller-1 · 재생목록 자동차·전기차 이슈 · 챕터 6개 · 카테고리 자동차/교통 · "
        "맞춤 썸네일 thumb.jpg(1280×720) · 아동용 아님 · 유료 프로모션 아니요 · 태그 15개 · 쿠팡·제휴 0건"
    ),
    "time": TIME,
    "url": URL,
}
vd["items"] = [item]
vd["badge"] = "발행 1"
vd["note"] = (
    f"01.01 — {TIME} 유튜브 '오늘이슈' 롱폼 공개 업로드(12-31 18:00 정기 회차 지연분 · 12-31 18:06 크레딧 소진으로 불발 → 01-01 04:00 일일 크레딧 초기화 후 48컷 TTS·빌드·인코딩·업로드) — "
    f"‘{TITLE}’({DUR}, {VID}) · 업로드본 work/yt-longform-evbattery-1231/evbattery-2027-longform-5mb.mp4(960×540 · 24fps · {MB}MB · 2-pass 82k+AAC 48k mono · -14.5 LUFS) · "
    "원본 work/yt-longform-evbattery-1231/evbattery-2027-longform.mp4(1920×1080 · 30fps · 271.7초) · 썸네일 work/yt-longform-evbattery-1231/thumb.jpg(1280×720) · "
    f"설명란 {DESC_LEN}자(타임스탬프 6개·1차 자료 출처 10건·원고 1건·CC 크레딧 6장·AI 연출 고지·해시태그 5개) · 태그 15개 · AI 사용 고지 '예' · "
    "재생목록 자동차·전기차 이슈 · 카테고리 자동차/교통 · 아동용 아님 · 유료 프로모션 아니요 · 맞춤 썸네일 적용 · "
    "비로그인 watch HTTP 200·oEmbed 200(오늘이슈 @iyJung) · @iyJung/videos 최상단 노출 · 스크린샷 work/yt-longform-evbattery-1231/yt-published-watch.png · 업로드 대기 4건은 기존 초안 그대로"
)

# 01.01 롤오버: 다른 채널은 첫 회차(07:00 인포크링크) 전이라 빈 상태로 초기화
ch["instagram"]["items"] = []
ch["instagram"]["badge"] = "0"
ch["instagram"]["note"] = "01.01 — 오늘 발행 없음(07:00 인포크링크 회차 전)"
ch["threads"]["items"] = []
ch["threads"]["badge"] = "0"
ch["threads"]["note"] = "01.01 — 오늘 발행 없음(07:00 인포크링크 회차 전)"
ch["naver"]["items"] = []
ch["naver"]["badge"] = "0"
ch["naver"]["note"] = "01.01 — 오늘 발행 없음(티스토리 승인 관리 14:00 회차 대기)"

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "1"

lines = d["bubble"]["lines"]
ref_note = ""
for l in lines:
    if l.startswith("참고 — 업로드 대기"):
        ref_note = l
new_lines = [
    f"{TIME} <b>유튜브 '오늘이슈' 롱폼 공개 업로드(12-31 18:00 회차 지연분)</b> — <b>{TITLE}</b>({DUR} · {VID} · 960×540 24fps · 5MB 이하 경량본 {MB}MB · -14.5 LUFS · AI 사용 고지 '예' · "
    "AI 연출 영상 클립 3종 3컷(배터리 탈거·배터리 검사·재제조 라인) · 음성 ko-kr-storyteller-1 · 재생목록 자동차·전기차 이슈 · 카테고리 자동차/교통 · 챕터 6개 · 맞춤 썸네일 thumb.jpg · 쿠팡·제휴 0건), 오늘 <b>1건</b> 발행,",
    f"<b>설명란</b> {DESC_LEN}자(타임스탬프 6개·1차 자료 출처 10건·원고 1건·CC 크레딧 6장·AI 연출 고지·해시태그 5개) · 태그 15개 · 원본 271.7초 1920×1080 30fps · 비로그인 watch HTTP 200·oEmbed 200(오늘이슈 @iyJung) · 스크린샷 work/yt-longform-evbattery-1231/yt-published-watch.png,",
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
