import json

path = 'data.json'
d = json.load(open(path, encoding='utf-8'))

d['updated'] = '2026-12-21T09:00:00+09:00'

for s in d['summary']:
    if s['label'] == '오늘 발행':
        s['value'] = '8'

ig = [c for c in d['channels'] if c['id'] == 'instagram'][0]
ig['badge'] = '4'
ig['items'] = ig['items'] + [
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": "08시 15분 2번 잇템 카드뉴스 — 가수 비비(BIBI)의 금목서 향수(12.19 코스모폴리탄 '셀럽들의 향수'·유튜브 '비비 PICK', 길에서 맡은 향이 좋아 직접 물어봐 산 향수·향따 후 쿠팡 구매) · 아뜰리에페이 오스만투스 러브 30ml 34,440원(정가 64,000원→46% 할인·로켓배송·[본사 판매], 쿠팡 리뷰 57개 4.5점) · 카드뉴스 5장(4:5 원본 1080×1350) · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · 캡션 571자 12줄(문단 5개 유지)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200",
        "time": "08:53",
        "url": "https://www.instagram.com/p/DhMIJhUktf8/"
    }
]
ig['note'] = (
    ig['note'] + " · 08:53 2번 가수 비비 '금목서 향수' 카드뉴스 5장 게시(원본 비율·AI 레이블 OFF·FB 공유 OFF·캡션 571자·해시태그 10·프로필 링크 안내) · 인포크링크 3번째(1번 핑계고 아래)에 아뜰리에페이 오스만투스 러브 30ml 34,440원 카드 추가(썸네일 1080×1080·공개 ON·고정 안 함, 상단 세타필 고정 유지) · 쿠팡 파트너스 개별 링크 생성은 판매자 요청 제한 → 검색결과 URL 간편 링크(jEjWc01rum)로 대체"
)

th = [c for c in d['channels'] if c['id'] == 'threads'][0]
th['badge'] = '4'
th['items'] = th['items'] + [
    {
        "account": "@wjddlfdid47",
        "brief": "가수 비비(BIBI)의 금목서 향수(아뜰리에페이 오스만투스 러브 30ml·34,440원·로켓배송) 카드뉴스 5장(4:5) · 사진 5장 먼저 첨부 → 본문 341자 5문단(링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요\") → 첫 댓글 단축 링크(jEjWc01rum)+대가성 문구(쿠팡 검색 링크 카드 노출) · 비로그인 HTTP 200",
        "time": "08:56",
        "url": "https://www.threads.com/@wjddlfdid47/post/DhMIgt8kz6H"
    }
]
th['note'] = (
    th['note'] + " · 08:56 2번 @wjddlfdid47 가수 비비 '금목서 향수' 카드뉴스 5장 → 본문 341자 5문단 → 첫 댓글 단축 링크+대가성 문구(쿠팡 검색 링크 카드 노출) · 비로그인 200 확인"
)

lines = d['bubble']['lines']
lines[2] = lines[2].replace('오늘 <b>6건</b> 발행', '오늘 <b>6건</b> 발행,')
new_line = (
    "08:56 <b>08시 15분 2번 잇템 카드뉴스</b> — <b>가수 비비(BIBI)의 금목서 향수</b>, 아뜰리에페이 오스만투스 러브 30ml"
    "(금목서향 플로럴·12.19 코스모폴리탄 '셀럽들의 향수'·유튜브 '비비 PICK') · 5장 4:5 · 제휴 "
    "<b>아뜰리에페이 오스만투스 러브 30ml</b> 34,440원(46% 할인·로켓배송·[본사 판매], 개별 링크 판매자 제한 → 검색결과 간편 링크 jEjWc01rum) · "
    "인스타 2번 + 스레드 @wjddlfdid47 · 인포크링크 3번째 · 오늘 <b>8건</b> 발행,"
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
    print(i, l[:120])
