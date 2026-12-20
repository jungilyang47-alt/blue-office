# -*- coding: utf-8 -*-
"""12.20 14:28 오토 인사이드 21번째 승인글 발행 반영: 오늘 발행 15→16건, 블로그 채널 1→2"""
import json, urllib.parse

PATH = "data.json"
d = json.load(open(PATH, encoding="utf-8"))

SLUG = "제네시스-G80-하이브리드-출시-6880만-원-세제혜택-6780만-원-18인치-2WD-조건과-1회-주유-1029km"
URL = "https://ilyang-auto.tistory.com/entry/" + urllib.parse.quote(SLUG)

d["updated"] = "2026-12-20T14:29:00+09:00"

lines = d["bubble"]["lines"]
if not lines[-1].rstrip().endswith(","):
    lines[-1] = lines[-1].rstrip() + ","
lines.append(
    "14:28 <b>오토 인사이드 21번째 승인글</b> — <b>제네시스 G80 하이브리드 출시</b>(12.17) · "
    "2.5 터보 하이브리드 352마력·18인치 2WD 복합 14.1km/L·1회 주유 1,029km · "
    "6,880만 원(세제혜택 후 6,780만 원, 18인치 2WD·빌트인 캠 미적용만) · "
    "표 3·FAQ 5·사진 6장 · 상품 블록은 타이탄워크 방한마스크(42,900→18,900원), 오늘 <b>16건</b> 발행"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        assert s["value"] == "15", s["value"]
        s["value"] = "16"

for c in d["channels"]:
    if c["id"] == "naver":
        assert c["badge"] == "1", c["badge"]
        c["badge"] = "2"
        c["items"] = list(c["items"]) + [{
            "account": "티스토리 오토 인사이드",
            "brief": "21번째 승인글 — 제네시스 G80 하이브리드 출시(12.17) · 2.5 터보 하이브리드 352마력·18인치 2WD 복합 14.1km/L(1회 주유 1,029km) · 6,880만 원(세제혜택 후 6,780만 원) · 세제혜택은 12.18 고시 별표 5 등재 18인치 2WD·빌트인 캠 미적용만 · 6,275자·표 3·FAQ 5·사진 6(위키미디어 CC)·태그 10 · 쿠팡 상품 블록 1",
            "time": "14:28",
            "url": URL,
        }]
        c["note"] = ("12.20 — 14:18 오늘 이슈 163번째(라이프) 발행 · 복지급여 신청주의 개선 6법(2027.1.21 시행) · "
                     "14:28 오토 인사이드 21번째(신차 정보) 발행 · 제네시스 G80 하이브리드 출시(12.17), 6,880만 원(세제혜택 후 6,780만 원), 18인치 2WD 14.1km/L · "
                     "쿠팡 상품은 오늘 이슈 NICESUN 대용량 스마트 가습기 8L(정가 269,900원→78% 56,900원), 오토 인사이드 타이탄워크 방한마스크(정가 42,900원→56% 18,900원) · "
                     "애드센스 두 곳 모두 준비 중(12.6 업데이트)")

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("updated", d["updated"], "| 오늘 발행", [s["value"] for s in d["summary"] if s["label"] == "오늘 발행"], "| naver badge", [c["badge"] for c in d["channels"] if c["id"]=="naver"])
print("URL", URL)
