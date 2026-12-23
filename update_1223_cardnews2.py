import json

path = 'data.json'
d = json.load(open(path, encoding='utf-8'))

d['updated'] = '2026-12-23T09:12:00+09:00'

for s in d['summary']:
    if s['label'] == '오늘 발행':
        s['value'] = '8'

ig = [c for c in d['channels'] if c['id'] == 'instagram'][0]
ig['badge'] = '4'
ig['items'] = ig['items'] + [
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": "08시 15분 2번 잇템 카드뉴스 — 배우 기은세의 도쿄 여행룩(12.22 패션엔 「기은세, 동네 마실 가듯! 2박 3일 도쿄 여행도 숏패딩 하나로 끝 꾸안꾸 여행룩」 · 12.21 인스타 '3일 내내 입고 다닌 내 패딩' · 휠라 에어플로우 여성 헤비다운 FS264DJ01F015 125 화이트/샌드화이트 아이보리 279,000원 · 아이보리 숏패딩+같은 톤 이너+그레이 조거팬츠·핑크 비니) · 제휴 쿠팡엔 같은 라인 F014(10D 립스탑·4컬러) 279,000원 무료배송(12-10 기록) — 기은세가 입은 125(F015·20D)와 컬러·소재가 다른 같은 라인 제품임을 카드·캡션에 명시 · 카드뉴스 5장(4:5 원본 1080×1350) · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · 캡션 987자 16줄(문단 7개 유지)·프로필 링크 안내·단축 링크·대가성 문구·해시태그 10 · 비로그인 HTTP 200",
        "time": "08:57",
        "url": "https://www.instagram.com/wjddlfdid47/p/DhRSIHcEhQh/"
    }
]
ig['note'] = (
    ig['note'] + " · 08:57 2번 기은세 에어플로우 숏패딩(휠라 에어플로우 여성 헤비다운 FS264DJ01F015 125) 카드뉴스 5장 게시(원본 비율·AI 레이블 OFF·FB 공유 OFF·캡션 987자 16줄·해시태그 10·프로필 링크 안내) · 인포크링크 3번째(인프라소닉 카드 아래·이불 진공 압축팩 위)에 추가(link_id 9003004·인프라소닉 블록 복제→편집·썸네일 1080×1080 ink_1223_2_sq·공개 ON·고정 안 함, 기존 카드 순서 유지) · 쿠팡 파트너스: 125(F015) 개별 상품 미확인 → 같은 라인 F014(10D·4컬러) 간편 링크 jHDDLxKIy4 발급(302 → lptag=AF2131179·productId 9771084361·itemId 29247074953) · 파트너스 상품 검색 일시 0건 응답으로 상품 URL 직접 입력 · 쿠팡 페이지 403 차단으로 가격·배송은 12-10 블로그의 쿠팡 표시가 279,000원·무료배송 기준(직접 확인 불가), 공식몰·29CM 279,000원"
)

th = [c for c in d['channels'] if c['id'] == 'threads'][0]
th['badge'] = '4'
th['items'] = th['items'] + [
    {
        "account": "@wjddlfdid47",
        "brief": "배우 기은세의 도쿄 여행룩(12.22 패션엔) · 제휴 휠라 에어플로우 여성 헤비다운 F014(10D·4컬러) 279,000원 무료배송(12-10 쿠팡 표시가) — 기은세가 입은 125(F015·20D)와 컬러·소재가 다름 · 카드뉴스 5장(4:5) · 사진 5장 먼저 첨부 → 본문 419자 4문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요\") → 첫 댓글에 단축 링크(jHDDLxKIy4)+쿠팡 파트너스 대가성 문구(쿠팡 상품 카드 노출) · 비로그인 HTTP 200",
        "time": "09:00",
        "url": "https://www.threads.com/@wjddlfdid47/post/DhRShNlk8zG"
    }
]
th['note'] = (
    th['note'] + " · 09:00 @wjddlfdid47 2번 기은세 에어플로우 숏패딩 카드뉴스 5장 → 본문 419자 4문단 → 첫 댓글 단축 링크+대가성 문구(쿠팡 상품 카드 노출, https://www.threads.com/@wjddlfdid47/post/DhRShNlk8zG) · 비로그인 200 확인"
)

lines = d['bubble']['lines']
lines[1] = lines[1].replace('오늘 <b>6건</b> 발행', '오늘 <b>8건</b> 발행')
new_line = (
    "09:00 <b>08시 15분 2번 잇템 카드뉴스</b> — <b>배우 기은세의 도쿄 여행룩</b>"
    "(12.22 패션엔·12.21 인스타) · 5장 4:5 · 제휴 <b>휠라 에어플로우 여성 헤비다운 F014</b>(10D·4컬러) 279,000원 무료배송 — 기은세가 입은 125(F015·20D)와 컬러·소재 다름 · "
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
    print(i, l[:160])
