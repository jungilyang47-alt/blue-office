import json

path = 'data.json'
d = json.load(open(path, encoding='utf-8'))

d['updated'] = '2026-12-23T08:44:00+09:00'

for s in d['summary']:
    if s['label'] == '오늘 발행':
        s['value'] = '6'

ig = [c for c in d['channels'] if c['id'] == 'instagram'][0]
ig['badge'] = '3'
ig['items'] = ig['items'] + [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": "08시 15분 1번 연예 카드뉴스 — 에일리·최시훈 합의 이혼(12.22 소속사 A2Z엔터테인먼트 공식 발표·에일리 12.21 팬카페 자필 편지·최시훈 SNS \"누구의 잘못도 아닌\"·2024.08.21 혼인신고·2025.04.20 결혼식·이달 초중순부터 별거) · 제휴 인프라소닉 UFO mini 올인원 방송용 콘덴서 마이크(UFO GX 구즈넥 마이크) 26,900원(관측 최저가·로켓배송·상품평 424개·평점 5.0) · 카드뉴스 5장(4:5 원본 1080×1350) · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · 캡션 1165자 17줄(문단 8개 유지)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200",
        "time": "08:31",
        "url": "https://www.instagram.com/jiy4_7/p/DhRPIBEk9hL/"
    }
]
ig['note'] = (
    ig['note'] + " · 08:31 1번 에일리·최시훈 이혼 카드뉴스 5장 게시(원본 비율·AI 레이블 OFF·FB 공유 OFF·캡션 1165자 17줄·해시태그 10·프로필 링크 안내) · 인포크링크 2번째(센카 퍼펙트 휩 아래·이불 진공 압축팩 위)에 인프라소닉 UFO mini 콘덴서 마이크 26,900원 카드 추가(link_id 9002538·썸네일 1080×1080 ink_1223_1·공개 ON·강조·고정 안 함, 기존 카드 순서 유지) · 쿠팡 파트너스 간편 링크 jHBXPuJOgK(302 → lptag=AF2131179·itemId=23079731600·vendorItemId=90113271757) · 쿠팡 상품 페이지 403 차단으로 가격·상품평은 로우차트 12-23 관측값(관측 최저 26,900원·최고 39,000원·로켓배송·상품평 424개·평점 5.0)"
)

th = [c for c in d['channels'] if c['id'] == 'threads'][0]
th['badge'] = '3'
th['items'] = th['items'] + [
    {
        "account": "@wjddlfdid",
        "brief": "에일리·최시훈 합의 이혼(12.22 공식 발표·자필 편지·별거) · 제휴 인프라소닉 UFO mini 올인원 방송용 콘덴서 마이크 26,900원(관측 최저가·로켓배송·상품평 424개·평점 5.0) · 카드뉴스 5장(4:5) · 사진 5장 먼저 첨부 → 본문 457자 5문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요\") → 첫 댓글에 단축 링크(jHBXPuJOgK)+쿠팡 파트너스 대가성 문구(쿠팡 상품 카드 노출) · 비로그인 HTTP 200",
        "time": "08:34",
        "url": "https://www.threads.com/@wjddlfdid/post/DhRPfRPkqph"
    }
]
th['note'] = (
    th['note'] + " · 08:34 @wjddlfdid 1번 에일리·최시훈 이혼 카드뉴스 5장 → 본문 457자 5문단 → 첫 댓글 단축 링크+대가성 문구(쿠팡 상품 카드 노출, https://www.threads.com/@wjddlfdid/post/DhRPkKFkscY) · 비로그인 200 확인"
)

lines = d['bubble']['lines']
lines[1] = lines[1].replace('오늘 <b>4건</b> 발행', '오늘 <b>6건</b> 발행')
new_line = (
    "08:34 <b>08시 15분 1번 연예 카드뉴스</b> — <b>에일리·최시훈 합의 이혼</b>"
    "(12.22 소속사 공식 발표·에일리 자필 편지·최시훈 \"누구의 잘못도 아닌\"·혼인신고 2년 4개월·이달 초중순부터 별거) · 5장 4:5 · 제휴 "
    "<b>인프라소닉 UFO mini 올인원 방송용 콘덴서 마이크</b> 26,900원(관측 최저가·로켓배송·상품평 424개) · "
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
for i, l in enumerate(d['bubble']['lines']):
    print(i, l[:160])
