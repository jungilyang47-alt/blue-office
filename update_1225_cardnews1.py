import json, datetime

path = 'data.json'
d = json.load(open(path, encoding='utf-8'))

d['updated'] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec='seconds')

for s in d['summary']:
    if s['label'] == '오늘 발행':
        s['value'] = '6'

ig = [c for c in d['channels'] if c['id'] == 'instagram'][0]
ig['badge'] = '3'
ig['items'] = ig['items'] + [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": "08시 15분 1번 연예 카드뉴스 — 넷플릭스 '천천히 강렬하게' 파트3 공개(12.25 오후 5시·16~22화 7편 일괄·22부작 완결·극본 노희경·연출 이윤정·송혜교·공유·김설현·차승원·이하늬·펀덱스 12월 3주차 드라마 화제성 1위 27.11%·글로벌 비영어 쇼 2위 300만 시청수) · 제휴 코비 레트로 클래식 블루투스 스피커 라디오(CRF-20B·우드브라운) 26,000원(로켓배송·상품평 1,429개·평점 4.5) · 카드뉴스 5장(4:5 원본 1080×1350) · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · 캡션 1183자 16줄(문단 빈 줄 7 유지)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200",
        "time": "08:30",
        "url": "https://www.instagram.com/jiy4_7/p/DhWYuXIkzkF/"
    }
]
ig['note'] = (
    ig['note'] + " · 08:30 1번 '천천히 강렬하게' 파트3 카드뉴스 5장 게시(원본 비율·AI 레이블 OFF·FB 공유 OFF·캡션 1183자 16줄·해시태그 10·프로필 링크 안내) · 인포크링크 2번째(액츠 퍼펙트 실내건조 액상세제 아래)에 코비 레트로 클래식 블루투스 스피커 라디오 26,000원 카드 추가(link_id 9048411·썸네일 1080×1080 ink_1225_1·공개 ON·강조·고정 안 함) · 쿠팡 파트너스 간편 링크 jKVSj2zoGq(302 → lptag=AF2131179·ctag=8059305636·itemId=22634008744·vendorItemId=89675279396) · 쿠팡 상품 페이지 403 차단으로 가격·상품평은 로우차트 12-25 관측값(26,000원·로켓배송·상품평 1,429개·평점 4.5·관측 최저 20,100원)"
)

th = [c for c in d['channels'] if c['id'] == 'threads'][0]
th['badge'] = '3'
th['items'] = th['items'] + [
    {
        "account": "@wjddlfdid",
        "brief": "'천천히 강렬하게' 파트3 공개(12.25 오후 5시·16~22화 일괄·22부작 완결·펀덱스 드라마 화제성 1위 27.11%·글로벌 비영어 쇼 2위) · 제휴 코비 레트로 클래식 블루투스 스피커 라디오 26,000원(로켓배송·상품평 1,429개·평점 4.5) · 카드뉴스 5장(4:5) · 사진 5장 먼저 첨부 → 본문 498자 5문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요.\") → 첫 댓글에 단축 링크(jKVSj2zoGq)+쿠팡 파트너스 대가성 문구(쿠팡 상품 카드 노출) · 비로그인 HTTP 200",
        "time": "08:33",
        "url": "https://www.threads.com/@wjddlfdid/post/DhWZA39kkrB"
    }
]
th['note'] = (
    th['note'] + " · 08:33 @wjddlfdid 1번 '천천히 강렬하게' 파트3 카드뉴스 5장 → 본문 498자 5문단 → 첫 댓글 단축 링크+대가성 문구(쿠팡 상품 카드 노출, https://www.threads.com/@wjddlfdid/post/DhWZFeVEg3j) · 비로그인 200 확인"
)

lines = d['bubble']['lines']
lines[1] = lines[1].replace('오늘 <b>4건</b> 발행', '오늘 <b>6건</b> 발행')
new_line = (
    "08:33 <b>08시 15분 1번 연예 카드뉴스</b> — <b>천천히 강렬하게 파트3 공개</b>"
    "(12.25 오후 5시·16~22화·22부작 완결·펀덱스 드라마 화제성 1위 27.11%·글로벌 비영어 쇼 2위) · 5장 4:5 · 제휴 "
    "<b>코비 레트로 클래식 블루투스 스피커 라디오</b> 26,000원(로켓배송·상품평 1,429개) · "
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
