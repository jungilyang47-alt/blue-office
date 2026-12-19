import json

path = 'data.json'
d = json.load(open(path, encoding='utf-8'))

d['updated'] = '2026-12-19T09:06:00+09:00'

for s in d['summary']:
    if s['label'] == '오늘 발행':
        s['value'] = '12'

ig = [c for c in d['channels'] if c['id'] == 'instagram'][0]
ig['badge'] = '6'
ig['items'] = ig['items'] + [
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": "08:15 정기 — 수지 '꽃 카디건'(12.16 tvN 유퀴즈·장원영도 같은 옷) · ERDEM 에르뎀 Embroidered Floral Crewneck Cardigan (Blush) 신세계V 정가 203만 원·S·M·L 품절 · 카드뉴스 5장(4:5 원본 1080×1350) · 제휴 메이킹유 꽃자수 빈티지 니트 19,900원(로켓배송 · 같은 브랜드 아닌 같은 무드 대체) · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · 캡션 830자 19줄(문단 유지)·프로필 링크 안내·대가성 문구·해시태그 10",
        "time": "08:53",
        "url": "https://www.instagram.com/p/DhG-pV0kiKh/"
    }
]
ig['note'] = (
    ig['note'] + " · 08:53 2번 수지 '꽃 카디건' 카드뉴스 5장 게시(원본 비율·AI 레이블 OFF·FB 공유 OFF·캡션 830자·해시태그 10) · 인포크링크 4번째(장한나 아래)에 메이킹유 꽃자수 니트 카드 추가(썸네일 1080×1080·공개 ON)"
)

th = [c for c in d['channels'] if c['id'] == 'threads'][0]
th['badge'] = '4'
th['items'] = th['items'] + [
    {
        "account": "@wjddlfdid47",
        "brief": "수지 '꽃 카디건'(ERDEM 2026 프리폴 · 203만 원·품절) 카드뉴스 5장(4:5) · 본문 315자 5문단(링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요\") · 첫 댓글 단축 링크+대가성 문구",
        "time": "08:56",
        "url": "https://www.threads.com/@wjddlfdid47/post/DhG-3ubkyLi"
    }
]
th['note'] = (
    th['note'] + " · 08:56 2번 @wjddlfdid47 수지 '꽃 카디건' 카드뉴스 5장 → 본문 315자 5문단 → 첫 댓글 단축 링크+대가성 문구(상품 링크 카드 노출) · 비로그인 200 확인"
)

lines = d['bubble']['lines']
lines[-1] = lines[-1].replace('오늘 <b>10건</b> 발행', '오늘 <b>10건</b> 발행,')
lines.append(
    "08:53 <b>08시 15분 2번 잇템 카드뉴스</b> — <b>수지 '꽃 카디건'</b>, ERDEM 에르뎀 Embroidered Floral Crewneck Cardigan(신세계V 정가 203만 원·품절) · 5장 4:5 · 제휴 <b>메이킹유 꽃자수 빈티지 니트</b> 19,900원(로켓배송·같은 무드 대체) · 인스타 2번 + 스레드 @wjddlfdid47 · 인포크링크 4번째 · 오늘 <b>12건</b> 발행"
)

with open(path, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print(d['date'], d['updated'])
print([(s['label'], s['value']) for s in d['summary']])
for c in d['channels']:
    print(c['id'], c['badge'], len(c['items']))
