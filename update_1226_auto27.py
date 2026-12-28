# -*- coding: utf-8 -*-
"""12.26 14:39 오토 인사이드 27번째 승인글(교차로 우회전 일시정지 집중단속) 발행 반영: 오늘 발행 15→16건, 블로그 채널 3→4"""
import json, datetime

PATH = "data.json"
d = json.load(open(PATH, encoding="utf-8"))

URL = "https://ilyang-auto.tistory.com/27"

d["date"] = "12.26"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}
nv = ch["naver"]

new_item = {
    "account": "티스토리 오토 인사이드",
    "brief": (
        "27번째 승인글 — 교차로 우회전 일시정지 집중단속(경찰청 12.21 보도자료) · 12.21~2027.3.20 3개월 · "
        "도로교통법 제5조·제25조·제27조(제7항 어린이보호구역 신호기 없는 횡단보도 일시정지) · 적색 신호면 정지선·횡단보도·교차로 직전 정지 후 우회전(위반 승용 범칙금 6만 원·벌점 15점) · "
        "우회전 후 횡단보도 보행자 보호 불이행 6만 원·10점 · 어린이보호구역 08~20시 2배(12만 원·30점/20점, 제27조 제7항은 가중 제외) · "
        "TAAS 2025년 보호구역 어린이 사고 927건(사망 1명) · 고원식·노란색 횡단보도·방호울타리 · 6,271자·표 3·FAQ 5·사진 6(위키미디어 CC)·태그 10 · 쿠팡·제휴 문구 없음"
    ),
    "time": "14:39",
    "url": URL,
}
nv["items"] = [new_item] + [it for it in nv["items"] if it.get("url") != URL]
nv["badge"] = "4"
nv["note"] = (
    nv["note"] + " · 14:39 오토 인사이드 27번째(자동차 법규) 발행 — 교차로 우회전 일시정지 집중단속(경찰청 12.21 보도자료, 12.21~2027.3.20) · "
    "도로교통법 제5조·제25조·제27조(제7항), 시행규칙 별표 2(적색 신호 정지 후 우회전·우회전 삼색등) · 일반 승용 범칙금 6만 원·벌점 15점/10점, 어린이보호구역 08~20시 12만 원·30점/20점 · "
    "TAAS 2025년 보호구역 어린이 교통사고 927건(사망 1명) · 고원식·노란색 횡단보도·방호울타리·무인단속 장비 개발 검토 · 쿠팡 파트너스·대가성 문구 0건(12-26 지시) · "
    "사진 6장 위키미디어 공용 CC(발행 페이지 MD5 6/6 일치, 검토중 0) · 애드센스 오토 인사이드 '준비 중' 유지(12-06 19:57)"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = str(int(s["value"]) + 1)

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>15건</b>", "오늘 <b>16건</b>")
new_lines = [
    "14:39 <b>오토 인사이드 27번째 승인글</b> — <b>교차로 우회전 일시정지 집중단속 · 12월 21일부터 3개월</b> · 경찰청 12.21 보도자료 · "
    "도로교통법 제5조·제25조·제27조(제7항) · 적색 신호면 정지선·횡단보도·교차로 직전 정지 후 우회전 · 승용 범칙금 6만 원·벌점 15점/10점, 어린이보호구역 08~20시 12만 원·30점/20점 · "
    "TAAS 2025년 보호구역 어린이 사고 927건(사망 1명) · 고원식·노란색 횡단보도·방호울타리 · 표 3·FAQ 5·사진 6장 · 쿠팡·제휴 문구 없음, 오늘 <b>16건</b> 발행,",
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
print("naver items:", len(nv["items"]), "| bubble lines:", len(d["bubble"]["lines"]))
