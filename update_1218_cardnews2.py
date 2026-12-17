import json

path = 'data.json'
d = json.load(open(path, encoding='utf-8'))

d['updated'] = '2026-12-18T08:58:00+09:00'

for s in d['summary']:
    if s['label'] == '오늘 발행':
        s['value'] = '8'

ig = [c for c in d['channels'] if c['id'] == 'instagram'][0]
ig['badge'] = '4'
ig['items'] = ig['items'] + [
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": "08:15 정기 — 배우 김고은 뉴욕룩(공효진과 뉴욕 여행·안은진 댓글) · BLACK COMME des GARÇONS 헤링본 싱글 브레스티드 코트 210만 원대 카드뉴스 5장(4:5) · 제휴 Verveallse 그레이 헤링본 싱글 롱코트 29,120원(무료배송 · 같은 브랜드 아닌 같은 무드 대체)",
        "time": "08:46",
        "url": "https://www.instagram.com/p/DhEZGWSEqym/"
    }
]
ig['note'] = (
    ig['note'] + " · 08:46 2번 김고은 헤링본 코트 카드뉴스 5장 게시(원본 비율·AI 레이블 OFF·FB 공유 OFF·캡션 753자 10문단·해시태그 10)"
)

th = [c for c in d['channels'] if c['id'] == 'threads'][0]
th['badge'] = '4'
th['items'] = th['items'] + [
    {
        "account": "@wjddlfdid47",
        "brief": "김고은 뉴욕룩 헤링본 코트 카드뉴스 5장(4:5) · 본문 273자 5문단(링크·대가성 문구 없음) · 첫 댓글 단축 링크+대가성 문구",
        "time": "08:49",
        "url": "https://www.threads.com/@wjddlfdid47/post/DhEZUMjEuX1"
    }
]
th['note'] = (
    th['note'] + " · 08:48 2번 @wjddlfdid47 김고은 카드뉴스 5장 → 본문 273자 5문단 → 첫 댓글 단축 링크+대가성 문구(상품 링크 카드 노출) · 비로그인 200 확인"
)

d['bubble']['lines'] = [
    "08:28 <b>1번 연예 제휴 카드뉴스</b> — <b>전인화·유동근 '신상출시 편스토랑' 350회</b> 3일 요리 파업·무쇠냄비 설거지 꿀팁·아들 유지상 첫 공개(@jiy4_7 5장·@wjddlfdid 스레드),",
    "제휴 <b>르메이드 인덕션 에나멜 무쇠 주물 양수 냄비 20cm</b> <b>36,030원</b> · 인포크링크 3번째 카드 추가 · 스레드 첫 댓글에 단축 링크,",
    "08:46 <b>2번 wjddlfdid47 카드뉴스</b> — 배우 김고은 뉴욕룩, BLACK 꼼데가르송 헤링본 싱글 코트(210만 원대) 5장(4:5) 공개,",
    "제휴 <b>Verveallse 그레이 헤링본 싱글 롱코트</b> <b>29,120원</b>(같은 무드 대체·무료배송) · 스레드 <b>@wjddlfdid47</b> 5장+첫 댓글 링크 완료,",
    "인포크링크 4번째(전인화 아래) 추가 · 오늘 <b>8건</b> 완료"
]

with open(path, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print(d['date'], d['updated'])
print([(s['label'], s['value']) for s in d['summary']])
for c in d['channels']:
    print(c['id'], c['badge'], len(c['items']))
