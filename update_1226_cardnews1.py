import json, datetime

path = 'data.json'
d = json.load(open(path, encoding='utf-8'))

d['updated'] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec='seconds')

for s in d['summary']:
    if s['label'] == '오늘 발행':
        s['value'] = '8'

ig = [c for c in d['channels'] if c['id'] == 'instagram'][0]
ig['badge'] = '3'
ig['items'] = ig['items'] + [
    {
        "account": "인스타 1번 jiy4_7",
        "brief": "08시 15분 1번 연예 카드뉴스 — MBC '너의 그라운드' 첫 방송(12.25 · 매주 금·토 밤 9시 50분 · 10부작 · 한효주·공명·성준·김신록 · 1회 시청률 1.6%로 2026 MBC 금토드라마 첫방 최하위 · 통합 실시간검색 최고 1위 12.25 21:35 · 20위권 13시간 25분 · 12.26 08:20 통합 2위·다음 1위) · 제휴 썬버드 올라운드 캐치볼 야구글러브 우투용 2p + 야구공 2p 세트(블랙·1세트) 34,700원(로켓배송·상품평 293개·평점 4.5·로우차트 12.26) · 카드뉴스 5장(4:5 원본 1080×1350) · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · 캡션 1423자 20줄(문단 빈 줄 9 유지)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200",
        "time": "08:43",
        "url": "https://www.instagram.com/jiy4_7/p/DhY_GCQk43d/"
    }
]
ig['note'] = (
    ig['note'] + " · 08:43 1번 '너의 그라운드' 첫 방송 카드뉴스 5장 게시(4:5 원본·AI 레이블 OFF·FB 공유 OFF·캡션 1423자 20줄·해시태그 10·프로필 링크 안내) · 인포크링크 2번째(피지오겔 아래)에 너의 그라운드 첫 방송 · 썬버드 올라운드 캐치볼 야구글러브 우투용 2p + 야구공 2p 세트 34,700원 카드 추가(link_id 9065979·썸네일 1080×1080 ink_1226_1·공개 ON·강조·고정 안 함) · 쿠팡 파트너스 간편 링크 jMAZ1biwtE(302 → lptag=AF2131179·ctag=9500334277·itemId=28302497756·vendorItemId=95255251099) · 쿠팡 상품 페이지 403 차단으로 가격·상품평은 로우차트 12-26 관측값(34,700원·로켓배송·상품평 293개·평점 4.5·관측 최저 31,700원)"
)

th = [c for c in d['channels'] if c['id'] == 'threads'][0]
th['badge'] = '3'
th['items'] = th['items'] + [
    {
        "account": "@wjddlfdid",
        "brief": "MBC '너의 그라운드' 첫 방송(12.25 · 한효주·공명·성준·김신록 · 1회 시청률 1.6% · 통합 실시간검색 최고 1위) · 제휴 썬버드 올라운드 캐치볼 야구글러브 우투용 2p + 야구공 2p 세트 34,700원(로켓배송·상품평 293개·평점 4.5) · 카드뉴스 5장(4:5) · 사진 5장 먼저 첨부 → 본문 487자 5문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요.\") → 첫 댓글에 단축 링크(jMAZ1biwtE)+쿠팡 파트너스 대가성 문구(쿠팡 상품 카드 노출) · 비로그인 HTTP 200",
        "time": "08:48",
        "url": "https://www.threads.com/@wjddlfdid/post/DhY_ntBkhU1"
    }
]
th['note'] = (
    th['note'] + " · 08:48 @wjddlfdid 1번 '너의 그라운드' 첫 방송 카드뉴스 5장 → 본문 487자 5문단 → 첫 댓글 단축 링크+대가성 문구(쿠팡 상품 카드 노출, https://www.threads.com/@wjddlfdid/post/DhY_sD0EpWb) · 비로그인 200 확인"
)

lines = d['bubble']['lines']
for i in range(len(lines)):
    lines[i] = lines[i].replace('오늘 <b>6건</b> 발행', '오늘 <b>8건</b> 발행')
new_line = (
    "08:48 <b>08시 15분 1번 연예 카드뉴스</b> — <b>너의 그라운드 첫 방송</b>"
    "(12.25 · 한효주·공명 · 1회 1.6% · 통합 실검 최고 1위 12.25 21:35) · 5장 4:5 · 제휴 "
    "<b>썬버드 올라운드 캐치볼 야구글러브 우투용 2p + 야구공 2p 세트</b> 34,700원(로켓배송·상품평 293개) · "
    "인스타 1번 + 스레드 @wjddlfdid(첫 댓글 링크) · 인포크링크 2번째 · 오늘 <b>8건</b> 발행,"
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
    print(i, l[:200])
