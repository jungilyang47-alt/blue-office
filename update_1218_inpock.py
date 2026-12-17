import json

path = 'data.json'
d = json.load(open(path, encoding='utf-8'))

d['date'] = '12.18'
d['updated'] = '2026-12-18T07:31:00+09:00'
d['live'] = True

for s in d['summary']:
    if s['label'] == '오늘 발행':
        s['value'] = '4'
    elif s['label'] == '업로드 대기':
        s['value'] = '0'
    elif s['label'] == '임시저장':
        s['value'] = '0'
    elif s['label'] == '가동':
        s['value'] = '4'

ig = [c for c in d['channels'] if c['id'] == 'instagram'][0]
ig['badge'] = '2'
ig['items'] = [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": "07시 인포크링크 특가 릴스 A — 스프라이트 제로 사이다 350ml 24개 · 정가 23,000원 → 47% 11,980원(캔당 499원꼴) · 39.1초 · AI 레이블 OFF",
        "time": "07:22",
        "url": "https://www.instagram.com/jiy4_7/reel/DhEPjGhBngq/"
    },
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": "07시 인포크링크 특가 릴스 B — 아리얼 스트레스 릴리빙 퓨어풀 립앤아이 리무버 패드 30p·55g 5개(모두 150매) · 정가 22,500원 → 55% 10,050원(장당 67원꼴) · 36.9초 · AI 레이블 OFF",
        "time": "07:25",
        "url": "https://www.instagram.com/wjddlfdid47/reel/DhEPxk3RtjQ/"
    },
]
ig['note'] = (
    "12.18 07시 인포크링크 회차 — 상품 A(스프라이트 제로 사이다)는 1번 jiy4_7, 상품 B(아리얼 리무버 패드)는 2번 wjddlfdid47로 서로 다른 제품 릴스 "
    "· 두 릴스 모두 9:16 원본 1080×1920·30fps, AI 레이블 OFF, 캡션에 프로필 링크 안내·제휴 대가성 문구·해시태그 10개, 비로그인 HTTP 200 확인 "
    "· 쿠팡 상품 페이지가 오늘도 '사용권한이 없습니다'(403)로 차단돼 상품평 수·배송 문구는 넣지 않고 파트너스 확인값·계산값만 사용"
)

th = [c for c in d['channels'] if c['id'] == 'threads'][0]
th['badge'] = '2'
th['items'] = [
    {
        "account": "@wjddlfdid",
        "brief": "스프라이트 제로 사이다 350ml 24개 · 정가 23,000원 → 47% 11,980원 · 본문 239자 5문단(링크·대가성 문구 없음) · 첫 댓글에 단축 링크+대가성 문구(상품 링크 카드 노출)",
        "time": "07:27",
        "url": "https://www.threads.com/@wjddlfdid/post/DhEP7rrEg0V"
    },
    {
        "account": "@wjddlfdid47",
        "brief": "아리얼 립앤아이 리무버 패드 30p·55g 5개 · 정가 22,500원 → 55% 10,050원 · 본문 271자 5문단(링크·대가성 문구 없음) · 첫 댓글에 단축 링크+대가성 문구(상품 링크 카드 노출)",
        "time": "07:29",
        "url": "https://www.threads.com/@wjddlfdid47/post/DhEQJe7kvoo"
    },
]
th['note'] = (
    "12.18 07시 회차 — 상품 사진 1장 먼저 첨부 → 본문(외부 링크·대가성 문구 없이 \"구매 링크는 첫 댓글에 남겨둘게요\") → 첫 댓글에 단축 링크+쿠팡 파트너스 대가성 문구 "
    "· @wjddlfdid 전환은 인스타 전환 → 스레드 로그아웃 → threads.com/login 원클릭 로그인 경로로 처리 · 두 게시물 비로그인 HTTP 200 확인"
)

for cid in ('naver', 'video'):
    c = [x for x in d['channels'] if x['id'] == cid][0]
    c['badge'] = '0'
    c['items'] = []
    c['note'] = '12.18 — 오늘 발행 없음' if cid == 'naver' else '12.18 — 오늘 업로드 없음(쇼츠·게시물 제외 유지)'

d['bubble']['lines'] = [
    "07:22 <b>07시 인포크링크 특가 2종</b> — <b>스프라이트 제로 사이다 350ml×24</b> 23,000→<b>47% 11,980원</b>(@jiy4_7 릴스·@wjddlfdid),",
    "<b>아리얼 립앤아이 리무버 패드 30p×5</b> 22,500→<b>55% 10,050원</b>(@wjddlfdid47 릴스·스레드) · 인포크링크 상단 강조·고정 완료,",
    "오늘 <b>4건</b> 발행 · 유튜브 쇼츠·클립 제외"
]

with open(path, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print(d['date'], d['updated'])
print([(s['label'], s['value']) for s in d['summary']])
for c in d['channels']:
    print(c['id'], c['badge'], len(c['items']))
