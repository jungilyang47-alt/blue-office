# -*- coding: utf-8 -*-
"""12.27 17:39 유튜브 '오늘이슈' 테슬라 FSD 롱폼 공개 업로드 반영: 오늘 발행 14→15건, 유튜브 0→1(발행 1)"""
import json, datetime

PATH = "data.json"
d = json.load(open(PATH, encoding="utf-8"))
URL = "https://youtu.be/Cxd34OQI9yQ"

d["date"] = "12.27"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}
vd = ch["video"]

item = {
    "account": "유튜브 오늘이슈",
    "brief": (
        "자동차·테슬라 롱폼 — 중국산 테슬라 FSD 한국 도입 특례(국토교통부 12.16 보도설명자료·11.20 보도참고자료) · "
        "10.22 특례 신청→11.20 보완 요구→12.7 보완서류(약 200쪽)→12.18 첫 기술검토 회의 · "
        "EU TCMV 12.15 TAD 승인안 가결(RDW 18개월 검증·3,000시간·180만 km·기능 조정 4가지) · "
        "국내 테슬라 238,968대 중 중국산 76.7%(183,407대) · UN R171 02 시리즈·자동차관리법 개정안(2220196) · "
        "4분 49초 · 1920×1080 · 썸네일 1280×720 · AI 사용 고지 '예'(제목 아래 AI 라벨) · 재생목록 자동차·전기차 이슈 1번 · "
        "챕터 6개 · 카테고리 자동차/교통 · 아동용 아님 · 유료 프로모션 아니요 · 태그 15개 · 쿠팡·제휴 0건"
    ),
    "time": "17:39",
    "url": URL,
}
vd["items"] = [item] + [it for it in vd["items"] if it.get("url") != URL]
vd["badge"] = "발행 1"
vd["note"] = vd["note"].replace(
    '으로 오늘 유튜브 발행 없음 · ',
    '은 유지 — 다만 17:39 롱폼 1편은 일양님 승인("이 테슬라 FSD 롱폼 시안을 유튜브 오늘이슈 채널에 공개 업로드해 주세요")으로 공개 업로드 · ',
)
vd["note"] = vd["note"] + (
    " · 17:39 유튜브 '오늘이슈' 롱폼 공개 — ‘중국산 테슬라 FSD 한국 도입 언제? 12월 7일 보완서류와 EU TAD 승인 총정리’(4분 49초, Cxd34OQI9yQ) · "
    "업로드본 work/yt-longform-fsd-1227/tesla-fsd-longform-web.mp4(1920×1080 · 30fps · CRF30.5 · 20.2MB — 원본 93.5MB가 브라우저 업로더 한도 초과라 1080p 경량 encode) · "
    "썸네일 work/yt-longform-fsd-1227/thumb.jpg(1280×720) · 설명란 2,017자(타임스탬프 6개·자료 출처·CC 크레딧 6장·해시태그 5개) · 태그 15개 · AI 사용 고지 '예' · "
    "재생목록 자동차·전기차 이슈 1번(총 3편, list PLTZL2uH8S81U…) · 카테고리 자동차/교통 · 아동용 아님 · 유료 프로모션 아니요 · 화질 표준·고화질 처리 완료 · "
    "비로그인 watch HTTP 200·oEmbed 정상(오늘이슈 @iyJung) · 스크린샷 work/yt-longform-fsd-1227/yt-published.png(Studio 목록)·yt-published-watch.png(공개 페이지) · "
    "12-20 유튜브 업로드 중단 지시는 계속 유효(이번 건은 개별 승인)"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = str(int(s["value"]) + 1)

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>14건</b>", "오늘 <b>15건</b>")
new_lines = [
    "17:39 <b>유튜브 '오늘이슈' 롱폼 공개 업로드</b> — <b>중국산 테슬라 FSD 한국 도입 언제? 12월 7일 보완서류와 EU TAD 승인 총정리</b>(4분 49초 · Cxd34OQI9yQ · 1920×1080 · 썸네일 1280×720 · AI 사용 고지 '예' · "
    "재생목록 자동차·전기차 이슈 1번 · 카테고리 자동차/교통 · 챕터 6개 · 설명란 출처·CC 크레딧·해시태그 5개 · 태그 15개 · 쿠팡·제휴 0건), 오늘 <b>15건</b> 발행,",
]
if lines and lines[-1].startswith("참고"):
    lines[len(lines) - 1:len(lines) - 1] = new_lines
else:
    lines.extend(new_lines)

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]})
print("video items:", len(vd["items"]), "| bubble lines:", len(lines))
print("14건 left in bubble:", sum(l.count("오늘 <b>14건</b>") for l in lines), "| 15건:", sum(l.count("오늘 <b>15건</b>") for l in lines))
