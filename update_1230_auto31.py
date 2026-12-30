# -*- coding: utf-8 -*-
"""12.30 오토 인사이드 31번째 승인글(2027년 7월 1일 전기차 사용후 배터리 성능평가) 발행 반영: 오늘 발행 +1, 블로그 채널 +1
사용법: python3 update_1230_auto31.py [URL] [HH:MM]
"""
import json, sys, datetime, shutil, os

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")
URL = sys.argv[1] if len(sys.argv) > 1 else "https://ilyang-auto.tistory.com/31"
TIME = sys.argv[2] if len(sys.argv) > 2 else datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime("%H:%M")

shutil.copyfile(PATH, PATH + ".bak_1230_auto31")
d = json.load(open(PATH, encoding="utf-8"))

old_total = None
for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        old_total = int(s["value"])
        s["value"] = str(old_total + 1)
    if s.get("label") == "임시저장":
        pass
new_total = old_total + 1

d["date"] = "12.30"
d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}
nv = ch["naver"]

brief = (
    "31번째 승인글 — 2027년 7월 1일 전기차 사용후 배터리 성능평가(자동차관리법 법률 제21412호, 사용후배터리법 법률 제21683호) · "
    "2027.7.1부터 전기차·하이브리드·수소전기차 사용후 배터리는 분리 전 국토교통부 성능평가(한국교통안전공단 대행) · "
    "폐차는 해체업체가 대신 받고 리콜·무상수리(제작자)·사고(정비·해체업자)·교환(소유자)은 분리 후 평가 · "
    "재제조·재사용·재활용 3등급(등급 외 사용 금지, 위조·등급 외 사용 1년 이하) · 재제조 사업자 등록·안전성시험(3년 이하)·유통 전 안전검사(미합격 100만 원 이하)·정기 안전검사(정기검사로 갈음) · "
    "2027.5.27 사용후배터리법: 유통·재사용사업자 등록, 거래상대방 제한, 공제·보험(미가입 300만 원 이하), 재생원료 인증·함유율 목표제 · "
    "성능평가 미이행 300만 원 이하 과태료 · 운송·보관 기준·이력관리시스템 · 2027년 예산 158억 원, TS 검사소 51곳, 종합안전관리센터 245억 원 · "
    "6,249자·표 3·FAQ 5·사진 6(위키미디어 CC, MD5 6/6 일치, 검토중 0)·태그 10 · 쿠팡·제휴 문구 0건(12-26 지시)"
)
new_item = {
    "account": "티스토리 오토 인사이드",
    "brief": brief,
    "time": TIME,
    "url": URL,
}
nv["items"] = [new_item] + [it for it in nv.get("items", []) if it.get("url") != URL]
nv["badge"] = str(len(nv["items"]))
nv["note"] = (
    nv.get("note", "").rstrip()
    + " / " + TIME + " 오토 인사이드 31번째(자동차 법규) 발행 — 2027년 7월 1일 전기차 사용후 배터리 성능평가(자동차관리법 법률 제21412호·사용후배터리법 법률 제21683호) · "
    + "분리 전 성능평가·폐차는 해체업체·리콜·무상수리·사고·교환 분리 후 평가 · 재제조·재사용·재활용 3등급 · 재제조 등록·안전성시험·유통 전 안전검사·정기검사 갈음 · "
    + "2027.5.27 사용후배터리법(유통·재사용 등록, 거래 제한, 공제·보험, 재생원료 인증) · 2027년 예산 158억 원·TS 검사소 51곳·종합안전관리센터 245억 원 · "
    + "6,249자·표 3·FAQ 5·사진 6(위키미디어 CC, 발행 페이지 MD5 6/6 일치, 검토중 0)·태그 10 · 쿠팡·제휴 문구 0건"
)

lines = d["bubble"]["lines"]
for i in range(len(lines)):
    lines[i] = lines[i].replace("오늘 <b>%d건</b>" % old_total, "오늘 <b>%d건</b>" % new_total)
new_lines = [
    TIME + " <b>오토 인사이드 31번째 승인글</b> — <b>2027년 7월 1일 전기차 사용후 배터리 성능평가</b>(자동차관리법 법률 제21412호, 사용후배터리법 법률 제21683호) · "
    "분리 전 성능평가(한국교통안전공단 대행), 폐차는 해체업체가 대신·리콜·무상수리·사고·교환은 분리 후 · 재제조·재사용·재활용 3등급, 등급 외 사용 금지(1년 이하) · "
    "재제조 등록·안전성시험(3년 이하)·유통 전 안전검사(미합격 100만 원 이하)·정기검사 갈음 · 성능평가 미이행 300만 원 이하 과태료 · "
    "2027.5.27 사용후배터리법(유통·재사용 등록·공제·보험) · 2027년 예산 158억 원·검사소 51곳·종합안전관리센터 245억 원 · 표 3·FAQ 5·사진 6장 · 쿠팡·제휴 문구 없음, 오늘 <b>%d건</b> 발행," % new_total,
]
if lines and lines[-1].startswith("참고"):
    lines[len(lines) - 1:len(lines) - 1] = new_lines
else:
    lines.extend(new_lines)

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("updated", d["updated"], "| date", d["date"], "| summary:", [(s["label"], s["value"]) for s in d["summary"]],
      "| badges:", {c["id"]: c.get("badge") for c in d["channels"]})
print("old_total", old_total, "-> new_total", new_total, "| naver items:", len(nv["items"]), "| bubble lines:", len(lines))
print("남은 old_total 표기:", sum(l.count("오늘 <b>%d건</b>" % old_total) for l in lines), "| new 표기:", sum(l.count("오늘 <b>%d건</b>" % new_total) for l in lines))
