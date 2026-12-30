# -*- coding: utf-8 -*-
"""12.30 오늘의 겜이슈 첫 롱폼(롤 2027 시즌 27.1 패치 D-7 총정리) 공개 업로드 반영:
5MB 이하 경량본(4.82MB·960×540·24fps)으로 업로드 성공 → 오늘 발행 15→16건, 유튜브·클립 채널 '발행 1'→'발행 2'.
사용법: python3 update_1230_yt_lol_longform.py [HH:MM]
"""
import json, datetime, shutil, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "data.json")
d = json.load(open(PATH, encoding="utf-8"))
URL = "https://www.youtube.com/watch?v=hg2kh4NMDw4"
TIME = sys.argv[1] if len(sys.argv) > 1 else "16:14"

shutil.copyfile(PATH, os.path.join(BASE, "data.json.bak_1230_yt_lol_longform"))

d["date"] = "12.30"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}
vd = ch["video"]

brief = (
    "12-30 첫 롱폼(일양님 즉시 요청 '롤롱폼 지금 하나 올려줘' · 20:00 정기 회차 대체) — '오늘의 겜이슈' 롱폼 공개 업로드: "
    "「챌린저도 아이언 IV? 롤 2027 시즌 27.1 패치 D-7 총정리 — 랭크 질주·도벽 귀환·타이탄의 화신·적중 아이템 개편」 · "
    "27.1 패치 2027-01-06(태평양 시간)·2026 랭크 시즌 3 종료 1/6 23:59 · 챕터 6개(랭크 질주·도벽/타이탄의 화신·적중 아이템 대개편·챔피언 선택/뉴 던/아수라장·실전 체크리스트) · "
    "4분 52.4초(292.42초) · 960×540 24fps H.264 77.2kbps 2-pass + AAC mono 48.5kbps · 4.82MB(4,820,709B) · -14.5 LUFS · "
    "라이엇 공식 챔피언 스킬 영상 22컷 + 자체 인포그래픽 카드 25컷(47컷) · 나레이션 ko-kr-storyteller-1 · "
    "제목 63자 · 설명 2,421자(공식 출처 7건·타임스탬프·AI 음성 고지·해시태그 10개) · 태그 14개 · 카테고리 게임 · 게임 제목 리그 오브 레전드 · "
    "아동용 아님 · AI 사용 고지 '예'(공개 페이지 AI 라벨) · 유료 프로모션 아니요 · 쿠팡·제휴 0건 · 자동 썸네일"
)
new_item = {"account": "유튜브 오늘의 겜이슈", "brief": brief, "time": TIME, "url": URL}
vd["items"] = [new_item] + [it for it in vd.get("items", []) if it.get("url") != URL]
vd["badge"] = "발행 %d" % len(vd["items"])
vd["note"] = (
    vd.get("note", "").rstrip()
    + " / " + TIME + " 오늘의 겜이슈 첫 롱폼(롤 2027 시즌 27.1 패치 D-7 총정리) 공개 업로드 — hg2kh4NMDw4(https://youtu.be/hg2kh4NMDw4) · "
    + "5MB 이하 초경량본 lol-271-preseason-longform-5mb.mp4(4.82MB·960×540·24fps·292.42초·-14.5 LUFS)로 직전 9.47MB 실패 후 업로드 성공(15:59→16:01 100%→16:14 게시) · "
    + "설명 2,421자 38줄 SHA-256 일치·태그 14개(115/500)·게임 제목 리그 오브 레전드 · 아동용 아님 · AI 사용 '예' · 유료 프로모션 아니요 · "
    + "맞춤 썸네일은 전화번호 인증 전이라 자동 썸네일 · 비로그인 HTTP 200 · oEmbed 200(오늘의 겜이슈/@todaygameissue) · "
    + "스크린샷 work/yt-gameissue-lol-1230/yt-lol-published.png·studio-lol-videos-list.png·studio-lol-published-dialog.png"
)

old_total = None
for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        old_total = int(s["value"])
        s["value"] = str(old_total + 1)
new_total = old_total + 1

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>%d건</b>" % old_total, "오늘 <b>%d건</b>" % new_total)
new_line = (
    TIME + " <b>오늘의 겜이슈 첫 롱폼 공개 업로드</b> — <b>「챌린저도 아이언 IV? 롤 2027 시즌 27.1 패치 D-7 총정리」</b>"
    "(27.1 패치 1/6 태평양 시간 · 랭크 질주·도벽 귀환·타이탄의 화신·적중 아이템 개편 · 47컷 6챕터 · 4분 52.4초 · 960×540 24fps · "
    "5MB 이하 경량본 4.82MB · -14.5 LUFS · ko-kr-storyteller-1 · AI 사용 고지 '예' · 카테고리 게임·게임 제목 리그 오브 레전드 · 태그 14개 · 쿠팡·제휴 0건 · hg2kh4NMDw4), "
    "오늘 <b>%d건</b> 발행," % new_total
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
print("old_total", old_total, "-> new_total", new_total, "| video items:", len(vd["items"]), [it["url"] for it in vd["items"]])
print("bubble lines:", len(lines), "| old count left:", sum(l.count("오늘 <b>%d건</b>" % old_total) for l in lines),
      "| new count:", sum(l.count("오늘 <b>%d건</b>" % new_total) for l in lines))
