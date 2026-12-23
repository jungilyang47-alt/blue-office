# -*- coding: utf-8 -*-
"""12.23 14:23 오늘 이슈 166번째 승인글 발행 반영: 오늘 발행 12→13건, 블로그 채널 0→1"""
import json

PATH = "data.json"
d = json.load(open(PATH, encoding="utf-8"))

URL = "https://ilyang4724.tistory.com/entry/%EC%95%88%EC%A0%84%EC%9D%BC%ED%84%B0-%ED%8F%AC%EC%83%81%EA%B8%88-2027%EB%85%84-1%EC%9B%94-28%EC%9D%BC-%EC%8B%9C%ED%96%89-%EC%95%88%EC%A0%84%EB%AA%A8-%EB%AF%B8%EC%B0%A9%EC%9A%A9-5%EB%A7%8C-%EC%9B%90-%EC%A4%91%EB%8C%80%EC%9E%AC%ED%95%B4-%EC%9C%84%ED%97%98-%EC%8B%A0%EA%B3%A0-50%EB%A7%8C-%EC%9B%90-%EC%82%B0%EC%9E%AC-%EC%9D%80%ED%8F%90-500%EB%A7%8C-%EC%9B%90"

d["updated"] = "2026-12-23T14:27:00+09:00"

# bubble: 마지막 줄에 쉼표를 붙이고 새 줄 추가
lines = d["bubble"]["lines"]
if not lines[-1].rstrip().endswith(","):
    lines[-1] = lines[-1].rstrip() + ","
lines.append(
    "14:23 <b>오늘 이슈 166번째 승인글</b> — <b>안전일터 포상금 2027년 1월 28일 시행</b> · 중대재해 위험 신고 50만 원·안전모·안전대 미착용 5만 원·"
    "사용중지·작업중지 명령 위반·산재 은폐 500만 원 · 노동포털 신고센터, 촬영 다음 날부터 7일 이내 · 표 3·FAQ 5·사진 6장 · "
    "상품 블록은 라이프컴바인 1+1 남성벨트(65,000→9,800원), 오늘 <b>13건</b> 발행"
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
            "brief": "166번째 승인글 — 안전일터 포상금 2027년 1월 28일 시행 · 중대재해 위험 신고 50만 원·안전모·안전대 미착용 5만 원·사용중지·작업중지 명령 위반·산재 은폐 500만 원 · 노동포털 신고센터, 촬영 다음 날부터 7일 이내 · 6,099자·표 3·FAQ 5·사진 6(위키미디어 CC)·태그 10 · 쿠팡 상품 블록 1",
            "time": "14:23",
            "url": URL,
        }]
        c["note"] = ("12.23 — 14:23 오늘 이슈 166번째(라이프) 발행 · 안전일터 포상금 고시 제정안 행정예고(12.23~2027.1.12, 2027.1.28 시행) · "
                     "애드센스 오늘 이슈 12-22 23:34 '주의 필요(가치가 별로 없는 콘텐츠)', 12-29부터 재검토 요청 가능 · 오토 인사이드 준비 중(12.6 업데이트)")

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("updated", d["updated"], "| 오늘 발행", [s["value"] for s in d["summary"] if s["label"] == "오늘 발행"])
