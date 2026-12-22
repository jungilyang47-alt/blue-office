# -*- coding: utf-8 -*-
"""12.22 14:15 오늘 이슈 165번째 승인글 발행 반영: 오늘 발행 12→13건, 블로그 채널 0→1"""
import json

PATH = "data.json"
d = json.load(open(PATH, encoding="utf-8"))

URL = "https://ilyang4724.tistory.com/entry/%EB%8B%B4%EB%B1%83%EA%B0%91-%EA%B1%B4%EA%B0%95%EA%B2%BD%EA%B3%A0-%EC%A0%9C6%EA%B8%B0-12%EC%9B%94-23%EC%9D%BC-%EC%8B%9C%ED%96%89-%ED%9D%A1%EC%97%B0%EC%9D%98-%EB%81%9D%EC%9D%80-%ED%8F%90%EC%95%94-%EC%8B%A0%EC%9E%A5%EC%95%94-%EA%B2%BD%EA%B3%A0%EA%B7%B8%EB%A6%BC-%EC%A0%84%EC%9E%90%EB%8B%B4%EB%B0%B0-%EB%AC%B8%EA%B5%AC-%EB%B3%80%EA%B2%BD-%EC%A0%95%EB%A6%AC"

d["updated"] = "2026-12-22T14:17:00+09:00"

# bubble: 마지막 줄에 쉼표를 붙이고 새 줄 추가
lines = d["bubble"]["lines"]
if not lines[-1].rstrip().endswith(","):
    lines[-1] = lines[-1].rstrip() + ","
lines.append(
    "14:15 <b>오늘 이슈 165번째 승인글</b> — <b>담뱃갑 건강경고 제6기 12월 23일 시행</b> · '흡연의 끝은 폐암' 결과직시형 전환·성기능 장애 빼고 신장암 그림 신규 도입 · "
    "전자담배 경고그림 2종 교체·'니코틴 중독!'·'암 발생 위험!' 분리 · 12.23 반출분부터 적용, 매장 판매는 2027년 1월 말 · 표 3·FAQ 5·사진 6장 · "
    "상품 블록은 아이깨끗해 핸드워시 1.8L 2개(29,800→14,920원), 오늘 <b>13건</b> 발행"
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
            "brief": "165번째 승인글 — 담뱃갑 건강경고 제6기 12월 23일 시행 · '흡연의 끝은 폐암' 결과직시형 전환·성기능 장애 빼고 신장암 그림 신규 도입 · 전자담배 경고그림 2종 교체·'니코틴 중독!'/'암 발생 위험!' 분리 · 12.23 반출분부터 적용, 매장 판매 2027년 1월 말 · 6,204자·표 3·FAQ 5·사진 6(위키미디어 CC)·태그 10 · 쿠팡 상품 블록 1",
            "time": "14:15",
            "url": URL,
        }]
        c["note"] = ("12.22 — 14:15 오늘 이슈 165번째(라이프) 발행 · 담뱃갑 건강경고 제6기 12월 23일 시행 "
                     "(흡연의 끝은 폐암·신장암 경고그림 신규·전자담배 문구 분리) · 쿠팡 상품은 아이깨끗해 핸드워시 순 파우더향 리필용 1.8L 2개(정가 29,800원→49% 14,920원) · "
                     "애드센스 두 곳 모두 준비 중(12.6 업데이트)")

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("updated", d["updated"], "| 오늘 발행", [s["value"] for s in d["summary"] if s["label"] == "오늘 발행"])
