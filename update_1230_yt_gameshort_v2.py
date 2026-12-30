# -*- coding: utf-8 -*-
"""12.30 오늘의 겜이슈 정기 첫 회차(『오딘Q: 발키리스콜』 한·대·일 사전예약 시작) 공개 완료 반영:
경량본(5.34MB·720×1280) 재업로드 성공 → 오늘 발행 12→13건, 유튜브·클립 채널 '발행 0'→'발행 1'."""
import json, datetime, shutil, os, sys

BASE = "/workspace/work/blue-office-repo"
PATH = os.path.join(BASE, "data.json")
d = json.load(open(PATH, encoding="utf-8"))
URL = "https://www.youtube.com/shorts/P7BG6-wkYdo"
TIME = sys.argv[1] if len(sys.argv) > 1 else "13:34"

shutil.copyfile(PATH, os.path.join(BASE, "data.json.bak_1230_yt_gameshort_v2"))

d["date"] = "12.30"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}
vd = ch["video"]

brief = (
    "12-30 정기 첫 회차 — '오늘의 겜이슈' 쇼츠 공개 업로드(5.34MB 경량본 재업로드): 『오딘Q: 발키리스콜』(카카오게임즈·라이온하트 스튜디오) "
    "한국·대만·일본 동시 사전예약 시작(12-29 11:00) · 2027-01-26 한·대·일 동시 출시(PC·모바일 크로스플랫폼) · "
    "언리얼 엔진5 기반 쿼터뷰 풀 3D 심리스 오픈월드 · '오딘: 발할라 라이징' 세계관 계승 · "
    "종족 6종(휴먼·볼바·엘프·요툰·드워프·발키리) · 클래스 워리어·세이지·로그·디바인 · 월드 4종(미드가르드·요툰헤임·스바르트알파헤임·헬헤임) · "
    "개기일식(나글파르)·점령전(길드 세금)·전략적 스킬 · 1.14~21 캐릭터명 선점(히든 캐릭터명 경품) · 52.50초 · 720×1280 30fps H.264/AAC · -14.3 LUFS · "
    "오딘Q 공식 홈페이지 mp4(메인 비주얼·월드·클래스)+공식 스크린샷 2종+자체 카드 3종(6종족·일정·경품) · 음성 speech ko-kr-storyteller-1(11구절) · "
    "자체 합성 BGM -25dB · 카테고리 게임 · 아동용 아님 · AI 사용 고지 '예'(공개 페이지 AI 라벨) · 유료 프로모션 아니요 · 해시태그 10개(#Shorts 포함) · 쿠팡·제휴 0건"
)
new_item = {"account": "유튜브 오늘의 겜이슈", "brief": brief, "time": TIME, "url": URL}
vd["items"] = [new_item] + [it for it in vd.get("items", []) if it.get("url") != URL]
vd["badge"] = "발행 %d" % len(vd["items"])
vd["note"] = (
    "12.30 — 13:34 오늘의 겜이슈 정기 첫 회차(오딘Q: 발키리스콜 사전예약) 공개 업로드 — P7BG6-wkYdo · "
    "경량본 shots-odinq-prereg-1230-mobile.mp4(5.34MB·720×1280·52.50초)로 원격 브라우저 재업로드 성공(오전 1080p 14~15MB 3회 실패 후) · "
    "제목·설명 1,253자(공식 출처 7건·AI 음성 고지·해시태그 10개 #Shorts 포함) · 카테고리 게임 · 아동용 아님 · AI 사용 고지 '예' · 유료 프로모션 아니요 · "
    "맞춤 썸네일은 전화번호 인증 전이라 자동 썸네일 · 비로그인 HTTP 200 · oEmbed 200(오늘의 겜이슈/@todaygameissue) · 스크린샷 work/yt-gameissue-1230-1/studio-odinq-published-dialog.png·studio-odinq-shorts-list.png·yt-odinq-published-shorts.png"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = str(int(s["value"]) + 1)

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>12건</b>", "오늘 <b>13건</b>")
new_line = (
    "13:34 <b>오늘의 겜이슈 정기 첫 회차 쇼츠 공개 업로드(경량본 재업로드)</b> — <b>『오딘Q: 발키리스콜』 한·대·일 사전예약 시작</b>(52.50초 · 720×1280 · 30fps · -14.3 LUFS · "
    "경량본 5.34MB · 오딘Q 공식 홈페이지 mp4+공식 스크린샷+자체 카드 3종 · 음성 ko-kr-storyteller-1 · AI 사용 고지 '예' · 카테고리 게임 · 아동용 아님 · 해시태그 10개 · 쿠팡·제휴 0건 · P7BG6-wkYdo), "
    "오늘 <b>13건</b> 발행,"
)
if lines and lines[-1].startswith("참고"):
    lines.insert(len(lines) - 1, new_line)
else:
    lines.append(new_line)

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]})
print("video items:", len(vd["items"]), [it["url"] for it in vd["items"]], "| bubble lines:", len(lines),
      "| 12건 left:", sum(l.count("오늘 <b>12건</b>") for l in lines), "| 13건:", sum(l.count("오늘 <b>13건</b>") for l in lines))
