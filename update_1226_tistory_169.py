# -*- coding: utf-8 -*-
"""12.26 14:27 오늘 이슈 169번째 승인글(개인투자용 국채 2027년 1월 발행계획) 발행 반영: 오늘 발행 14→15건, 블로그 채널 2→3"""
import json, datetime

PATH = "data.json"
d = json.load(open(PATH, encoding="utf-8"))

URL = "https://ilyang4724.tistory.com/entry/%EA%B0%9C%EC%9D%B8%ED%88%AC%EC%9E%90%EC%9A%A9-%EA%B5%AD%EC%B1%84-2027%EB%85%84-1%EC%9B%94-2800%EC%96%B5-%EC%9B%90-%EB%B0%9C%ED%96%89-1%EC%9B%94-11%EC%9D%BC-%EC%B2%AD%EC%95%BD-%EC%8B%9C%EC%9E%91-%EA%B8%88%EB%A6%AC-%EC%88%98%EC%9D%B5%EB%A5%A0-%EC%84%B8%EA%B8%88-%ED%95%9C%EB%8F%84-%EC%A0%95%EB%A6%AC"

d["date"] = "12.26"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}
nv = ch["naver"]

new_item = {
    "account": "티스토리 오늘 이슈",
    "brief": (
        "169번째 승인글 — 개인투자용 국채 2027년 1월 발행계획(재경부 12.24 보도자료) · 연간 3조 원+α, 1월 2,800억 원 · "
        "3년물 이표채 30억·복리채 70억·5년물 500억·10년물 1,800억·20년물 400억 · 표면 3.700~3.870% + 가산 0.4~1.08%p · "
        "만기 세전 수익률 11.1~162.8%(연평균 3.7~8.1%) · 청약 1.11~15 · 전용계좌(미래에셋증권) 연 2억·퇴직연금계좌(9개 기관) 10·20년물 한도 없음 · "
        "기준금액 300만 원 일괄 배정 · 5~20년물 15.4% 분리과세(매입액 2억 원까지) · 중도환매 1.11~15(표면금리 단리, 한도 14,666억 원, 상환 1.20) · "
        "6,216자·표 3·FAQ 5·사진 6(위키미디어 CC)·태그 10 · 쿠팡·제휴 문구 없음"
    ),
    "time": "14:27",
    "url": URL,
}
nv["items"] = [new_item] + [it for it in nv["items"] if it.get("url") != URL]
nv["badge"] = "3"
nv["note"] = (
    nv["note"] + " · 14:27 오늘 이슈 169번째(경제) 발행 — 개인투자용 국채 2027년 1월 발행계획(재경부 12.24) · 1월 2,800억 원(3년물 이표채·복리채·5년물·10년물·20년물) · "
    "청약 1.11~15, 5~20년물 15.4% 분리과세, 중도환매 1.11~15(한도 14,666억 원) · 쿠팡 파트너스·대가성 문구 0건(12-26 지시) · 사진 6장 위키미디어 공용 CC(발행 페이지 MD5 6/6 일치, 검토중 0) · "
    "애드센스 오늘 이슈 '주의 필요(가치가 별로 없는 콘텐츠)' 유지(12-22 23:34, 12-29부터 재검토 요청 가능), 오토 인사이드 '준비 중' 유지(12-06 19:57)"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "15"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>14건</b>", "오늘 <b>15건</b>")
new_lines = [
    "14:27 <b>오늘 이슈 169번째 승인글</b> — <b>개인투자용 국채 2027년 1월 2,800억 원 발행 · 청약 1월 11~15일</b> · 재경부 12.24 보도자료 · "
    "3년물 이표채 30억·복리채 70억·5년물 500억·10년물 1,800억·20년물 400억 · 만기 세전 수익률 11.1~162.8% · 전용계좌 연 2억·퇴직연금계좌 10·20년물 · "
    "5~20년물 15.4% 분리과세 · 중도환매 1.11~15(한도 14,666억 원) · 표 3·FAQ 5·사진 6장 · 쿠팡·제휴 문구 없음, 오늘 <b>15건</b> 발행,",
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
