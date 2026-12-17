import json

path = 'data.json'
d = json.load(open(path, encoding='utf-8'))

d['updated'] = '2026-12-17T12:45:00+09:00'

for s in d['summary']:
    if s['label'] == '오늘 발행':
        s['value'] = '12'

th = [c for c in d['channels'] if c['id'] == 'threads'][0]
th['badge'] = '6'
th['items'] = [
    {
        "account": "@wjddlfdid47",
        "brief": "HanilMedical 탄소열선 고급 전기요 HL-D205(25) 북극곰 L(135×180cm) · 정가 82,300원 → 73% 21,900원 · 본문 255자 5문단 · 첫 댓글 단축 링크",
        "time": "12:37",
        "url": "https://www.threads.com/@wjddlfdid47/post/DhCOidTE7Ss"
    },
    {
        "account": "@wjddlfdid",
        "brief": "퍼실 딥클린 초미세세탁 라벤더젤 맥스 일반용 액체세제 리필 1.8L×2개 · 정가 42,400원 → 68% 13,330원(100ml당 370원꼴) · 본문 306자 5문단 · 첫 댓글 단축 링크",
        "time": "12:40",
        "url": "https://www.threads.com/@wjddlfdid/post/DhCO42GkspF"
    }
] + th['items']

th['note'] = (
    "12:37 @wjddlfdid47(전기요)·12:40 @wjddlfdid(퍼실) 골드박스 생필품 특가 2건(정기 12:30 회차) — "
    "상품 사진 1장 선첨부 → 본문(외부 링크·대가성 문구 없이 \"자세한 가격 확인이랑 구매 링크는 첫 댓글에 남겨둘게요.\") → "
    "첫 댓글에 단축 링크+대가성 문구(두 건 모두 쿠팡 상품 링크 카드 노출 확인) · "
    "@wjddlfdid 전환은 인스타 wjddlfdid 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인으로 처리 · "
    "두 게시물 비로그인 HTTP 200 확인 · 쿠팡 상품 페이지가 오늘도 차단(사용권한 없음)이라 상품평 수·배송 문구는 넣지 않고 파트너스 확인값+상품 이미지 표기 문구만 사용"
    " || " + th['note']
)

d['bubble']['lines'] = [
    "12:40 <b>골드박스 생필품 특가 2건</b> — <b>퍼실 액체세제 리필 1.8L×2</b> 정가 42,400→<b>68% 13,330원</b> (@wjddlfdid), <b>한일메디컬 전기요 HL-D205(25)</b> 82,300→<b>73% 21,900원</b> (@wjddlfdid47),",
    "둘 다 사진 1장 + 본문 5문단 + <b>첫 댓글에 단축 링크·대가성 문구</b> · 쿠팡 상품 페이지 차단이라 상품평·배송 문구는 제외,",
    "오늘 <b>12건</b> 발행 · 유튜브·클립 제외"
]

with open(path, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print(d['date'], d['updated'])
print([(s['label'], s['value']) for s in d['summary']])
th = [c for c in d['channels'] if c['id'] == 'threads'][0]
print(th['badge'], len(th['items']))
for i in th['items']:
    print(i['time'], i['account'], i['url'])
