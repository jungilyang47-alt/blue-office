# -*- coding: utf-8 -*-
"""12.24 07:18 오늘 이슈 167번째 재심사용 승인글 발행 반영: 새 날짜 12.24 기준 오늘 발행 0→1건, 블로그 채널 0→1"""
import json, datetime

PATH = "data.json"
d = json.load(open(PATH, encoding="utf-8"))

URL = "https://ilyang4724.tistory.com/entry/%EB%B9%84%EB%8C%80%EB%A9%B4%EC%A7%84%EB%A3%8C-%EC%A0%9C%EB%8F%84%ED%99%94-12%EC%9B%94-24%EC%9D%BC-%EC%8B%9C%ED%96%89-%EC%B4%88%EC%A7%84-7%EC%9D%BC-%EC%9B%90%EC%B9%99-%EC%97%B0-1%ED%9A%8C-30%EC%9D%BC-%EC%B2%98%EB%B0%A9-%EC%A0%9C%ED%95%9C-%EC%9D%98%EC%95%BD%ED%92%88-%EC%9D%B4%EC%9A%A9-%EB%B0%A9%EB%B2%95"

d["date"] = "12.24"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}

# ---- instagram / threads / video: 오늘 아직 발행 없음 ----
ig = ch["instagram"]
ig["items"] = []
ig["badge"] = "0"
ig["note"] = "12.24 — 07시 인포크링크 특가 회차 반영 전 · 인스타 발행 없음"
th = ch["threads"]
th["items"] = []
th["badge"] = "0"
th["note"] = "12.24 — 07시 인포크링크 특가 회차 반영 전 · 스레드 발행 없음"
vd = ch["video"]
vd["items"] = []
vd["badge"] = "0"
vd["note"] = (
    "12.24 — 유튜브 쇼츠·커뮤니티 게시 중단(12-20 일양님 지시 \"유튜브 올리는건 정지해줘\")으로 오늘 유튜브 발행 없음 · "
    "업로드 대기 4건은 기존 초안 그대로(듄: 파트 3 초안 ghdm8G0X-b4 · 굿파트너2 초안 Ba1B_H-kMc4 · 호프 초안 yC-ty9rdyPQ · 크리넥스 초안 PRE-vWzJ-KM)"
)

# ---- naver (블로그 · WP · 티스토리) ----
nv = ch["naver"]
nv["items"] = [{
    "account": "티스토리 오늘 이슈",
    "brief": "167번째 재심사용 승인글 — 비대면진료 제도화 12월 24일 시행 · 초진 7일 원칙·연 1회 30일·처방 제한 의약품(마약류·비만치료제·사후피임약, 초진은 이소트레티노인·트라마돌 추가)·마약류 DUR 확인 의무화 · 6,299자·표 3·FAQ 5·사진 6(위키미디어 CC)·태그 10 · 제휴 링크 없음",
    "time": "07:18",
    "url": URL,
}]
nv["badge"] = "1"
nv["note"] = (
    "12.24 — 07:18 오늘 이슈 167번째(라이프) 재심사용 발행 · 비대면진료 제도화 12월 24일 시행(초진 7일·연 1회 30일·처방 제한 의약품·마약류 DUR 확인 의무) · "
    "제휴 링크·대가성 문구·상품 블록 완전 제외(일양님 선택 카드 확정) · 애드센스 오늘 이슈 '주의 필요(가치가 별로 없는 콘텐츠)' 12-29부터 재검토 요청 가능"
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
    "07:18 <b>오늘 이슈 167번째 재심사용 승인글</b> — <b>비대면진료 제도화 12월 24일 시행</b> · 초진 7일 원칙·연 1회 30일·처방 제한 의약품(마약류·비만치료제·사후피임약, 초진은 이소트레티노인·트라마돌 추가)·마약류 DUR 확인 의무화 · 표 3·FAQ 5·사진 6장 · 제휴 링크 없음, 오늘 <b>1건</b> 발행,",
    "참고 — 업로드 대기 <b>4건</b>(듄: 파트 3 초안 ghdm8G0X-b4 · 굿파트너2 초안 Ba1B_H-kMc4 · 호프 초안 yC-ty9rdyPQ · 크리넥스 초안 PRE-vWzJ-KM)은 아직 공개 전",
]

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]})
