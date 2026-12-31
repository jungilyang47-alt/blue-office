# -*- coding: utf-8 -*-
"""12.31 14:33 오토 인사이드 32번째 승인글(커넥티드자동차 해킹·백도어 대응 자동차관리법 개정안, 자율주행) 발행 반영: 오늘 발행 15→16건, 블로그 채널 1→2"""
import json, datetime, urllib.parse

PATH = "data.json"
d = json.load(open(PATH, encoding="utf-8"))
SLUG = "커넥티드자동차-해킹-백도어-대응-자동차관리법-개정안-CSMS-매년-사후심사-소프트웨어-조작-10년-이하-징역-정리"
URL = "https://ilyang-auto.tistory.com/entry/" + urllib.parse.quote(SLUG)

d["date"] = "12.31"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}
nv = ch["naver"]

brief = (
    "오토 인사이드 32번째 승인글(자율주행, entryId 33) — 커넥티드자동차 해킹·백도어 대응 자동차관리법 개정안(국토교통부 보도참고자료 2026-12-30, 조인철 의원 대표발의 2건) · "
    "① CSMS 인증(3년 유효) 후 1년마다 사후심사 의무화·미통과 시 인증 취소 ② 사이버 공격 사고 24시간 내 신고 + 원인 분석·피해 확산 방지·복구·재발 방지, "
    "매출액 3% 이하 과징금·임직원 징계·해임 요구 ③ 정부 백도어 사전 점검·시정명령 권한 ④ 소프트웨어 임의조작 10년 이하 징역·1억 원 이하 벌금, 원상복구·운행정지·등록 말소 · "
    "현행 제도(법률 제20298호, 2025.8.14 시행·2027.8.14 대상 확대, 시행규칙 제40조의26·고시 제2025-637호)와 비교 · "
    "6,286자·표 3·FAQ 5·사진 6(위키미디어 CC, 발행 페이지 MD5 6/6 일치, 검토중 0)·태그 10 · 쿠팡·제휴·홍보 링크 0건(12-26 지시)"
)
new_item = {
    "account": "티스토리 오토 인사이드",
    "brief": brief,
    "time": "14:33",
    "url": URL,
}
nv["items"] = [new_item] + [it for it in nv.get("items", []) if it.get("url") != URL]
nv["badge"] = str(len(nv["items"]))
nv["note"] = (
    "12.31 — 14:33 오토 인사이드 32번째(자율주행, entryId 33) 발행 — 커넥티드자동차 해킹·백도어 대응 자동차관리법 개정안 "
    "(국토교통부 12.30 보도참고자료, 조인철 의원 대표발의 2건) · CSMS 인증 3년 유효 후 매년 사후심사 의무화·미통과 시 인증 취소 · "
    "사고 24시간 내 신고·원인 분석·확산 방지·복구·재발 방지, 매출액 3% 이하 과징금 · 백도어 사전 점검·시정명령 · "
    "소프트웨어 임의조작 10년 이하 징역·1억 원 이하 벌금, 원상복구·운행정지·등록 말소 · 2026년 12월 30일 국감 후속(2025.8.14 시행, 2027.8.14 대상 확대) · "
    "6,286자·표 3·FAQ 5·사진 6(위키미디어 CC, 발행 페이지 MD5 6/6 일치, 검토중 0)·태그 10 · 쿠팡 파트너스·대가성 문구 0건(12-26 지시) · "
    "오늘 14:19 오늘 이슈 174번째(2027년 기준 중위소득·기초생활보장 급여 선정기준, 라이프)도 발행 · "
    "애드센스 두 블로그 모두 '준비 중' 유지(오늘 이슈 12-30 08:57 리뷰 요청됨, 오토 인사이드 12-06 19:57)"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = str(int(s["value"]) + 1)

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>15건</b>", "오늘 <b>16건</b>")
new_lines = [
    "14:33 <b>오토 인사이드 32번째 승인글(자율주행)</b> — <b>커넥티드자동차 해킹·백도어 대응 자동차관리법 개정안</b>(국토교통부 12.30 보도참고자료, 조인철 의원 대표발의 2건) · "
    "CSMS 인증 후 <b>매년 사후심사 의무화</b>·미통과 시 인증 취소 · 사고 <b>24시간 내 신고</b>·원인 분석·복구·재발 방지, <b>매출액 3% 과징금</b> · "
    "정부 <b>백도어 사전 점검·시정명령</b> 권한 · 소프트웨어 임의조작 <b>10년 이하 징역·1억 원 이하 벌금</b>, 원상복구·운행정지·등록 말소 · "
    "2027.8.14 대상 확대(현행 2025.8.14 시행) · 6,286자·표 3·FAQ 5·사진 6장(검토중 0)·쿠팡·제휴 문구 없음, 오늘 <b>16건</b> 발행,",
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
print("naver items:", len(nv["items"]), "| bubble lines:", len(lines))
print("15건 left:", sum(l.count("오늘 <b>15건</b>") for l in lines), "| 16건:", sum(l.count("오늘 <b>16건</b>") for l in lines))
