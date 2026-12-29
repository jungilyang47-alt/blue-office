# -*- coding: utf-8 -*-
"""12.29 14:47 오토 인사이드 30번째 승인글(2027년 자동차보험 8주룰·향후치료비·보험약관 개선) 발행 반영: 오늘 발행 14→15건, 블로그 채널 1→2"""
import json, datetime

PATH = "data.json"
d = json.load(open(PATH, encoding="utf-8"))
URL = "https://ilyang-auto.tistory.com/30"

d["date"] = "12.29"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}
nv = ch["naver"]

brief = (
    "30번째 승인글 — 2027년 자동차보험 8주룰·향후치료비·보험약관 개선(금융감독원 9.2·12.7 보도자료, 자동차손해배상 보장법 시행령 대통령령 제36572호, 손해보험협회 공시) · "
    "2026.9.10 시행 8주룰: 경상환자(상해 12~14급) 8주 초과 치료 시 자배원 장기치료 검토(4주 진단서·7주 서류·7일 통지·7일 이의·14일 심의, 검토 비용 보험사 부담) · "
    "8주룰 석 달(12-14까지): 접수 2만 1,118건, 결과 1만 9,134건 — 전부 승인 17.5%·일부 19.5%·불승인 62.8%(의과 8.5% vs 한의과 26.2%) · "
    "향후치료비는 1~11급 중상환자만, 경상환자는 실제 치료비(2026.10.25 이후 보험기간 개시 계약부터) · "
    "12.7 보험약관 개선: 스마트워치 소지품 보상, 대물 견인비 가까운 정비공장, 교통사고처리지원금 법원 합의서·소멸시효, MRA 명시, 맞춤형 약관 1,611면→190면(2027년 1~3분기) · "
    "2027년 보험료 평균 1% 인하 논의(미확정, 공시 없음), 12-28 정비공임 3.4%·도장재료대 17% 인상 의결, DB손보 주행거리·현대해상 안전운전 할인특약 조정 · "
    "6,292자·표 3·FAQ 5·사진 6(위키미디어 CC, MD5 6/6 일치, 검토중 0)·태그 10 · 쿠팡·제휴 문구 0건(12-26 지시)"
)
new_item = {
    "account": "티스토리 오토 인사이드",
    "brief": brief,
    "time": "14:47",
    "url": URL,
}
nv["items"] = [new_item] + [it for it in nv.get("items", []) if it.get("url") != URL]
nv["badge"] = str(len(nv["items"]))
nv["note"] = (
    nv.get("note", "").rstrip()
    + " / 14:47 오토 인사이드 30번째(자동차 법규) 발행 — 2027년 자동차보험(금융감독원 9.2·12.7 보도자료, 자동차손해배상 보장법 시행령, 손해보험협회 공시) · "
    + "8주룰(2026.9.10 시행)·향후치료비 기준(2026.10.25 개시 계약)·12.7 약관 개선(스마트워치·견인비·교통사고처리지원금·맞춤형 약관)·2027년 보험료 1% 인하 논의·정비공임 3.4% 인상 · "
    + "6,292자·표 3·FAQ 5·사진 6(위키미디어 CC, 발행 페이지 MD5 6/6 일치, 검토중 0)·태그 10 · 쿠팡·제휴 문구 0건 · "
    + "애드센스 오늘 이슈 '주의 필요(가치가 별로 없는 콘텐츠)' 유지(12-22 23:34, 재검토 요청 버튼 없음·누르지 않음), 오토 인사이드 '준비 중' 유지(12-06 19:57)"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = str(int(s["value"]) + 1)

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>14건</b>", "오늘 <b>15건</b>")
new_lines = [
    "14:47 <b>오토 인사이드 30번째 승인글</b> — <b>2027년 자동차보험 8주룰·향후치료비·보험약관 개선</b>(금융감독원 9.2·12.7 보도자료) · "
    "8주룰(2026.9.10 시행) 경상환자 8주 초과 치료 자배원 검토(4주·7주·7일·14일) · 석 달 접수 2만 1,118건, 전부 승인 17.5%(한의과 26.2% vs 의과 8.5%) · "
    "향후치료비는 중상환자만(10.25 개시 계약부터) · 스마트워치 소지품 보상·대물 견인비 가까운 정비공장·교통사고처리지원금 법원 합의서(2027년 2분기 목표) · "
    "2027년 보험료 1% 인하 논의(미확정), 정비공임 3.4%·도장재료대 17% 인상 · 표 3·FAQ 5·사진 6장 · 쿠팡·제휴 문구 없음, 오늘 <b>15건</b> 발행,",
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
print("14건 left:", sum(l.count("오늘 <b>14건</b>") for l in lines), "| 15건:", sum(l.count("오늘 <b>15건</b>") for l in lines))
