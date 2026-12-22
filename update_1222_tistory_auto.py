# -*- coding: utf-8 -*-
"""12.22 14:26 오토 인사이드 23번째 승인글 발행 반영: 오늘 발행 13→14건, 블로그 채널 1→2"""
import json

PATH = "data.json"
d = json.load(open(PATH, encoding="utf-8"))

URL = "https://ilyang-auto.tistory.com/23"

d["updated"] = "2026-12-22T14:29:00+09:00"

lines = d["bubble"]["lines"]
if not lines[-1].rstrip().endswith(","):
    lines[-1] = lines[-1].rstrip() + ","
lines.append(
    "14:26 <b>오토 인사이드 23번째 승인글</b> — <b>한미 커넥티드 자율차 표준화 로드맵</b>(12.18 SAE 발간·12.21 국가기술표준원 발표) · "
    "5개 분야 40개 표준화 과제(서비스 16·통신 10·데이터 6·인프라 6·보안 2) · 무인택시 원격 복구·긴급차량 우선 주행·V2X 상호운용성 · "
    "단기 1~2년/중기 3~4년/장기 5년 이상 일정 · 표 3·FAQ 5·사진 6장 · "
    "상품 블록은 Bebeen 120 유아물티슈 캡형 50g·120매·10개(25,900→9,600원), 오늘 <b>14건</b> 발행"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        assert s["value"] == "13", s["value"]
        s["value"] = "14"

for c in d["channels"]:
    if c["id"] == "naver":
        assert c["badge"] == "1", c["badge"]
        c["badge"] = "2"
        c["items"] = list(c["items"]) + [{
            "account": "티스토리 오토 인사이드",
            "brief": "23번째 승인글 — 한미 커넥티드 자율차 표준화 로드맵(2023.7~2026.11 개발·12.18 SAE 특별정보보고서 SAE-KR-01-2026·12.21 국가기술표준원 발표): 5개 분야 40개 표준화 과제(서비스 16·통신 10·데이터 6·인프라 6·보안 2) · 무인 택시 원격 복구·긴급차량 우선 주행·네트워크 V2X · 단기 1~2년/중기 3~4년/장기 5년 이상 · KS R 1600-3→SAE J2735 반영 · 6,239자·표 3·FAQ 5·사진 6(위키미디어 CC)·태그 10 · 쿠팡 상품 블록 1",
            "time": "14:26",
            "url": URL,
        }]
        c["note"] = (c["note"].rstrip() +
                     " · 14:26 오토 인사이드 23번째(자율주행) 발행 · 한미 커넥티드 자율차 표준화 로드맵"
                     "(5개 분야 40개 표준화 과제·단기·중기·장기 일정) · 쿠팡 상품은 Bebeen 120 유아물티슈 캡형 "
                     "50g·120매·10개(정가 25,900원→62% 9,600원)")

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("updated", d["updated"], "| 오늘 발행", [s["value"] for s in d["summary"] if s["label"] == "오늘 발행"],
      "| naver badge", [c["badge"] for c in d["channels"] if c["id"] == "naver"],
      "| items", [len(c["items"]) for c in d["channels"] if c["id"] == "naver"])
