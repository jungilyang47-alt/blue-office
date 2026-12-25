# -*- coding: utf-8 -*-
"""12.26 04:23 오토 인사이드 26번째 승인글(자율주행 AI 실증 및 상용화 로드맵·택시 노사 상생협약) 발행 반영:
오늘 발행 1→2건, 블로그 채널 1→2"""
import json, datetime

PATH = "data.json"
d = json.load(open(PATH, encoding="utf-8"))

URL = "https://ilyang-auto.tistory.com/26"

d["date"] = "12.26"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

nv = ch["naver"]
new_item = {
    "account": "티스토리 오토 인사이드",
    "brief": ("26번째 승인글 — 국토교통부 12.17 보도자료·「자율주행 AI 실증 및 상용화 로드맵」(2026.12)·업무협약서 · 광주에서 택시 노사 등 14개 기관 상생협약 · "
              "3S 전략(광주 1,000대 + 4~5개 도시 2,000대, 국비 8,147억 원) · 2027년 무인화·2028년 로보택시 전환·2029년까지 5억 km · "
              "12.29 공모 설명회→2027.1 공고→3월 선정 · 임시운행허가 207일→76일 · 6,290자·표 3·FAQ 5·사진 6(위키미디어 CC)·태그 10 · 상품 블록 신일 2단 석영관히터(75,600→18,900원)"),
    "time": "04:23",
    "url": URL,
}
nv["items"] = [new_item] + [it for it in nv["items"] if it.get("url") != URL]
nv["badge"] = "2"
nv["note"] = (
    "12.26 — 04:11 오늘 이슈 168번째(경제, 12-25 14:00 회차 이월) · 04:23 오토 인사이드 26번째(자율주행, 12-25 14:00 회차 이월) 발행 · "
    "오토 인사이드 주제는 국토부 12.17 「자율주행 AI 실증 및 상용화 로드맵」·택시 노사 상생협약(자율주행차 3천대, 2027년 무인화, 2028년 로보택시 전환) · "
    "사진 6장 위키미디어 공용 CC(발행 페이지 MD5 6/6 일치, 검토중 0) · 쿠팡 상품 블록 신일 2단 석영관히터(75,600→18,900원, 단축 링크 link.coupang.com/a/jMi51tI3Zk) · "
    "애드센스 오늘 이슈 '주의 필요(가치가 별로 없는 콘텐츠)' 유지(12-22 23:34, 12-29부터 재검토 요청 가능), 오토 인사이드 '준비 중' 유지(12-06 19:57)"
)

# ---- summary ----
for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "2"

# ---- bubble ----
old_line = next((l for l in d["bubble"]["lines"] if "오늘 이슈 168번째" in l), "")
ref_line = next((l for l in d["bubble"]["lines"] if l.startswith("참고 —")), "")
auto_line = (
    "04:23 <b>오토 인사이드 26번째 승인글</b> — <b>자율주행차 3천대·택시 노사 상생협약·2027년 무인화·2028년 로보택시 전환</b> · "
    "국토부 12.17 보도자료·「자율주행 AI 실증 및 상용화 로드맵」 · 14개 기관 협약(국토부·전남광주·광주경찰청·교통안전공단·현대차·A2Z·라이드플럭스·삼성화재·택시 노사) · "
    "광주 1,000대 + 4~5개 도시 2,000대(국비 8,147억 원) · 2029년까지 5억 km · 표 3·FAQ 5·사진 6장 · 상품 블록 신일 2단 석영관히터(75,600→18,900원), 오늘 <b>2건</b> 발행"
)
lines = []
if old_line:
    lines.append(old_line.replace("오늘 <b>1건</b> 발행", "오늘 <b>1건</b> 발행(04:11)"))
lines.append(auto_line)
if ref_line:
    lines.append(ref_line)
d["bubble"]["lines"] = lines

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]})
print("bubble lines:", len(d["bubble"]["lines"]), "| naver items:", len(nv["items"]))
