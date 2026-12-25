import json, datetime

path = 'data.json'
d = json.load(open(path, encoding='utf-8'))

d['updated'] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec='seconds')

for s in d['summary']:
    if s['label'] == '오늘 발행':
        s['value'] = '8'

ig = [c for c in d['channels'] if c['id'] == 'instagram'][0]
ig['badge'] = '4'
ig['items'] = ig['items'] + [
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": "08시 15분 2번 잇템 카드뉴스 — BTS 제이홉의 '딱풀 립밤'(GQ KOREA 'My Essentials with J-HOPE' 8.24·12.23 자유시보) · 제휴 라부르켓 017 립 밤 아몬드/코코넛 14g(화이트·14g) 23,410원(로켓배송·정가 29,000원·12-25 관측) · 카드뉴스 5장(4:5 원본 1080×1350) · AI 레이블 OFF · FB 공유 OFF · Threads 공유 OFF · 전체 공개 · 캡션 911자 16줄(문단 빈 줄 7 유지)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200",
        "time": "08:47",
        "url": "https://www.instagram.com/wjddlfdid47/p/DhWaqZGkqtd/"
    }
]
ig['note'] = (
    ig['note'] + " · 08:47 2번 '제이홉 딱풀 립밤' 카드뉴스 5장 게시(4:5 원본·AI 레이블 OFF·FB 공유 OFF·Threads 공유 OFF·캡션 911자 16줄·해시태그 10·프로필 링크 안내) · 인포크링크 3번째(1번 코비 아래)에 라부르켓 017 립 밤 아몬드/코코넛 14g 23,410원 카드 추가(link_id 9048641·썸네일 1080×1080 ink_1225_2_sq·공개 ON·강조·고정 안 함) · 쿠팡 파트너스 간편 링크 jKW5ZSxmCG(302 → lptag=AF2131179·productId 6425290783·itemId 13841923418) · 쿠팡 상품 페이지 403 차단으로 가격은 로우차트·바닥가·베스트가이드 12-25 관측값(23,410원·로켓배송·리뷰 7,657개)"
)

th = [c for c in d['channels'] if c['id'] == 'threads'][0]
th['badge'] = '4'
th['items'] = th['items'] + [
    {
        "account": "@wjddlfdid47",
        "brief": "BTS 제이홉의 '딱풀 립밤'(GQ KOREA 'My Essentials with J-HOPE' 8.24·12.23 자유시보) · 제휴 라부르켓 017 립 밤 아몬드/코코넛 14g(화이트) 23,410원(로켓배송·정가 29,000원) · 카드뉴스 5장(4:5) · 사진 5장 먼저 첨부 → 본문 467자 5문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요.\") → 첫 댓글에 단축 링크(jKW5ZSxmCG)+쿠팡 파트너스 대가성 문구(쿠팡 상품 카드 노출) · 비로그인 HTTP 200",
        "time": "08:53",
        "url": "https://www.threads.com/@wjddlfdid47/post/DhWbYuqk-kd"
    }
]
th['note'] = (
    th['note'] + " · 08:53 @wjddlfdid47 2번 '제이홉 딱풀 립밤' 카드뉴스 5장 → 본문 467자 5문단 → 첫 댓글 단축 링크+대가성 문구(쿠팡 상품 카드 노출, https://www.threads.com/@wjddlfdid47/post/DhWbYuqk-kd) · 비로그인 200 확인"
)

lines = d['bubble']['lines']
for i in range(len(lines)):
    lines[i] = lines[i].replace('오늘 <b>6건</b> 발행', '오늘 <b>8건</b> 발행')
new_line = (
    "08:47 <b>08시 15분 2번 잇템 카드뉴스</b> — <b>BTS 제이홉의 '딱풀 립밤'</b>"
    "(GQ KOREA 'My Essentials with J-HOPE' 8.24·12.23 자유시보) · 5장 4:5 · 제휴 "
    "<b>라부르켓 017 립 밤 아몬드/코코넛 14g</b> 23,410원(로켓배송·정가 29,000원) · "
    "인스타 2번 + 스레드 @wjddlfdid47(첫 댓글 링크) · 인포크링크 3번째 · 오늘 <b>8건</b> 발행,"
)
if len(lines) >= 1 and lines[-1].startswith('참고'):
    lines.insert(len(lines) - 1, new_line)
else:
    lines.append(new_line)

with open(path, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print(d['date'], d['updated'])
print([(s['label'], s['value']) for s in d['summary']])
for c in d['channels']:
    print(c['id'], c['badge'], len(c['items']))
for i, l in enumerate(d['bubble']['lines']):
    print(i, l[:220])
