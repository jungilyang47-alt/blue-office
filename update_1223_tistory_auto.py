# -*- coding: utf-8 -*-
"""12.23 14:36 오토 인사이드 24번째 승인글 발행 반영: 오늘 발행 13→14건, 블로그 채널 1→2"""
import json

PATH = "data.json"
d = json.load(open(PATH, encoding="utf-8"))

URL = "https://ilyang-auto.tistory.com/24"

d["updated"] = "2026-12-23T14:38:00+09:00"

lines = d["bubble"]["lines"]
if not lines[-1].rstrip().endswith(","):
    lines[-1] = lines[-1].rstrip() + ","
lines.append(
    "14:36 <b>오토 인사이드 24번째 승인글</b> — <b>민간 자동차검사소 부실검사 22곳 적발</b> · "
    "2026년 하반기 합동점검(11.9~3주간 201곳) · 장비 불량 9건·기록 불량 7건·항목 생략 5건·거짓 작성 1건 · "
    "15곳 업무정지·11명 직무정지 · 행정처분 기준 강화(기록 1차 20일·2차 40일, 장비 1차 30일·2차 60일) · "
    "표 3·FAQ 5·사진 6장 · 상품 블록은 KitKat F1 초콜릿(12,300→6,800원), 오늘 <b>14건</b> 발행"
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
            "brief": "24번째 승인글 — 2026년 하반기 민간 자동차검사소 합동점검 불법·부실 22곳 적발(11.9~3주간 201곳 점검, 국토부·기후부): 장비 불량 9건(40.9%)·기록 불량 7건(31.8%)·항목 생략 5건(22.7%)·거짓 작성 1건(4.5%) · 15곳 업무정지 10~60일·기술인력 11명 직무정지 · 행정처분 기준 강화(미기록 1차 20일·2차 40일, 지정기준 미달 1차 30일·2차 60일, 공포 후 3개월 시행) · 6,227자·표 3·FAQ 5·사진 6(위키미디어 CC)·태그 10 · 쿠팡 상품 블록 1",
            "time": "14:36",
            "url": URL,
        }]
        c["note"] = (c["note"].rstrip() +
                     " · 14:36 오토 인사이드 24번째(자동차 법규) 발행 · 2026년 하반기 민간 자동차검사소 합동점검 "
                     "불법·부실 22곳 적발(장비 불량·기록 불량·항목 생략) · 쿠팡 상품은 KitKat F1 초콜릿 3p"
                     "(정가 12,300원→44% 6,800원)")

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("updated", d["updated"], "| 오늘 발행", [s["value"] for s in d["summary"] if s["label"] == "오늘 발행"],
      "| naver badge", [c["badge"] for c in d["channels"] if c["id"] == "naver"],
      "| items", [len(c["items"]) for c in d["channels"] if c["id"] == "naver"])
