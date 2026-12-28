# -*- coding: utf-8 -*-
"""12.27 15:08 오토 인사이드 28번째 승인글(테슬라 FSD 중국산 국내 도입 특례) 발행 반영: 오늘 발행 13→14건, 블로그 채널 1→2"""
import json, datetime

PATH = "data.json"
d = json.load(open(PATH, encoding="utf-8"))
URL = "https://ilyang-auto.tistory.com/28"

d["date"] = "12.27"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}
nv = ch["naver"]

new_item = {
    "account": "티스토리 오토 인사이드",
    "brief": (
        "28번째 승인글 — 테슬라 FSD 중국산 국내 도입 특례(국토교통부 12.16 보도설명자료·11.20 보도참고자료) · "
        "10.22 특례 신청(기술설명서 2장·네덜란드 승인서 표지 3장)→11.20 보완 요구→12.7 보완 서류(약 200쪽)→12.18 첫 기술검토 회의 · "
        "자동차규칙 제114조의2·별표 6의2(운전자가 방향지시등을 수동 조작한 뒤 차로 변경 시작) · 한미 FTA로 미국산은 FSD 사용, 중국산 모델 3·Y 183,407대(76.7%)는 특례 필요 · "
        "EU 12.15 TCMV TAD 승인안 가결(RDW 4.10 형식승인, 18개월 검증·3,000시간·180만 km·1,000회 시험, 기능 조정 4가지) · "
        "UN R171 DCAS 02 시리즈 12.27 발효 예정 · 자동차관리법 개정안(2220196) 소위 계류 · 6,259자·표 3·FAQ 5·사진 6(위키미디어 CC)·태그 10 · 쿠팡·제휴 문구 없음"
    ),
    "time": "15:08",
    "url": URL,
}
nv["items"] = [new_item] + [it for it in nv["items"] if it.get("url") != URL]
nv["badge"] = str(len(nv["items"]))
nv["note"] = (
    nv["note"] + " · 15:08 오토 인사이드 28번째(테슬라) 발행 — 테슬라 FSD 중국산 국내 도입 특례(국토교통부 12.16 보도설명자료·11.20 보도참고자료) · "
    "10.22 특례 신청→11.20 보완 요구→12.7 보완 서류(약 200쪽)→12.18 첫 기술검토 회의 · 자동차규칙 제114조의2·별표 6의2, 중국산 모델 3·Y 183,407대(76.7%) · "
    "EU 12.15 TAD 승인안 가결(기능 조정 4가지: 130km/h 초과 핸즈온·초과 설정 폭 50→10%·경고 시점·차로 변경 제한) · UN R171 DCAS 02 시리즈 12.27 발효 예정 · 자동차관리법 개정안 2220196 계류 · "
    "쿠팡 파트너스·대가성 문구 0건(12-26 지시) · 사진 6장 위키미디어 공용 CC(발행 페이지 MD5 6/6 일치, 검토중 0 — 2번 사진 정부세종청사 6동 검토중으로 정부세종청사 중앙동(CC0)으로 교체 후 정상) · "
    "애드센스 오토 인사이드 '준비 중' 유지(12-06 19:57)"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = str(int(s["value"]) + 1)

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>13건</b>", "오늘 <b>14건</b>")
new_lines = [
    "15:08 <b>오토 인사이드 28번째 승인글</b> — <b>테슬라 FSD 중국산 국내 도입 특례 · 12월 7일 보완서류 제출 · EU TAD 승인</b> · 국토교통부 12.16 보도설명자료·11.20 보도참고자료 · "
    "10.22 특례 신청→11.20 보완 요구→12.7 보완 서류(약 200쪽) · 12.18 첫 기술검토 회의 · EU TCMV 12.15 TAD 승인안 가결(18개월 검증·기능 조정 4가지) · UN R171 DCAS 02 시리즈 12.27 발효 예정 · "
    "자동차관리법 개정안(2220196) 계류 · 중국산 모델 3·Y 183,407대(76.7%) · 표 3·FAQ 5·사진 6장 · 쿠팡·제휴 문구 없음, 오늘 <b>14건</b> 발행,",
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
print("13건 left in bubble:", sum(l.count("오늘 <b>13건</b>") for l in lines), "| 14건:", sum(l.count("오늘 <b>14건</b>") for l in lines))
