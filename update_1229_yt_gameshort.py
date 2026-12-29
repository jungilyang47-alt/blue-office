# -*- coding: utf-8 -*-
"""12.29 오늘의 겜이슈 첫 쇼츠(승리의 여신: 니케 신년 업데이트 — 신규 필그림 '도로시: 갓데스') 공개 업로드 반영:
오늘 발행 15→16건, 유튜브·클립 채널 '발행 1'→'발행 2'."""
import json, datetime, shutil, os

BASE = "/workspace/work/blue-office-repo"
PATH = os.path.join(BASE, "data.json")
d = json.load(open(PATH, encoding="utf-8"))
URL = "https://www.youtube.com/shorts/ZupCuTxOyoc"
TIME = "15:45"

shutil.copyfile(PATH, os.path.join(BASE, "data.json.bak_1229_yt_gameshort"))

d["date"] = "12.29"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}
vd = ch["video"]

brief = (
    "12-29 첫 회차 — '오늘의 겜이슈' 채널(UCaWuYUP0iLMMiwKjGGR0Bmg) 첫 쇼츠 공개 업로드: 승리의 여신: 니케 2027 신년 대형 업데이트 — "
    "신규 필그림 SSR '도로시: 갓데스'(12/27 특별방송 공개 · 12/31 점검 11:00~18:00 후 스토리 'FAIRY TALE'S END' · 1/1 00:00~1/22 04:59 픽업 · "
    "수냉 2버스트 지원형 SMG 그레이트풀 오즈 · 무료 모집 115회분 이상 · 스텝업 31회 6,600쥬얼 SSR 선택 상자 · 선택 확정 모집 9종 캐시 패키지 · "
    "레이드 러시 12/31~1/28 · 신규 코스튬 3종+6종 재판매) · 52.07초 · 1080×1920 30fps H.264/AAC · -14.3 LUFS · "
    "공식 프레스킷 PV 클립(원음 제거·자체 합성 BGM -25dB)+공식 이미지 3종+자체 인포그래픽 2종 · 음성 speech ko-kr-storyteller-1(11구절) · "
    "썸네일 1080×1920 · 카테고리 게임 · 아동용 아님 · AI 사용 고지 '예' · 유료 프로모션 아니요 · 해시태그 10개(#Shorts 포함) · 쿠팡·제휴 0건 · "
    "프로필 이미지·배너 적용 완료"
)
new_item = {"account": "유튜브 오늘의 겜이슈", "brief": brief, "time": TIME, "url": URL}
vd["items"] = [new_item] + [it for it in vd.get("items", []) if it.get("url") != URL]
vd["badge"] = "발행 %d" % len(vd["items"])
vd["note"] = (
    vd.get("note", "").rstrip()
    + " / 15:45 오늘의 겜이슈 첫 쇼츠 공개 업로드 — 니케 신년 대형 업데이트 '도로시: 갓데스'(52.07초, ZupCuTxOyoc) · "
    + "work/yt-gameissue-1229-1/shots-nikke-goddess-1229.mp4(25.69MB·1080×1920·30fps·-14.3 LUFS) · 경량본 shots-nikke-goddess-1229-mobile.mp4(5.56MB·720×1280) · "
    + "썸네일 thumb.jpg(1080×1920) · 설명란 1664자(핵심 정리 11줄·공식 출처 5건·AI 음성 고지·해시태그 10개 #Shorts 포함) · "
    + "카테고리 게임 · 아동용 아님 · AI 사용 고지 '예' · 유료 프로모션 아니요 · 비로그인 HTTP 200 확인 · "
    + "프로필(profile.png 800×800)·배너(banner.jpg 2560×1440) 적용(work/yt-gameissue-branding/studio-applied.png) · "
    + "정기 실행 🎮 오늘의 겜이슈 쇼츠 자동 업로드(매일 10:30, 첫 정기 회차 12-30 10:30) notes.md에 12-29 첫 회차 기록"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = str(int(s["value"]) + 1)

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>15건</b>", "오늘 <b>16건</b>")
new_lines = [
    "15:45 <b>오늘의 겜이슈 첫 쇼츠 공개 업로드</b> — <b>승리의 여신: 니케 신년 대형 업데이트 '도로시: 갓데스'</b>(52.07초 · ZupCuTxOyoc · 1080×1920 · 30fps · -14.3 LUFS · "
    "공식 프레스킷 PV 클립+공식 이미지 3종+자체 인포그래픽 2종 · 음성 ko-kr-storyteller-1 · AI 사용 고지 '예' · 카테고리 게임 · 아동용 아님 · 해시태그 10개 · 쿠팡·제휴 0건), "
    "오늘 <b>16건</b> 발행,",
    "<b>오늘의 겜이슈</b> 채널 프로필(profile.png)·배너(banner.jpg, '오늘의 겜이슈 · 인기 게임 · 신작 · 핵심 해설') 게시 적용 — 스크린샷 work/yt-gameissue-branding/studio-applied.png · "
    "첫 쇼츠 경량본 shots-nikke-goddess-1229-mobile.mp4(5.56MB) · 썸네일 thumb.jpg(1080×1920) · 설명란 1664자(공식 출처 5건·AI 음성 고지·#Shorts 포함 해시태그 10개)",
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
print("video items:", len(vd["items"]), "| bubble lines:", len(lines),
      "| 15건 left:", sum(l.count("오늘 <b>15건</b>") for l in lines), "| 16건:", sum(l.count("오늘 <b>16건</b>") for l in lines))
