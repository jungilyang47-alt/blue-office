# -*- coding: utf-8 -*-
"""12.20 14:18 오늘 이슈 163번째 승인글 발행 반영: 오늘 발행 14→15건, 블로그 채널 0→1"""
import json

PATH = "data.json"
d = json.load(open(PATH, encoding="utf-8"))

URL = "https://ilyang4724.tistory.com/entry/%EB%B3%B5%EC%A7%80%EA%B8%89%EC%97%AC-%EC%8B%A0%EC%B2%AD%EC%A3%BC%EC%9D%98-%EA%B0%9C%EC%84%A0-6%EB%B2%95-2027%EB%85%84-1%EC%9B%94-21%EC%9D%BC-%EC%8B%9C%ED%96%89-%EC%95%84%EB%8F%99%EC%88%98%EB%8B%B9-%EB%B6%80%EB%AA%A8%EA%B8%89%EC%97%AC-%EC%8B%A0%EC%B2%AD-%EC%97%86%EC%9D%B4-%EC%A7%80%EA%B8%89-%EA%B8%B0%EC%B4%88%EC%97%B0%EA%B8%88-%EC%8B%A0%EC%B2%AD-%EA%B0%84%EC%A3%BC-%EC%A0%95%EB%A6%AC"

d["updated"] = "2026-12-20T14:20:00+09:00"

# bubble: 마지막 줄에 쉼표를 붙이고 새 줄 추가
lines = d["bubble"]["lines"]
if not lines[-1].rstrip().endswith(","):
    lines[-1] = lines[-1].rstrip() + ","
lines.append(
    "14:18 <b>오늘 이슈 163번째 승인글</b> — <b>복지급여 신청주의 개선 6법</b>(2027.1.21 시행) · "
    "아동수당·부모급여·첫만남이용권 신청 없이 지급 · 기초연금·장애인연금 신청 간주 · 위기가구 직권신청 · "
    "표 3·FAQ 5·사진 6장 · 상품 블록은 NICESUN 스마트 가습기 8L(269,900→56,900원), 오늘 <b>15건</b> 발행"
)

# summary 오늘 발행 14 → 15
for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        assert s["value"] == "14", s["value"]
        s["value"] = "15"

# naver 채널 (블로그 · WP · 티스토리)
for c in d["channels"]:
    if c["id"] == "naver":
        c["badge"] = "1"
        c["items"] = [{
            "account": "티스토리 오늘 이슈",
            "brief": "163번째 승인글 — 복지급여 신청주의 개선 6법(2027.1.21 시행) · 아동수당·부모급여·첫만남이용권 신청 없이 지급 · 기초연금·장애인연금 신청 간주 · 위기가구 직권신청 · 6,228자·표 3·FAQ 5·사진 6(위키미디어 CC)·태그 10 · 쿠팡 상품 블록 1",
            "time": "14:18",
            "url": URL,
        }]
        c["note"] = ("12.20 — 14:18 오늘 이슈 163번째(라이프) 발행 · 복지급여 신청주의 개선 6법(2027.1.21 시행) · "
                     "쿠팡 상품은 NICESUN 대용량 스마트 가습기 8L(정가 269,900원→78% 56,900원) · "
                     "애드센스 두 곳 모두 준비 중(12.6 업데이트)")

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("updated", d["updated"], "| 오늘 발행", [s["value"] for s in d["summary"] if s["label"] == "오늘 발행"])
