import json, datetime

path = 'data.json'
d = json.load(open(path, encoding='utf-8'))

d['updated'] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec='seconds')

for s in d['summary']:
    if s['label'] == '오늘 발행':
        s['value'] = '10'

ig = [c for c in d['channels'] if c['id'] == 'instagram'][0]
ig['badge'] = '4'
ig['items'] = ig['items'] + [
    {
        "account": "인스타 2번 wjddlfdid47",
        "brief": "09시 2번 잇템 카드뉴스 — 모델·방송인 이시안의 '보라색 샴푸' 츠바키 프리미엄 EX 헤어 폴 케어 & 리페어 샴푸 450ml(까멜리아향 · 정가 20,000원 · 쿠팡 15,410원 로켓배송 · 리뷰 782 · 올리브영 '[이시안 PICK]' 16,000원) · 유튜브 '최종시안' 6.12 '광고 없는 내돈내산' 향기템 영상 02:08 첫 아이템(조회 45만) · 얼루어 코리아 6.29 '찐 애정템' · 12.22 재조명 · 카드뉴스 5장(4:5 원본 1080×1350) · AI 레이블 OFF · FB 공유 OFF · 전체 공개 · 캡션 949자 14줄(문단 빈 줄 6 유지)·프로필 링크 안내·대가성 문구·해시태그 10 · 비로그인 HTTP 200",
        "time": "09:05",
        "url": "https://www.instagram.com/wjddlfdid47/p/DhZBfa_EivF/"
    }
]
ig['note'] = (
    ig['note'] + " · 09:05 2번 '이시안의 보라색 샴푸' 카드뉴스 5장 게시(4:5 원본·AI 레이블 OFF·FB 공유 OFF·캡션 949자 14줄·해시태그 10·프로필 링크 안내) · 인포크링크 3번째(1번 썬버드 아래)에 이시안의 '보라색 샴푸' · 츠바키 프리미엄 EX 헤어 폴 케어 & 리페어 샴푸 450ml (까멜리아향) · 15,410원 카드 추가(link_id 9066232·썸네일 1080×1080 ink_1226_2_sq·공개 ON·강조·고정 안 함) · 쿠팡 파트너스 간편 링크 jMDarhqOHs(302 → lptag=AF2131179·productId 8885607939·itemId 26531146091) · 쿠팡 상품 페이지 403 차단·파트너스 검색 0건으로 가격은 12-25 로우차트 관측값(15,410원·로켓배송·리뷰 782)"
)

th = [c for c in d['channels'] if c['id'] == 'threads'][0]
th['badge'] = '4'
th['items'] = th['items'] + [
    {
        "account": "@wjddlfdid47",
        "brief": "이시안의 '보라색 샴푸' 츠바키 프리미엄 EX 헤어 폴 케어 & 리페어 샴푸 450ml(까멜리아향 · 정가 20,000원 · 쿠팡 15,410원 로켓배송 · 리뷰 782) · 유튜브 '최종시안' 6.12(조회 45만 · '광고 없는 내돈내산') · 얼루어 6.29 · 올리브영 '[이시안 PICK]' · 카드뉴스 5장(4:5) · 사진 5장 먼저 첨부 → 본문 446자 5문단(외부 링크·대가성 문구 없음, \"구매 링크는 첫 댓글에 남겨둘게요.\") → 첫 댓글에 단축 링크(jMDarhqOHs)+쿠팡 파트너스 대가성 문구(쿠팡 상품 카드 노출) · 비로그인 HTTP 200",
        "time": "09:10",
        "url": "https://www.threads.com/@wjddlfdid47/post/DhZCBJMEmZh"
    }
]
th['note'] = (
    th['note'] + " · 09:10 @wjddlfdid47 2번 '이시안의 보라색 샴푸' 카드뉴스 5장 → 본문 446자 5문단 → 첫 댓글 단축 링크+대가성 문구(쿠팡 상품 카드 노출, https://www.threads.com/@wjddlfdid47/post/DhZCBJMEmZh) · 비로그인 200 확인"
)

lines = d['bubble']['lines']
for i in range(len(lines)):
    lines[i] = lines[i].replace('오늘 <b>8건</b> 발행', '오늘 <b>10건</b> 발행')
new_line = (
    "09:05 <b>09시 2번 연예 잇템 카드뉴스</b> — <b>이시안의 '보라색 샴푸'</b>"
    "(츠바키 프리미엄 EX 헤어 폴 케어 & 리페어 샴푸 450ml · 까멜리아향 · 유튜브 '최종시안' 6.12 조회 45만 · 얼루어 6.29) · 5장 4:5 · 제휴 "
    "<b>츠바키 프리미엄 EX 헤어 폴 케어 & 리페어 샴푸 450ml</b> 15,410원(로켓배송·리뷰 782) · "
    "인스타 2번 + 스레드 @wjddlfdid47(첫 댓글 링크) · 인포크링크 3번째 · 오늘 <b>10건</b> 발행,"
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
