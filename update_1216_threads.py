import json, io

path = 'data.json'
d = json.load(open(path, encoding='utf-8'))

d['updated'] = '2026-12-16T12:45:00+09:00'

for s in d['summary']:
    if s['label'] == '오늘 발행':
        s['value'] = '11'

th = [c for c in d['channels'] if c['id'] == 'threads'][0]
th['badge'] = '발행 6'
th['items'] = [
    {
        "account": "@wjddlfdid47",
        "brief": "깨끗한나라 순수 프리미엄 더 퍼스트 3겹 30롤 · 정가 32,900원 → 48% 16,920원(롤당 564원꼴) · 본문 279자 5문단 · 첫 댓글 단축 링크",
        "time": "12:36",
        "url": "https://www.threads.com/@wjddlfdid47/post/Dg_puIXE21V"
    },
    {
        "account": "@wjddlfdid",
        "brief": "스너글 고농축 섬유유연제 블루 스파클 플러스 4L · 정가 31,500원 → 58% 13,000원(160회 사용분·회당 81원꼴) · 본문 304자 5문단 · 첫 댓글 단축 링크",
        "time": "12:39",
        "url": "https://www.threads.com/@wjddlfdid/post/Dg_qFHjkoKS"
    }
] + th['items']

th['note'] = (
    "12:39 @wjddlfdid · 12:36 @wjddlfdid47 골드박스 생필품 특가 2건(정기 12:30 회차) — "
    "상품 사진 1장 선첨부 → 본문(외부 링크·대가성 문구 없이 \"자세한 가격 확인이랑 구매 링크는 첫 댓글에 남겨둘게요.\") → "
    "첫 댓글에 단축 링크+대가성 문구(두 건 모두 쿠팡 상품 링크 카드 노출, '작성자' 표기 확인) · "
    "@wjddlfdid 전환은 인스타 wjddlfdid 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인으로 처리 · "
    "두 게시물 비로그인 HTTP 200 확인 · 쿠팡 상품 페이지가 오늘도 차단(사용권한 없음)이라 상품평 수·배송 문구는 넣지 않고 파트너스 확인값+상품 이미지 표기 문구만 사용"
    " || " + th['note']
)

d['bubble']['lines'] = [
    "12:39 <b>골드박스 생필품 특가 2건</b> — <b>스너글 섬유유연제 4L</b> 정가 31,500→<b>58% 13,000원</b> (@wjddlfdid), <b>깨끗한나라 3겹 30롤</b> 32,900→<b>48% 16,920원</b> (@wjddlfdid47),",
    "둘 다 사진 1장 + 본문 5문단 + <b>첫 댓글에 단축 링크·대가성 문구</b> · 쿠팡 상품 페이지 차단이라 상품평·배송 문구는 제외,",
    "오늘 <b>11건</b> 발행 · 유튜브·클립 제외"
]

json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open(path, 'a', encoding='utf-8').write('\n')

print(d['date'], d['updated'])
print([(s['label'], s['value']) for s in d['summary']])
th = [c for c in d['channels'] if c['id'] == 'threads'][0]
print(th['badge'], len(th['items']))
for i in th['items']:
    print(i['time'], i['account'], i['url'])
