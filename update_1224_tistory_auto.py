# -*- coding: utf-8 -*-
"""12.24 14:56 오토 인사이드 25번째 승인글 발행 반영: 오늘 발행 5→6건, 블로그 채널 1→2"""
import json, datetime

PATH = "data.json"
d = json.load(open(PATH, encoding="utf-8"))
URL = "https://ilyang-auto.tistory.com/25"

d["date"] = "12.24"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

nv = ch["naver"]
nv["items"].append({
    "account": "티스토리 오토 인사이드",
    "brief": ("25번째 승인글 — KGM 렉스턴 PHEV 사전계약 개시(12.23 쇼케이스) · R5 4,390만 원·R7 4,690만 원 · 전기 141km·총 1,191km·15분 급속 충전(97kW) · "
              "신차 정보 · 6,264자·표 3·FAQ 5·사진 6(위키미디어 CC)·태그 10 · 상품 블록 코멧 순백 화장지(39,900→20,770원)"),
    "time": "14:56",
    "url": URL,
})
nv["badge"] = "2"
nv["note"] = nv["note"] + (
    " · 14:56 오토 인사이드 25번째(신차 정보) 발행 · KGM 렉스턴 PHEV 사전계약 개시(R5 4,390만 원·R7 4,690만 원·전기 141km·총 1,191km·15분 급속 충전·"
    "KGM 첫 PHEV, 2027년 1월 출시) · 애드센스 오토 인사이드 '준비 중' 유지(12-06 19:57), 오늘 이슈 '주의 필요' 유지 · 카카오 로그인 DKAPTCHA는 일양님이 직접 해결"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "6"

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>5건</b>", "오늘 <b>6건</b>")
new_line = ("14:56 <b>오토 인사이드 25번째 승인글</b> — <b>KGM 렉스턴 PHEV 사전계약 개시</b> · R5 4,390만 원·R7 4,690만 원 · "
            "전기만 141km·총 1,191km·15분 급속 충전(97kW) · 1.5 터보+DHT·32.4kWh LFP · 표 3·FAQ 5·사진 6장 · "
            "상품 블록은 코멧 순백 3겹 화장지(39,900→20,770원), 오늘 <b>6건</b> 발행,")
if lines and lines[-1].startswith("참고"):
    lines.insert(len(lines) - 1, new_line)
else:
    lines.append(new_line)

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]}, "| naver items", len(nv["items"]))
print("bubble:", len(lines))
