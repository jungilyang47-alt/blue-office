# -*- coding: utf-8 -*-
"""01.02 00:59 오늘의 겜이슈 ANANTA 롱폼 고화질(13.49MB 720p) 재업로드 반영 — 교체 업로드이므로 발행 건수(01.01 18건·유튜브 4)는 그대로, URL·규격만 갱신. 구본 T6EiLqeQstw 영구 삭제."""
import json, datetime, os, shutil

BASE = "/workspace/work/blue-office-repo"
OLD_ID = "T6EiLqeQstw"
NEW_ID = "5jA2YVbCzbA"
NEW_URL = f"https://www.youtube.com/watch?v={NEW_ID}"

d = json.load(open(os.path.join(BASE, "data.json"), encoding="utf-8"))
shutil.copyfile(os.path.join(BASE, "data.json"), os.path.join(BASE, "data.json.bak_0102_ananta_reupload"))

d["updated"] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec="seconds")

ch = {c["id"]: c for c in d["channels"]}
vd = ch["video"]
hit = 0
target = None
for it in vd.get("items", []):
    if it.get("url", "").endswith(OLD_ID):
        hit += 1
        target = it
        it["url"] = NEW_URL
        it["brief"] = it["brief"].replace(
            "4분 50.8초(290.8초) · 960×540 · 24fps · 5MB 이하 경량본 4.81MB(4,807,895B) · -14.4 LUFS · AI 사용 고지 '예'",
            "4분 50.8초(290.8초) · 1280×720 · 24fps · 13.49MB(13,494,289B · 2-pass 300k+AAC 64k) · -14.4 LUFS · AI 사용 고지 '예' · 01-02 00:59 저화질본(4.81MB) 대체 고화질 재업로드(구본 영구 삭제)"
        )
assert hit == 1, hit
assert target is not None and "1280×720 · 24fps · 13.49MB" in target["brief"]

lines = d["bubble"]["lines"]
lc = 0
for i, l in enumerate(lines):
    if OLD_ID in l:
        lc += 1
        lines[i] = l.replace(
            f"4분 50.8초 · {OLD_ID} · 960×540 24fps · 5MB 이하 경량본 4.81MB · -14.4 LUFS",
            f"4분 50.8초 · {NEW_ID} · 1280×720 24fps · 13.49MB · 2-pass 300k+AAC 64k · -14.4 LUFS · 01-02 00:59 저화질본({OLD_ID} 4.81MB) 대체 고화질 재업로드·구본 영구 삭제"
        )
        assert NEW_ID in lines[i]
assert lc == 1, lc

note = vd.get("note", "")
assert OLD_ID in note
vd["note"] = note + (
    f" · 01-02 00:59 같은 영상 고화질 재업로드 {NEW_ID} 공개(1280×720 · 24fps · 13.49MB · 2-pass 300k+AAC 64k · -14.4 LUFS · 설명란 원문 1890자 일치) → 구본 {OLD_ID} 영구 삭제(oEmbed 404) · 발행 건수 변동 없음"
)

for s in d["summary"]:
    if s.get("label") == "오늘 발행":
        assert s["value"] == "18", s["value"]

json.dump(d, open(os.path.join(BASE, "data.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok hit", hit, "line", lc, "summary", [(s["label"], s["value"]) for s in d["summary"]], "badge", vd.get("badge"), "items", len(vd["items"]))
