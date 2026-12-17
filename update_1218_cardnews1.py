import json

path = 'data.json'
d = json.load(open(path, encoding='utf-8'))

d['updated'] = '2026-12-18T08:40:00+09:00'

for s in d['summary']:
    if s['label'] == '오늘 발행':
        s['value'] = '6'

ig = [c for c in d['channels'] if c['id'] == 'instagram'][0]
ig['badge'] = '3'
ig['items'] = [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": "08:15 정기 연예 제휴 카드뉴스 — 전인화·유동근 KBS2 '신상출시 편스토랑' 350회(3일 요리 파업·무쇠냄비 설거지 꿀팁·아들 유지상 첫 공개) · 5장 4:5 · 제휴 르메이드 무쇠 주물 양수 냄비 20cm 36,030원 · 캡션 1,011자 16줄 · 자르기 원본 · AI 레이블 OFF",
        "time": "08:28",
        "url": "https://www.instagram.com/p/DhEW_3yE7fA/"
    }
] + ig['items']
ig['note'] = (
    "12.18 08:15 정기 1번 카드뉴스 — 전인화·유동근 KBS2 '신상출시 편스토랑' 350회(12.17 방송) \"3일 요리 파업\"·\"여자들은 매일 이렇게 살아\" 무쇠냄비 설거지 꿀팁·방송 최초 아들 유지상 공개 · "
    "제휴 르메이드 인덕션 에나멜 무쇠 주물 양수 냄비 20cm 매트블랙 36,030원(로켓배송·상품평 424개, 단축 링크 https://link.coupang.com/a/jzjsEIhEU8) · "
    "5장 1080×1350(4:5) · 자르기 원본·AI 레이블 OFF·FB 공유 OFF·전체 공개 · 캡션 1,011자 16줄(빈 줄 7 유지)·프로필 링크 안내·단축 링크·대가성 문구·해시태그 10 · "
    "인포크링크 3번째 카드(스프라이트·아리얼 아래) 추가·고정 유지 · 비로그인 HTTP 200 확인 · 유튜브 커뮤니티는 12-14 지시대로 미게시 || " + ig['note']
)

th = [c for c in d['channels'] if c['id'] == 'threads'][0]
th['badge'] = '3'
th['items'] = [
    {
        "account": "@wjddlfdid",
        "brief": "전인화·유동근 '신상출시 편스토랑' 350회 카드뉴스 5장 · 본문 337자 5문단(링크·대가성 문구 없음) · 첫 댓글에 무쇠냄비 단축 링크+대가성 문구(상품 링크 카드 노출)",
        "time": "08:31",
        "url": "https://www.threads.com/@wjddlfdid/post/DhEXUiskulW"
    }
] + th['items']
th['note'] = (
    "12.18 08:15 정기 1번 스레드 — 카드 5장 선첨부 → 본문 337자 5문단(외부 링크·대가성 문구 없이 \"구매 링크는 첫 댓글에 남겨둘게요\") → "
    "첫 댓글 https://www.threads.com/@wjddlfdid/post/DhEXZ9JEhZG 에 단축 링크+쿠팡 파트너스 대가성 문구(상품 링크 카드 노출) · "
    "@wjddlfdid 전환은 인스타 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 · 비로그인 HTTP 200 확인 || " + th['note']
)

d['bubble']['lines'] = [
    "08:28 <b>1번 연예 제휴 카드뉴스</b> — <b>전인화·유동근 '신상출시 편스토랑' 350회</b> 3일 요리 파업·무쇠냄비 설거지 꿀팁·아들 유지상 첫 공개(@jiy4_7 5장·@wjddlfdid 스레드),",
    "제휴 <b>르메이드 인덕션 에나멜 무쇠 주물 양수 냄비 20cm</b> <b>36,030원</b> · 인포크링크 3번째 카드 추가 · 스레드 첫 댓글에 단축 링크,",
    "오늘 <b>6건</b> 발행 · 유튜브 쇼츠·클립 제외"
]

with open(path, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print(d['date'], d['updated'])
print([(s['label'], s['value']) for s in d['summary']])
for c in d['channels']:
    print(c['id'], c['badge'], len(c['items']))
