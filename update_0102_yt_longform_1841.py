# -*- coding: utf-8 -*-
"""01.02 18:41 유튜브 '오늘이슈' 롱폼(UN R185 자율주행 ADS 국제기준) 공개 업로드 반영 — 오늘 발행 14→15건, 유튜브·클립 배지 발행 2→3."""
import json, datetime, os, shutil

BASE = "/workspace/work/blue-office-repo"
URL = "https://www.youtube.com/watch?v=N1yoot1Alog"
VID = "N1yoot1Alog"
TIME = "18:41"
TITLE = "2027년 1월 발효 자율주행 ADS 국제기준 UN R185 제작사 안전 논증 SMS 감사 사후 보고 국내 실증 3,000대 총정리"
DUR = "4분 53.6초"
MB = 13.61
DESC_LEN = 4208

d = json.load(open(os.path.join(BASE, "data.json"), encoding="utf-8"))
shutil.copyfile(os.path.join(BASE, "data.json"), os.path.join(BASE, "data.json.bak_0102_yt_longform_1841"))

d["date"] = "01.02"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}
vd = ch["video"]

item = {
    "account": "유튜브 오늘이슈",
    "brief": (
        "01-02 18:00 정기 회차 — 자동차·전기차 롱폼: 2027년 1월 발효 자율주행 ADS 국제기준 UN R185·GTR 26 — 제작사 안전 논증·SMS 감사·사후 보고·국내 실증 3,000대 총정리"
        "(원고: 오토 인사이드 34번째 ilyang-auto.tistory.com/35) · "
        "2026.6.24 유엔 WP.29 채택(찬성 39·반대 0·기권 0, 같은 날 GTR 26 등록) · 2027년 1월 발효 예정(날짜 미정) · "
        "안전 논증(세이프티 케이스)·SMS 감사(인증서 최대 3년·첫 승인 뒤 1년 내 재평가)·확인시험(시험장·실도로·가상 도구) · "
        "사후 보고: 사고 당시 또는 사고 전 30초 이내 ADS 작동 시 대상, 중대 사건 지체 없이 초기 통보·30일 안 단기 보고·최소 연 1회 정기 보고·DSSAD · "
        "R185(1958년 협정) vs GTR 26(1998년 협정) · 국내 가이드라인(실증 15,000km·제어권 전환 160km당 1회 이하) · "
        "2027년 실증 5~6개 도시 3,000대(광주 1,000대·신규 2,000대)·무인 DRT 전국 50개 노선·구역(개소당 연 최대 10억 원, 국비 50~70%) · "
        f"{DUR} · 720p 24fps · 13.6MB 업로드본(-14.3 LUFS) · AI 사용 고지 '예' · "
        "AI 연출 영상 클립 4종 4컷(해질녘 로보택시·주행시험장·안전 연구실·무인 DRT 셔틀)+CC 실사진 6장+인포그래픽 카드 38컷 · "
        "음성 speech ko-kr-storyteller-1(48컷) · 재생목록 자동차·전기차 이슈 · 챕터 6개 · 카테고리 자동차/교통 · "
        "맞춤 썸네일 thumb.jpg(1280×720) · 아동용 아님 · 유료 프로모션 아니요 · 태그 15개 · 쿠팡·제휴 0건"
    ),
    "time": TIME,
    "url": URL,
}
vd["items"] = [item] + [it for it in vd.get("items", []) if it.get("url") != URL]
vd["badge"] = f"발행 {len(vd['items'])}"
vd["note"] = (
    vd.get("note", "")
    + f" · 18:41 유튜브 '오늘이슈' 롱폼 공개: ‘{TITLE}’({DUR} · {VID} · 01-02 18:00 정기 회차 · "
    f"업로드본 work/yt-longform-unr185-0102/unr185-2027-longform-13mb.mp4(1280×720 · 24fps · 2-pass 300k+AAC 64k · {MB}MB · -14.3 LUFS) · "
    f"원본 work/yt-longform-unr185-0102/unr185-2027-longform.mp4(1920×1080 · 30fps · 293.6초) · 썸네일 thumb.jpg(1280×720) · "
    f"설명란 {DESC_LEN}자(타임스탬프 6개·1차 자료 출처 9건·CC 크레딧 6장·AI 연출 고지·해시태그 6개) · 태그 15개 · AI 사용 고지 '예' · "
    "재생목록 자동차·전기차 이슈 · 카테고리 자동차/교통 · 아동용 아님 · 유료 프로모션 아니요 · 맞춤 썸네일 적용 · "
    "비로그인 watch HTTP 200·oEmbed 200(오늘이슈 @iyJung) · @iyJung/videos 최상단 노출 · 스크린샷 work/yt-longform-unr185-0102/yt-published-watch.png)"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = str(int(s["value"]) + 1)

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>14건</b>", "오늘 <b>15건</b>").replace("오늘 14건", "오늘 15건")
new_lines = [
    f"{TIME} <b>유튜브 '오늘이슈' 롱폼 공개 업로드(01-02 18:00 정기 회차)</b> — <b>{TITLE}</b>({DUR} · {VID} · 720p 24fps · 13.6MB 업로드본 · -14.3 LUFS · AI 사용 고지 '예' · "
    "AI 연출 영상 클립 4종 4컷(로보택시·주행시험장·안전 연구실·무인 DRT 셔틀) · 음성 ko-kr-storyteller-1 48컷 · 재생목록 자동차·전기차 이슈 · 카테고리 자동차/교통 · 챕터 6개(00:00/00:45/01:36/02:26/03:18/04:16) · 맞춤 썸네일 thumb.jpg · 태그 15개 · 쿠팡·제휴 0건), 오늘 <b>15건</b> 발행,",
    f"<b>설명란</b> {DESC_LEN}자(타임스탬프 6개·1차 자료 출처 9건·CC 크레딧 6장·AI 연출 고지·해시태그 6개) · 태그 15개 · 원본 293.6초 1920×1080 30fps · 비로그인 watch HTTP 200·oEmbed 200(오늘이슈 @iyJung) · 스크린샷 work/yt-longform-unr185-0102/yt-published-watch.png,",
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
print("15건:", sum(l.count("15건") for l in lines), "| 14건 left:", sum(l.count("14건") for l in lines))
