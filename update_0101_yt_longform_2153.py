# -*- coding: utf-8 -*-
"""01.01 21:53 유튜브 '오늘이슈' 롱폼(커넥티드카) 공개 업로드 반영 — 오늘 발행 16→17건, 유튜브·클립 배지 발행 2→3."""
import json, datetime, os, shutil

BASE = "/workspace/work/blue-office-repo"
URL = "https://www.youtube.com/watch?v=ME8YLa-fiOs"
VID = "ME8YLa-fiOs"
TIME = "21:53"
TITLE = "커넥티드자동차 해킹 백도어 대응 자동차관리법 개정안 CSMS 매년 사후심사 소프트웨어 조작 10년 이하 징역 정리"
DUR = "4분 52.2초"
MB = 4.84
DESC_LEN = 3959

d = json.load(open(os.path.join(BASE, "data.json"), encoding="utf-8"))
shutil.copyfile(os.path.join(BASE, "data.json"), os.path.join(BASE, "data.json.bak_0101_yt_longform_2153"))

d["date"] = "01.01"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}
vd = ch["video"]

item = {
    "account": "유튜브 오늘이슈",
    "brief": (
        "01-01 18:00 정기 회차 지연분(21:53 업로드) — 자동차·전기차 롱폼: 커넥티드자동차 해킹 백도어 대응 자동차관리법 개정안 "
        "CSMS 매년 사후심사 소프트웨어 조작 10년 이하 징역 정리"
        "(원고: 오토 인사이드 32번째 ilyang-auto.tistory.com/33) · "
        "12.29~30 조인철 더불어민주당 의원 대표발의 자동차관리법 개정안 2건(국회 심의 전 발의) · "
        "개정안 ① 인증 뒤 매년 사후심사(미통과 시 인증 취소·효력정지) ② 사고 인지 24시간 내 신고·대응(지연 2천만 원 과태료·매출액 3% 과징금) "
        "③ 백도어 사전 점검 ④ SW 임의 조작 10년 이하 징역·1억 원 이하 벌금(현행 2년·2천만 원) · "
        "CSMS 인증 유효기간 3년·만료 5개월 전 갱신(시행규칙 제40조의27)·한국교통안전공단 대행 · "
        "배경: 자동차 사이버보안 사고 2023년 295→2024년 409→2025년 494건 · "
        "단속: 4월 국토부 수사의뢰→10.27 서울경찰청 80명 송치·비인가 장치 21개 압수(FSD 무단 활성화) · "
        "2027.8.14 비자율주행차·기존 양산 차종까지 CSMS 인증 확대 · "
        f"{DUR} · 960×540 · 24fps · 5MB 이하 경량본 {MB}MB · -14.3 LUFS · AI 사용 고지 '예' · "
        "AI 연출 영상 클립 4종 4컷(커넥티드카 해킹·정비소 OTA 진단·보안 관제센터·자동차 생산라인) · "
        "음성 speech ko-kr-storyteller-1 · 재생목록 자동차·전기차 이슈 · 챕터 6개 · 카테고리 자동차/교통 · "
        "맞춤 썸네일 thumb.jpg(1280×720) · 아동용 아님 · 유료 프로모션 아니요 · 태그 15개 · 쿠팡·제휴 0건"
    ),
    "time": TIME,
    "url": URL,
}
vd["items"] = [item] + [it for it in vd.get("items", []) if it.get("url") != URL]
vd["badge"] = f"발행 {len(vd['items'])}"
vd["note"] = (
    vd.get("note", "")
    + f" · 21:53 유튜브 '오늘이슈' 롱폼 공개: ‘{TITLE}’({DUR} · {VID} · 01-01 18:00 정기 회차가 18:10 크레딧 소진으로 중단 → 20:23 리셋 티켓 충전 후 48컷 TTS·빌드·인코딩·업로드 · "
    f"업로드본 work/yt-longform-connectedcar-0101/connectedcar-2027-longform-5mb.mp4(960×540 · 24fps · {MB}MB · 2-pass 78k+AAC 48k mono · -14.3 LUFS) · "
    f"원본 work/yt-longform-connectedcar-0101/connectedcar-2027-longform.mp4(1920×1080 · 30fps · 292.2초) · 썸네일 thumb.jpg(1280×720) · "
    f"설명란 {DESC_LEN}자(타임스탬프 6개·1차 자료 출처 10건·원고 1건·CC 크레딧 6장·AI 연출 고지·해시태그 5개) · 태그 15개 · AI 사용 고지 '예' · "
    "재생목록 자동차·전기차 이슈 · 카테고리 자동차/교통 · 아동용 아님 · 유료 프로모션 아니요 · 맞춤 썸네일 적용 · "
    "비로그인 watch HTTP 200·oEmbed 200(오늘이슈 @iyJung) · @iyJung/videos 최상단 노출 · 스크린샷 work/yt-longform-connectedcar-0101/yt-published-watch.png)"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = str(int(s["value"]) + 1)

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>15건</b>", "오늘 <b>17건</b>").replace("오늘 16건", "오늘 17건")
new_lines = [
    f"{TIME} <b>유튜브 '오늘이슈' 롱폼 공개 업로드(01-01 18:00 정기 회차 지연분)</b> — <b>{TITLE}</b>({DUR} · {VID} · 960×540 24fps · 5MB 이하 경량본 {MB}MB · -14.3 LUFS · AI 사용 고지 '예' · "
    "AI 연출 영상 클립 4종 4컷(커넥티드카 해킹·OTA 진단·보안 관제센터·생산라인) · 음성 ko-kr-storyteller-1 · 재생목록 자동차·전기차 이슈 · 카테고리 자동차/교통 · 챕터 6개 · 맞춤 썸네일 thumb.jpg · 쿠팡·제휴 0건), 오늘 <b>17건</b> 발행,",
    f"<b>설명란</b> {DESC_LEN}자(타임스탬프 6개·1차 자료 출처 10건·원고 1건·CC 크레딧 6장·AI 연출 고지·해시태그 5개) · 태그 15개 · 원본 292.2초 1920×1080 30fps · 비로그인 watch HTTP 200·oEmbed 200(오늘이슈 @iyJung) · 스크린샷 work/yt-longform-connectedcar-0101/yt-published-watch.png,",
]
if lines and lines[-1].startswith("참고"):
    lines[len(lines) - 1:len(lines) - 1] = new_lines
else:
    lines.extend(new_lines)

with open(os.path.join(BASE, "data.json"), "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]})
print("video items:", len(vd["items"]), [it["time"] + " " + it["account"] for it in vd["items"]], "| bubble lines:", len(lines))
print("17건:", sum(l.count("17건") for l in lines), "| 16건 left:", sum(l.count("16건") for l in lines))
