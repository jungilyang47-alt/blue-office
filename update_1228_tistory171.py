# -*- coding: utf-8 -*-
"""12.28 14:45 오늘 이슈 171번째 승인글(2027년 풍수해·지진재해보험 제도 개선) 발행 반영: 오늘 발행 12→13건, 블로그 채널 0→1"""
import json, datetime

PATH = "data.json"
d = json.load(open(PATH, encoding="utf-8"))
URL = "https://ilyang4724.tistory.com/entry/2027%EB%85%84-%ED%92%8D%EC%88%98%ED%95%B4-%EC%A7%80%EC%A7%84%EC%9E%AC%ED%95%B4%EB%B3%B4%ED%97%98-%EB%8B%AC%EB%9D%BC%EC%A7%80%EB%8A%94-%EC%A0%90-%EC%A3%BC%ED%83%9D-%EB%B3%B4%ED%97%98%EA%B8%88-%EC%B5%9C%EB%8C%80-1%EC%96%B5-%EC%9B%90-%EB%8B%A8%EB%8F%85%EC%A3%BC%ED%83%9D-%EB%B6%80%EC%86%8D%EB%AC%BC-%EC%A0%84%ED%86%B5%EC%8B%9C%EC%9E%A5-%EC%A0%81%EC%B9%98%EB%AC%BC-%EC%98%A8%EC%8B%A4-%EC%9D%BC%EC%9B%90%ED%99%94-%EC%A0%95%EB%A6%AC"

d["date"] = "12.28"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}
nv = ch["naver"]

brief = (
    "171번째 승인글 — 2027년 풍수해·지진재해보험 제도 개선(행정안전부 12.28 보도자료·12.8 보도설명자료·6.29 보도자료, 풍수해·지진재해보험법) · "
    "주택 정액형 보장한도 25% 상향(80제곱미터 단독주택 8,000만→1억 원, 전파 100%·전반파 70%·반파 50%·소파 25%) · "
    "단독주택 부속물 특약(대문·담장) 신설·주택 정액형 온라인 비대면 다이렉트 가입 · "
    "전통시장 적치물 보장 특약·소상공인 목적물별 보장한도 자율 배분(상가 1억·공장 1억 5,000만 원, 재고자산 5,000만 원 별도) · "
    "온실 상품 판매 중단·농작물재해보험으로 일원화(2027.1.1, 정부 보험료 지원 중단) · 보험료 정부 지원 55~100%(80제곱미터 주택 정액형 총 36,900원·일반 16,600원·수급자 4,700원, 2026년 기준) · "
    "2026년 5월 말 가입률 주택 34.9%·온실 18.1%·소상공인 4.6% · 6,169자·표 3·FAQ 5·사진 6(위키미디어 CC)·태그 10 · 쿠팡·제휴 문구 없음"
)
new_item = {
    "account": "티스토리 오늘 이슈",
    "brief": brief,
    "time": "14:45",
    "url": URL,
}
nv["items"] = [new_item] + [it for it in nv.get("items", []) if it.get("url") != URL]
nv["badge"] = str(len(nv["items"]))
nv["note"] = (
    "12.28 — 14:45 오늘 이슈 171번째(라이프) 발행 — 2027년 풍수해·지진재해보험 제도 개선(행정안전부 12.28 보도자료, 12.8 보도설명자료, 6.29 보도자료, 풍수해·지진재해보험법·시행령, 운영 안내·지급 사례) · "
    "주택 정액형 보장한도 25% 상향(80제곱미터 단독주택 8,000만→1억 원) · 단독주택 부속물 특약(대문·담장) 신설·주택 정액형 온라인 비대면 다이렉트 가입 · "
    "전통시장 적치물 보장 특약·소상공인 목적물별 보장한도 자율 배분(상가 1억·공장 1억 5,000만 원) · 온실 상품 판매 중단·농작물재해보험으로 일원화(2027.1.1) · "
    "보험료 정부 지원 55~100%(80제곱미터 주택 정액형 총 36,900원·일반 16,600원·수급자 4,700원, 2026년 기준) · 2026년 5월 말 가입률 주택 34.9%·온실 18.1%·소상공인 4.6% · "
    "6,169자·표 3·FAQ 5·사진 6(위키미디어 CC, 발행 페이지 MD5 6/6 일치, 검토중 0)·태그 10 · 쿠팡 파트너스·대가성 문구 0건(12-26 지시) · "
    "애드센스 오늘 이슈 '주의 필요(가치가 별로 없는 콘텐츠)' 유지(12-22 23:34, 12-29부터 재검토 요청 가능), 오토 인사이드 '준비 중' 유지(12-06 19:57)"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = str(int(s["value"]) + 1)

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>12건</b>", "오늘 <b>13건</b>")
new_lines = [
    "14:45 <b>오늘 이슈 171번째 승인글</b> — <b>2027년 풍수해·지진재해보험 제도 개선</b>(행정안전부 12.28 보도자료) · "
    "주택 정액형 보장한도 25% 상향(80제곱미터 단독주택 8,000만→1억 원) · 단독주택 부속물 특약(대문·담장)·주택 정액형 온라인 가입 · "
    "전통시장 적치물 특약·소상공인 목적물별 한도 자율 배분(상가 1억·공장 1억 5,000만 원) · 온실 상품은 농작물재해보험으로 일원화 · "
    "보험료 55~100% 지원(2026년 5월 말 가입률 주택 34.9%) · 표 3·FAQ 5·사진 6장 · 쿠팡·제휴 문구 없음, 오늘 <b>13건</b> 발행,",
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
print("12건 left:", sum(l.count("오늘 <b>12건</b>") for l in lines), "| 13건:", sum(l.count("오늘 <b>13건</b>") for l in lines))
