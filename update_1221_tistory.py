# -*- coding: utf-8 -*-
"""12.21 14:22 오늘 이슈 164번째 승인글 발행 반영: 오늘 발행 12→13건, 블로그 채널 0→1"""
import json

PATH = "data.json"
d = json.load(open(PATH, encoding="utf-8"))

URL = "https://ilyang4724.tistory.com/entry/2027%EB%85%84-1%EC%9B%94%EB%B6%80%ED%84%B0-%EC%A0%80%EC%B6%95%EC%9D%80%ED%96%89-%EC%B9%B4%EB%93%9C-%EC%BA%90%ED%94%BC%ED%83%88%EC%82%AC-95%EA%B3%B3-%EB%8C%80%EC%B6%9C-%EA%B1%B0%EC%A0%88-%EC%B1%84%EB%AC%B4%EC%A1%B0%EC%A0%95-%EA%B3%A0%EA%B0%9D-%EB%B3%B5%EC%A7%80%EC%9C%84%EA%B8%B0-%EC%95%8C%EB%A6%BC-%EC%95%B1-%EC%95%88%EB%82%B4-%EB%8C%80%EC%83%81%EA%B3%BC-%EB%B0%A9%EB%B2%95"

d["updated"] = "2026-12-21T14:25:00+09:00"

# bubble: 마지막 줄에 쉼표를 붙이고 새 줄 추가
lines = d["bubble"]["lines"]
if not lines[-1].rstrip().endswith(","):
    lines[-1] = lines[-1].rstrip() + ","
lines.append(
    "14:22 <b>오늘 이슈 164번째 승인글</b> — <b>2027년 1월부터 저축은행·카드·캐피탈 95개사</b>(저축은행 71·카드캐피탈 24) "
    "복지 위기가구 발굴 동참 · 대출 거절·채무조정 고객에 복지위기 알림 앱 안내 · 우선 대상 햇살론·신용대출 거절자 중 소득·신용 하위 10% 연체 고객 · "
    "표 3·FAQ 5·사진 6장 · 상품 블록은 키루에 투명 수납함 4개(48,100→17,000원), 오늘 <b>13건</b> 발행"
)

# summary 오늘 발행 12 → 13
for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        assert s["value"] == "12", s["value"]
        s["value"] = "13"

# naver 채널 (블로그 · WP · 티스토리)
for c in d["channels"]:
    if c["id"] == "naver":
        c["badge"] = "1"
        c["items"] = [{
            "account": "티스토리 오늘 이슈",
            "brief": "164번째 승인글 — 2027년 1월부터 저축은행·카드·캐피탈 95개사 대출 거절·채무조정 고객에 복지위기 알림 앱 안내 · 우선 대상 햇살론·신용대출 거절자 중 소득·신용 각각 하위 10% 연체 고객 · 6,248자·표 3·FAQ 5·사진 6(위키미디어 CC)·태그 10 · 쿠팡 상품 블록 1",
            "time": "14:22",
            "url": URL,
        }]
        c["note"] = ("12.21 — 14:22 오늘 이슈 164번째(경제) 발행 · 2027년 1월부터 저축은행·카드·캐피탈 95개사 "
                     "대출 거절·채무조정 고객에 복지위기 알림 앱 안내 · 쿠팡 상품은 키루에 투명 수납함 분리형 칸막이 다용도 정리함 4개(정가 48,100원→64% 17,000원) · "
                     "애드센스 두 곳 모두 준비 중(12.6 업데이트)")

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("updated", d["updated"], "| 오늘 발행", [s["value"] for s in d["summary"] if s["label"] == "오늘 발행"])
