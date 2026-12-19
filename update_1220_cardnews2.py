import json

path = 'data.json'
d = json.load(open(path, encoding='utf-8'))

d['updated'] = '2026-12-20T08:59:00+09:00'

for s in d['summary']:
    if s['label'] == '오늘 발행':
        s['value'] = '9'

ig = [c for c in d['channels'] if c['id'] == 'instagram'][0]
ig['badge'] = '4'
ig['items'] = ig['items'] + [
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": "08시 15분 2번 잇템 카드뉴스 — 있지(ITZY) 채령의 사우나 소금크림(12.19 에스콰이어 '셀럽 목욕템 5'·매일경제 11.22 사우나마켓·MBC 전지적 참견 시점 11.21) · 진실이네 빛소금 사우나 소금크림 330g 16,500원 무료배송(같은 브랜드·같은 제품) · 카드뉴스 5장(4:5 원본 1080×1350) · 천일염 기반·오일 무첨가 · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · 캡션 448자 10줄(문단 5 유지)·프로필 링크 안내·대가성 문구·해시태그 10",
        "time": "08:50",
        "url": "https://www.instagram.com/p/DhJjGkjEvcw/"
    }
]
ig['note'] = (
    ig['note'] + " · 08:50 2번 ITZY 채령 '사우나 소금크림' 카드뉴스 5장 게시(원본 비율·AI 레이블 OFF·FB 공유 OFF·캡션 448자·해시태그 10·프로필 링크 안내) · 인포크링크 4번째(1번 잇츠스킨 아래)에 진실이네 빛소금 사우나 소금크림 330g 16,500원 카드 추가(썸네일 1080×1080·공개 ON·고정 안 함, 상단 특가 2종 고정 유지)"
)

th = [c for c in d['channels'] if c['id'] == 'threads'][0]
th['badge'] = '4'
th['items'] = th['items'] + [
    {
        "account": "@wjddlfdid47",
        "brief": "ITZY 채령의 사우나 소금크림(진실이네 빛소금 사우나 소금크림 330g·16,500원) 카드뉴스 5장(4:5) · 사진 5장 먼저 첨부 → 본문 287자 5문단(링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요\") → 첫 댓글 단축 링크(jCEMmqjT4e)+대가성 문구(상품 링크 카드 노출)",
        "time": "08:53",
        "url": "https://www.threads.com/@wjddlfdid47/post/DhJjW3gE539"
    }
]
th['note'] = (
    th['note'] + " · 08:53 2번 @wjddlfdid47 ITZY 채령 '사우나 소금크림' 카드뉴스 5장 → 본문 287자 5문단 → 첫 댓글 단축 링크+대가성 문구(상품 링크 카드 노출) · 비로그인 200 확인"
)

lines = d['bubble']['lines']
lines[-1] = lines[-1].replace('오늘 <b>7건</b> 발행', '오늘 <b>7건</b> 발행,')
lines.append(
    "08:53 <b>08시 15분 2번 잇템 카드뉴스</b> — <b>ITZY 채령의 사우나 소금크림</b>, 진실이네 빛소금 사우나 소금크림 330g(천일염 기반·오일 무첨가) · 5장 4:5 · 제휴 <b>진실이네 빛소금 사우나 소금크림 330g</b> 16,500원(무료배송·같은 제품) · 인스타 2번 + 스레드 @wjddlfdid47 · 인포크링크 4번째 · 오늘 <b>9건</b> 발행"
)

with open(path, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print(d['date'], d['updated'])
print([(s['label'], s['value']) for s in d['summary']])
for c in d['channels']:
    print(c['id'], c['badge'], len(c['items']))
print('bubble lines:', len(d['bubble']['lines']))
