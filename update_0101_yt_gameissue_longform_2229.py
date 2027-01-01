# -*- coding: utf-8 -*-
"""01.01 22:29 유튜브 '오늘의 겜이슈' 롱폼(무한대 ANANTA D-14) 공개 업로드 반영 — 오늘 발행 17→18건, 유튜브·클립 배지 발행 3→4."""
import json, datetime, os, shutil

BASE = "/workspace/work/blue-office-repo"
URL = "https://www.youtube.com/watch?v=T6EiLqeQstw"
VID = "T6EiLqeQstw"
TIME = "22:29"
TITLE = "무한대 ANANTA D-14 총정리 — 1월 15일 오전 11시 출시 · 캐릭터 뽑기 없는 도시 오픈월드 RPG"
DUR = "4분 50.8초"
MB = 4.81
DESC_LEN = 1891

d = json.load(open(os.path.join(BASE, "data.json"), encoding="utf-8"))
shutil.copyfile(os.path.join(BASE, "data.json"), os.path.join(BASE, "data.json.bak_0101_yt_gameissue_longform_2229"))

d["date"] = "01.01"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}
vd = ch["video"]

item = {
    "account": "유튜브 오늘의 겜이슈",
    "brief": (
        "금요일 20:00 정기 회차(22:29 업로드) — 종합게임 롱폼: 무한대 ANANTA D-14 총정리(넷이즈·네이키드 레인, 2027-01-15 02:00 UTC=한국 오전 11시 출시) · "
        "공식 사이트 사전예약 34,646,586명(1/1 22시) · 보상 6종(1,500만~3,500만·SNS 700만) · "
        "무대 신계(NOVA CITY)·중소(CHONGXIAO) 능운시, 미란호·명포구·성중구·용서촌·석속구 · "
        "캐릭터 6명(캡틴·시야·타피·리키·영롱·세이머) · 캐릭터 뽑기 없음 · PS5 예약 패키지 14,900원 · 1/8~9 상하이 시연 · "
        f"{DUR}(290.8초) · 960×540 · 24fps · 5MB 이하 경량본 {MB}MB(4,807,895B) · -14.4 LUFS · AI 사용 고지 '예' · "
        "공식 게임 소개 트레일러 21컷 + 공식 캐릭터 영상 6컷(원음 제거) + 자체 카드 20컷(47컷·6챕터) · 음성 speech ko-kr-storyteller-1 · "
        "카테고리 게임 · 맞춤 썸네일은 전화번호 인증 전이라 자동 썸네일 · 아동용 아님 · 유료 프로모션 아니요 · 태그 14개 · 쿠팡·제휴 0건"
    ),
    "time": TIME,
    "url": URL,
}
vd["items"] = [item] + [it for it in vd.get("items", []) if it.get("url") != URL]
vd["badge"] = f"발행 {len(vd['items'])}"
vd["note"] = (
    vd.get("note", "")
    + f" · 22:29 유튜브 '오늘의 겜이슈' 롱폼 공개: ‘{TITLE}’({DUR} · {VID} · 금요일 20:00 정기 회차 · "
    f"업로드본 work/yt-gameissue-longform-0101/ananta-longform-0101-5mb.mp4(960×540 · 24fps · {MB}MB · 2-pass 77k+AAC 48k mono · -14.4 LUFS) · "
    f"원본 work/yt-gameissue-longform-0101/ananta-longform-0101.mp4(1920×1080 · 30fps · 290.8초 · 239.4MB) · 썸네일 thumb.jpg(1280×720) · "
    f"설명란 {DESC_LEN}자(43줄·챕터 6·출처·해시태그 10) · 태그 14개 · AI 사용 고지 '예' · 카테고리 게임 · 아동용 아님 · 유료 프로모션 아니요 · "
    "자동 썸네일 · 비로그인 watch HTTP 200·oEmbed 200(오늘의 겜이슈 @todaygameissue) · 스크린샷 work/yt-gameissue-longform-0101/yt-ananta-published-watch.png)"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = str(int(s["value"]) + 1)

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>17건</b>", "오늘 <b>18건</b>").replace("오늘 17건", "오늘 18건")
new_lines = [
    f"{TIME} <b>유튜브 '오늘의 겜이슈' 롱폼 공개 업로드(금요일 20:00 정기 회차)</b> — <b>{TITLE}</b>({DUR} · {VID} · 960×540 24fps · 5MB 이하 경량본 {MB}MB · -14.4 LUFS · AI 사용 고지 '예' · "
    "공식 게임 소개 트레일러 21컷+공식 캐릭터 영상 6컷(원음 제거)+자체 카드 20컷 · 음성 ko-kr-storyteller-1 · 카테고리 게임 · 챕터 6개 · 쿠팡·제휴 0건), 오늘 <b>18건</b> 발행,",
    f"<b>설명란</b> {DESC_LEN}자(43줄·챕터 6·출처·해시태그 10) · 태그 14개 · 원본 290.8초 1920×1080 30fps · 비로그인 watch HTTP 200·oEmbed 200(오늘의 겜이슈 @todaygameissue) · 스크린샷 work/yt-gameissue-longform-0101/yt-ananta-published-watch.png,",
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
print("18건:", sum(l.count("18건") for l in lines), "| 17건 left:", sum(l.count("17건") for l in lines))
