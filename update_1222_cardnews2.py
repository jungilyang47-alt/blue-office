import json

path = 'data.json'
d = json.load(open(path, encoding='utf-8'))

d['updated'] = '2026-12-22T09:05:00+09:00'

for s in d['summary']:
    if s['label'] == '오늘 발행':
        s['value'] = '8'

ig = [c for c in d['channels'] if c['id'] == 'instagram'][0]
ig['badge'] = '4'
ig['items'] = ig['items'] + [
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": "08시 15분 2번 잇템 카드뉴스 — 르세라핌 김채원의 '나이트 케어'(12.20 코스모폴리탄 「크림 바르는 법부터 다르다는 송혜교 나이트 케어 추천 3」·폰즈 립앤아이 리무버→클렌징 밀크·폼 이중 세안→냉장 스킨 패드→메디큐브 PDRN 핑크 콜라겐 버블 세럼을 거품이 흡수된 뒤 한 겹 더) · 제휴 메디큐브 PDRN 핑크 콜라겐 버블 세럼 95ml 26,480원(무료배송·일반 배송) · 카드뉴스 5장(4:5 원본 1080×1350) · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · 캡션 645자 14줄(문단 7개 유지)·프로필 링크 안내·단축 링크·대가성 문구·해시태그 10 · 비로그인 HTTP 200",
        "time": "08:55",
        "url": "https://www.instagram.com/wjddlfdid47/p/DhOtFs6koAq/"
    }
]
ig['note'] = (
    ig['note'] + " · 08:55 2번 르세라핌 김채원 나이트 케어(메디큐브 PDRN 핑크 콜라겐 버블 세럼 95ml·26,480원 무료배송) 카드뉴스 5장 게시(원본 비율·AI 레이블 OFF·FB 공유 OFF·캡션 645자 14줄·해시태그 10·프로필 링크 안내) · 인포크링크 3번째(아가방 카드 아래·스윗브릿지 위)에 추가(link_id 8979208·아가방 블록 복제→편집·썸네일 1080×1080·공개 ON·고정 안 함, 기존 카드 순서 유지) · 쿠팡 파트너스 간편 링크 jFYUReLNi8(302 → lptag=AF2131179·itemId 27578186073·vendorItemId 94057798136) · 파트너스 상품 검색 일시 0건 응답으로 상품 URL 직접 입력으로 발급 · 쿠팡 상품 페이지 403 차단으로 가격은 베스트가이드(쿠팡 파트너스 상품 정보) 12-22 기준 26,480원·무료배송(일반 배송)"
)

th = [c for c in d['channels'] if c['id'] == 'threads'][0]
th['badge'] = '4'
th['items'] = th['items'] + [
    {
        "account": "@wjddlfdid47",
        "brief": "르세라핌 김채원의 '나이트 케어'(12.20 코스모폴리탄) · 제휴 메디큐브 PDRN 핑크 콜라겐 버블 세럼 95ml 26,480원(무료배송·일반 배송) · 카드뉴스 5장(4:5) · 사진 5장 먼저 첨부 → 본문 395자 5문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요\") → 첫 댓글에 단축 링크(jFYUReLNi8)+쿠팡 파트너스 대가성 문구(쿠팡 상품 카드 노출) · 비로그인 HTTP 200",
        "time": "08:58",
        "url": "https://www.threads.com/@wjddlfdid47/post/DhOtd8PE8XP"
    }
]
th['note'] = (
    th['note'] + " · 08:58 @wjddlfdid47 2번 김채원 버블 세럼 카드뉴스 5장 → 본문 395자 5문단 → 첫 댓글 단축 링크+대가성 문구(쿠팡 상품 카드 노출, https://www.threads.com/@wjddlfdid47/post/DhOtd8PE8XP) · 비로그인 200 확인"
)

lines = d['bubble']['lines']
lines[1] = lines[1].replace('오늘 <b>6건</b> 발행', '오늘 <b>8건</b> 발행')
lines[2] = lines[2].replace('오늘 <b>6건</b> 발행', '오늘 <b>8건</b> 발행')
new_line = (
    "08:58 <b>08시 15분 2번 잇템 카드뉴스</b> — <b>르세라핌 김채원의 '나이트 케어'</b>"
    "(12.20 코스모폴리탄) · 5장 4:5 · 제휴 <b>메디큐브 PDRN 핑크 콜라겐 버블 세럼 95ml</b> 26,480원(무료배송·일반 배송) · "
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
print('bubble lines:', len(d['bubble']['lines']))
for i, l in enumerate(d['bubble']['lines']):
    print(i, l[:120])
