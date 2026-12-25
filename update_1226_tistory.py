# -*- coding: utf-8 -*-
"""12.26 04:11 오늘 이슈 168번째 승인글(12-25 14:00 회차 이월) 발행 반영: 새 날짜 12.26 기준 오늘 발행 0→1건, 블로그 채널 0→1"""
import json, datetime

PATH = "data.json"
d = json.load(open(PATH, encoding="utf-8"))

URL = "https://ilyang4724.tistory.com/entry/%EC%98%A8%EB%88%84%EB%A6%AC%EC%83%81%ED%92%88%EA%B6%8C-2027%EB%85%84-%EC%A0%84%ED%86%B5%EC%8B%9C%EC%9E%A5-%EC%86%8C%EB%B9%84%ED%98%9C%ED%83%9D-%EC%B5%9C%EB%8C%80-15%ED%8D%BC%EC%84%BC%ED%8A%B8-%ED%99%95%EB%8C%80-%EA%B5%AC%EB%A7%A4%ED%95%A0%EC%9D%B8-5%ED%8D%BC%EC%84%BC%ED%8A%B8-%EC%B0%A8%EB%93%B1%ED%99%98%EA%B8%89-%ED%95%9C%EB%8F%84%EC%99%80-%EC%82%AC%EC%9A%A9%EC%B2%98-%EC%A0%95%EB%A6%AC"

d["date"] = "12.26"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

# ---- instagram / threads / video: 오늘 아직 발행 없음 ----
ig = ch["instagram"]
ig["items"] = []
ig["badge"] = "0"
ig["note"] = "12.26 — 07시 인포크링크 특가 회차 반영 전 · 인스타 발행 없음"
th = ch["threads"]
th["items"] = []
th["badge"] = "0"
th["note"] = "12.26 — 07시 인포크링크 특가 회차 반영 전 · 스레드 발행 없음"
vd = ch["video"]
vd["items"] = []
vd["badge"] = "0"
vd["note"] = (
    "12.26 — 유튜브 쇼츠·커뮤니티 게시 중단(12-20 일양님 지시 \"유튜브 올리는건 정지해줘\")으로 오늘 유튜브 발행 없음 · "
    "업로드 대기 4건은 기존 초안 그대로(듄: 파트 3 초안 ghdm8G0X-b4 · 굿파트너2 초안 Ba1B_H-kMc4 · 호프 초안 yC-ty9rdyPQ · 크리넥스 초안 PRE-vWzJ-KM)"
)

# ---- naver (블로그 · WP · 티스토리) ----
nv = ch["naver"]
nv["items"] = [{
    "account": "티스토리 오늘 이슈",
    "brief": ("168번째 승인글 — 온누리상품권 2027년 개편(중기부 12.24 보도자료) · 구매할인 5% + 전통시장 환급 5%(명절 10%)로 평시 10%·명절 최대 15% · "
              "비수도권 골목 8%·수도권 7% · 지류 월 50만·디지털 월 100만/보유 200만 · 골목형상점가 재정자립도별 30/20/15개 · "
              "환전한도 30억·자동갱신제·SSM 제한 · 6,067자·표 3·FAQ 5·사진 6(위키미디어 CC)·태그 10 · 상품 블록 문경농협 아삭사과(7,980→5,980원)"),
    "time": "04:11",
    "url": URL,
}]
nv["badge"] = "1"
nv["note"] = (
    "12.26 — 04:11 오늘 이슈 168번째(경제) 발행(12-25 14:00 회차 이월) · 온누리상품권 2027년 1월 개편(구매할인 5%+차등환급, "
    "전통시장 평시 10%·명절 최대 15%) · 카카오 로그인 DKAPTCHA는 일양님이 직접 해결 · "
    "애드센스 오늘 이슈 '주의 필요(가치가 별로 없는 콘텐츠)' 유지(12-22 23:34, 12-29부터 재검토 요청 가능), 오토 인사이드 '준비 중' 유지(12-06 19:57)"
)

# ---- summary ----
for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        s["value"] = "1"
    if s.get("label") == "업로드 대기":
        s["value"] = "4"
    if s.get("label") == "임시저장":
        s["value"] = "0"

# ---- bubble ----
d["bubble"]["lines"] = [
    "04:11 <b>오늘 이슈 168번째 승인글</b> — <b>온누리상품권 2027년 전통시장 소비혜택 최대 15%</b> · 구매할인 5% + 전통시장 환급 5%(명절 10%) · 골목 비수도권 8%·수도권 7% · 골목형상점가 지정기준 30/20/15개 · 환전한도 30억·자동갱신제 · 표 3·FAQ 5·사진 6장 · 상품 블록 문경농협 아삭사과(7,980→5,980원), 오늘 <b>1건</b> 발행,",
    "참고 — 업로드 대기 <b>4건</b>(듄: 파트 3 초안 ghdm8G0X-b4 · 굿파트너2 초안 Ba1B_H-kMc4 · 호프 초안 yC-ty9rdyPQ · 크리넥스 초안 PRE-vWzJ-KM)은 아직 공개 전",
]

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]})
