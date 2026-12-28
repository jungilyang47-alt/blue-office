import json

path = 'data.json'
d = json.load(open(path, encoding='utf-8'))

d['updated'] = '2026-12-22T08:45:00+09:00'

for s in d['summary']:
    if s['label'] == '오늘 발행':
        s['value'] = '6'

ig = [c for c in d['channels'] if c['id'] == 'instagram'][0]
ig['badge'] = '3'
ig['items'] = ig['items'] + [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": "08시 15분 1번 연예 카드뉴스 — 허경환 결혼·2세 깜짝 발표(12.21 인스타그램 자필 편지·예비 신부 연하 비연예인·양가 상견례 후 내년 상반기 결혼식 계획·일정 미정) · 제휴 아가방 신생아용 선물용 매니바디수트 + 모자 + 포장 세트 + 쇼핑백 24,650원(정가 26,500원→7% 할인·로켓배송·상품평 51개) · 카드뉴스 5장(4:5 원본 1080×1350) · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · 캡션 1197자 18줄(문단 8개 유지)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200",
        "time": "08:30",
        "url": "https://www.instagram.com/jiy4_7/p/DhOqbjkkxH6/"
    }
]
ig['note'] = (
    ig['note'] + " · 08:30 1번 허경환 결혼·2세 카드뉴스 5장 게시(원본 비율·AI 레이블 OFF·FB 공유 OFF·캡션 1197자 18줄·해시태그 10·프로필 링크 안내) · 인포크링크 2번째(쟈니베어 핫팩 아래·스윗브릿지 위)에 아가방 신생아 선물 세트 24,650원 카드 추가(link_id 8978888·썸네일 1080×1080·공개 ON·고정 안 함, 기존 카드 순서 유지) · 쿠팡 파트너스 간편 링크 jFWVNqvZTw(302 → lptag=AF2131179·itemId=27545908300) · 쿠팡 상품 페이지 403 차단으로 가격은 로우차트 12-21 기준(정가 26,500원→7% 24,650원·로켓배송·상품평 51개)"
)

th = [c for c in d['channels'] if c['id'] == 'threads'][0]
th['badge'] = '3'
th['items'] = th['items'] + [
    {
        "account": "@wjddlfdid",
        "brief": "허경환 결혼·2세 깜짝 발표(12.21 자필 편지) · 제휴 아가방 신생아용 선물용 매니바디수트 + 모자 + 포장 세트 + 쇼핑백 24,650원(정가 26,500원→7% 할인·로켓배송·상품평 51개) · 카드뉴스 5장(4:5) · 사진 5장 먼저 첨부 → 본문 429자 5문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요\") → 첫 댓글에 단축 링크(jFWVNqvZTw)+쿠팡 파트너스 대가성 문구(쿠팡 상품 카드 노출) · 비로그인 HTTP 200",
        "time": "08:34",
        "url": "https://www.threads.com/@wjddlfdid/post/DhOq4caErjq"
    }
]
th['note'] = (
    th['note'] + " · 08:34 @wjddlfdid 1번 허경환 결혼·2세 카드뉴스 5장 → 본문 429자 5문단 → 첫 댓글 단축 링크+대가성 문구(쿠팡 상품 카드 노출, https://www.threads.com/@wjddlfdid/post/DhOq-P6ErMl) · 비로그인 200 확인"
)

lines = d['bubble']['lines']
lines[1] = lines[1].replace('오늘 <b>4건</b> 발행', '오늘 <b>6건</b> 발행')
new_line = (
    "08:34 <b>08시 15분 1번 연예 카드뉴스</b> — <b>허경환 결혼·2세 깜짝 발표</b>"
    "(12.21 인스타그램 자필 편지·예비 신부 연하 비연예인·내년 상반기 결혼식 계획·전날 '핑계고 시상식' 최우수상) · 5장 4:5 · 제휴 "
    "<b>아가방 신생아 선물용 매니바디수트 + 모자 + 포장 세트</b> 24,650원(정가 26,500원→7% 할인·로켓배송·상품평 51개) · "
    "인스타 1번 + 스레드 @wjddlfdid(첫 댓글 링크) · 인포크링크 2번째 · 오늘 <b>6건</b> 발행,"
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
print('bubble lines:', len(d['bubble']['lines']))
for i, l in enumerate(d['bubble']['lines']):
    print(i, l[:140])
