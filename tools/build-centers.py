# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from centers_data import CENTERS, V, IG, KAKAO

OUT = '/Users/yongho/Projects/bodynox-academy'


KAKAO_ICON = (
    '              <svg class="btn__icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false">\n'
    '                <path fill="currentColor" d="M12 3C6.98 3 2.91 6.2 2.91 10.15c0 2.54 1.69 4.77 4.23 6.03-.19.68-.68 2.47-.78 2.85-.13.48.17.47.37.34.15-.1 2.39-1.62 3.36-2.28.62.09 1.26.14 1.91.14 5.02 0 9.09-3.2 9.09-7.15S17.02 3 12 3Z"/>\n'
    '              </svg>\n')

LINE_ICON = (
    '              <svg class="btn__icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false">\n'
    '                <path fill="currentColor" d="M12 2C6.48 2 2 5.65 2 10.14c0 4.02 3.58 7.39 8.41 8.03.33.07.77.22.88.5.1.25.07.64.03.89l-.14.85c-.04.26-.2.99.87.54 1.07-.45 5.75-3.39 7.85-5.8C21.1 13.66 22 12 22 10.14 22 5.65 17.52 2 12 2Zm-3.7 10.9H6.24a.38.38 0 0 1-.38-.38V8.4c0-.21.17-.38.38-.38.22 0 .39.17.39.38v3.74H8.3c.21 0 .38.17.38.38 0 .21-.17.38-.38.38Zm1.52-.38a.38.38 0 0 1-.39.38.38.38 0 0 1-.38-.38V8.4c0-.21.17-.38.38-.38.22 0 .39.17.39.38v4.12Zm4.96 0a.38.38 0 0 1-.39.38.38.38 0 0 1-.31-.15l-2.11-2.87v2.64a.38.38 0 0 1-.39.38.38.38 0 0 1-.38-.38V8.4c0-.16.11-.31.26-.36a.39.39 0 0 1 .44.14l2.11 2.87V8.4c0-.21.17-.38.39-.38.21 0 .38.17.38.38v4.12Zm3.34-2.44c.22 0 .39.17.39.38 0 .22-.17.39-.39.39h-1.68v1.29h1.68c.22 0 .39.17.39.38 0 .21-.17.38-.39.38h-2.06a.38.38 0 0 1-.39-.38V8.4c0-.21.17-.38.39-.38h2.06c.22 0 .39.17.39.38 0 .22-.17.39-.39.39h-1.68v1.29h1.68Z"/>\n'
    '              </svg>\n')


def jpeg_size(path):
    """외부 라이브러리 없이 JPEG 의 실제 픽셀 크기를 읽는다."""
    import struct
    with open(path, 'rb') as f:
        f.read(2)
        while True:
            b = f.read(1)
            while b and b != b'\xff':
                b = f.read(1)
            m = f.read(1)
            while m == b'\xff':
                m = f.read(1)
            if not m:
                return (1600, 900)
            if m[0] in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                        0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                f.read(3)
                h, w = struct.unpack('>HH', f.read(4))
                return (w, h)
            L = struct.unpack('>H', f.read(2))[0]
            f.read(L - 2)

HEAD = '''<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
  <title>{name} | BODYNOX ACADEMY</title>
  <meta name="description" content="{desc}" />
  <meta name="theme-color" content="#FBF9F7" />
  <link rel="canonical" href="https://bpm.bodynox.com/center-{slug}.html" />

  <!-- Open Graph -->
  <meta property="og:url" content="https://bpm.bodynox.com/center-{slug}.html" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{name} | BODYNOX ACADEMY" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:locale" content="ko_KR" />
  <meta property="og:site_name" content="BODYNOX ACADEMY" />
  <meta property="og:image" content="https://bpm.bodynox.com/assets/img/og-cover.jpg" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="BODYNOX ACADEMY — Bodynox Pilates Method 지도자 교육" />

  <!-- Twitter / X -->
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{name} | BODYNOX ACADEMY" />
  <meta name="twitter:description" content="{desc}" />
  <meta name="twitter:image" content="https://bpm.bodynox.com/assets/img/og-cover.jpg" />

  <!-- Pretendard -->
  <link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin />
  <link
    rel="stylesheet"
    as="style"
    crossorigin
    href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css"
  />

  <link rel="stylesheet" href="./assets/css/style.css?v={V}" />
  <link rel="icon" type="image/png" href="./assets/img/favicon.png" />
  <link rel="apple-touch-icon" href="./assets/img/apple-touch-icon.png" />

  <!-- Google Analytics 4 -->
  <script src="./assets/js/analytics.js?v={V}"></script>
  <script src="./assets/js/engagement.js?v={V}" defer></script>
  <!-- Microsoft Clarity (화면 흐름·히트맵 분석, 입력값은 가려짐) -->
  <script>(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);}})(window,document,"clarity","script","zpbyu46lei");</script>
</head>
<body>

<!-- 국기 아이콘 (SVG 스프라이트) -->
<svg style="position:absolute;width:0;height:0;overflow:hidden" aria-hidden="true" focusable="false">
  <defs>
    <symbol id="flag-kr" viewBox="0 0 30 20">
      <rect width="30" height="20" fill="#fff"/>
      <circle cx="15" cy="10" r="5" fill="#0047A0"/>
      <path d="M10 10a5 5 0 0 1 10 0 2.5 2.5 0 0 1-5 0 2.5 2.5 0 0 0-5 0" fill="#CD2E3A"/>
      <g fill="#000">
        <g transform="translate(4.6,4.6) rotate(-56.3)">
          <rect x="-2.4" y="-1.55" width="4.8" height="0.85"/>
          <rect x="-2.4" y="-0.42" width="4.8" height="0.85"/>
          <rect x="-2.4" y="0.7" width="4.8" height="0.85"/>
        </g>
        <g transform="translate(25.4,15.4) rotate(-56.3)">
          <rect x="-2.4" y="-1.55" width="2" height="0.85"/><rect x="0.4" y="-1.55" width="2" height="0.85"/>
          <rect x="-2.4" y="-0.42" width="2" height="0.85"/><rect x="0.4" y="-0.42" width="2" height="0.85"/>
          <rect x="-2.4" y="0.7" width="2" height="0.85"/><rect x="0.4" y="0.7" width="2" height="0.85"/>
        </g>
        <g transform="translate(25.4,4.6) rotate(56.3)">
          <rect x="-2.4" y="-1.55" width="2" height="0.85"/><rect x="0.4" y="-1.55" width="2" height="0.85"/>
          <rect x="-2.4" y="-0.42" width="4.8" height="0.85"/>
          <rect x="-2.4" y="0.7" width="2" height="0.85"/><rect x="0.4" y="0.7" width="2" height="0.85"/>
        </g>
        <g transform="translate(4.6,15.4) rotate(56.3)">
          <rect x="-2.4" y="-1.55" width="4.8" height="0.85"/>
          <rect x="-2.4" y="-0.42" width="2" height="0.85"/><rect x="0.4" y="-0.42" width="2" height="0.85"/>
          <rect x="-2.4" y="0.7" width="4.8" height="0.85"/>
        </g>
      </g>
    </symbol>
    <symbol id="flag-th" viewBox="0 0 30 20">
      <rect width="30" height="20" fill="#fff"/>
      <rect width="30" height="3.34" fill="#A51931"/>
      <rect y="6.66" width="30" height="6.68" fill="#2D2A4A"/>
      <rect y="16.66" width="30" height="3.34" fill="#A51931"/>
    </symbol>
    <symbol id="flag-id" viewBox="0 0 30 20">
      <rect width="30" height="10" fill="#CE1126"/>
      <rect y="10" width="30" height="10" fill="#fff"/>
    </symbol>
  </defs>
</svg>

<a class="skip-link" href="#main">본문 바로가기</a>

<!-- ============ HEADER ============ -->
<header class="site-header" id="siteHeader">
  <div class="container header__inner">
    <a class="logo" href="./index.html" aria-label="바디녹스 아카데미 홈">
      <img class="logo__img" src="./assets/img/bpm-mark.png"
           alt="" width="230" height="222" aria-hidden="true" />
      <span class="logo__text">
        <span class="logo__mark">BODYNOX</span>
        <span class="logo__sub">ACADEMY</span>
      </span>
    </a>

    <nav class="nav" id="nav" aria-label="주요 메뉴">
      <ul class="nav__list">
        <li><a href="./index.html#schedule">모집 일정</a></li>
        <li><a href="./index.html#subscription">월 구독</a></li>
        <li><a href="./index.html#courses">교육 과정</a></li>
        <li><a href="./index.html#instructors">강사진</a></li>
        <li><a href="./index.html#centers">교육센터</a></li>
      </ul>
      <a class="btn btn--sm btn--primary nav__cta" href="./apply.html">교육 신청</a>
    </nav>

    <button class="nav-toggle" id="navToggle" aria-expanded="false" aria-controls="nav" aria-label="메뉴 열기">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>

<main id="main">
'''

FOOT = '''</main>

<!-- ============ FOOTER ============ -->
<footer class="site-footer">
  <div class="container footer__inner">
    <div class="footer__brand">
      <img class="footer__logo" src="./assets/img/bpm-logo.png"
           alt="BPM 바디녹스 필라테스 메소드 로고" width="650" height="291" />
      <p class="footer__brand-name">
        <span class="logo__mark">BODYNOX</span>
        <span class="logo__sub">ACADEMY</span>
      </p>
      <p class="footer__tagline">월 구독형 필라테스 지도자 교육 · BPM CURRICULUM</p>
    </div>
    <nav class="footer__nav" aria-label="푸터 메뉴">
      <a href="./index.html#schedule">모집 일정</a>
      <a href="./index.html#courses">교육 과정</a>
      <a href="./index.html#centers">교육센터</a>
      <a href="./apply.html">교육 신청</a>
      <a href="./privacy.html">개인정보처리방침</a>
      <a class="ig-link ig-link--footer" href="{IG}" target="_blank" rel="noopener noreferrer" aria-label="바디녹스 아카데미 인스타그램"><svg class="ig-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 2.16c3.2 0 3.58.01 4.85.07 1.17.05 1.8.25 2.23.41.56.22.96.48 1.38.9.42.42.68.82.9 1.38.16.42.36 1.06.41 2.23.06 1.27.07 1.65.07 4.85s-.01 3.58-.07 4.85c-.06 1.17-.26 1.8-.42 2.23-.22.56-.48.96-.9 1.38-.42.42-.82.68-1.38.9-.42.16-1.07.36-2.24.41-1.27.06-1.65.07-4.86.07s-3.59-.01-4.86-.07c-1.17-.06-1.82-.26-2.24-.42-.57-.22-.96-.48-1.38-.9-.42-.42-.69-.82-.9-1.38-.16-.42-.36-1.07-.42-2.24-.04-1.26-.06-1.65-.06-4.84s.02-3.59.06-4.86c.06-1.17.26-1.81.42-2.23.21-.57.48-.96.9-1.38.42-.42.81-.69 1.38-.9.42-.17 1.05-.36 2.22-.42C8.42 2.18 8.8 2.16 12 2.16zM12 0C8.74 0 8.33.01 7.05.07 5.78.13 4.91.33 4.14.63c-.79.31-1.46.72-2.13 1.38S.94 3.35.63 4.14C.33 4.91.13 5.78.07 7.05.01 8.33 0 8.74 0 12s.01 3.67.07 4.95c.06 1.28.26 2.15.56 2.91.31.79.72 1.46 1.38 2.13.67.67 1.34 1.08 2.13 1.38.77.3 1.64.5 2.91.56C8.33 23.99 8.74 24 12 24s3.67-.01 4.95-.07c1.28-.06 2.15-.26 2.91-.56.79-.31 1.46-.72 2.13-1.38.67-.67 1.08-1.34 1.38-2.13.3-.77.5-1.64.56-2.91.06-1.28.07-1.69.07-4.95s-.01-3.67-.07-4.95c-.06-1.28-.26-2.15-.56-2.91-.31-.79-.72-1.46-1.38-2.13-.67-.67-1.34-1.08-2.13-1.38-.77-.3-1.64-.5-2.91-.56C15.67.01 15.26 0 12 0zm0 5.84A6.16 6.16 0 1 0 12 18.16 6.16 6.16 0 0 0 12 5.84zM12 16a4 4 0 1 1 0-8 4 4 0 0 1 0 8zm7.85-10.4a1.44 1.44 0 1 1-2.88 0 1.44 1.44 0 0 1 2.88 0z"/></svg></a>
    </nav>
    <div class="footer__biz">
      <p>
        <strong>(주)바디녹스인터내셔널</strong>
        <span>대표 임용호</span>
        <span>사업자등록번호 884-81-01065</span>
      </p>
      <p>
        <span>서울특별시 용산구 한강대로 366, 남산트윈시티 B동 1층 105호</span>
        <span>교육문의 <a href="tel:01023644499">010-2364-4499</a></span>
      </p>
    </div>
    <p class="footer__copy">
      &copy; <span id="year">2026</span> BODYNOX ACADEMY. All rights reserved.
    </p>
  </div>
</footer>

<script src="./assets/js/main.js?v={V}" defer></script>
</body>
</html>
'''.replace('{IG}', IG)


PRACTICE_SECTION = """
  <!-- ============ 연습 공간 ============ -->
  <section class="section section--tint" id="practice">
    <div class="container">
      <div class="section__head reveal">
        <p class="eyebrow">WHY IT MATTERS</p>
        <h2 class="section__title">
          300시간을 채울 공간이<br />
          이미 준비되어 있습니다
        </h2>
        <p class="section__desc">
          BPM 지도자 과정은 총 450시간입니다. 강의 16일(128시간)을 빼면
          나머지는 관찰하고, 스스로 연습하고, 직접 가르치며 채워야 하는 시간입니다.
          많은 교육생이 이 시간 앞에서 막힙니다 &mdash; 연습할 기구가 없기 때문입니다.
          광화문센터는 그 문제를 처음부터 없앱니다.
        </p>
      </div>

      <div class="grid grid--2">
        <article class="feature reveal">
          <span class="feature__num">01</span>
          <h3 class="feature__title">로그북을 채우는 공간</h3>
          <p>
            관찰 100시간 · 자가연습 100시간 · 티칭연습 100시간.
            자격 발급에 반드시 필요한 이 시간을 기구가 모두 갖춰진 공간에서 채웁니다.
            기구를 빌리러 다니거나, 연습할 곳을 찾아 헤맬 필요가 없습니다.
          </p>
        </article>
        <article class="feature reveal">
          <span class="feature__num">02</span>
          <h3 class="feature__title">광화문 한복판, 퇴근길에</h3>
          <p>
            세종대로 서울파이낸스센터 지하 1층입니다.
            시청 · 광화문 업무지구 중심이라 퇴근 후 들르기 쉽고,
            직장을 다니면서 과정을 소화하는 교육생에게 이동 시간이 곧 연습 시간이 됩니다.
          </p>
        </article>
        <article class="feature reveal">
          <span class="feature__num">03</span>
          <h3 class="feature__title">피트니스 센터 안에서</h3>
          <p>
            버핏그라운드 피트니스 센터 내부에 있습니다.
            필라테스 기구 연습과 웨이트 · 유산소 운동을 한 공간에서 이어서 할 수 있어,
            지도자로서 자기 몸을 만드는 시간까지 함께 챙길 수 있습니다.
          </p>
        </article>
        <article class="feature reveal">
          <span class="feature__num">04</span>
          <h3 class="feature__title">동료와 함께 티칭 연습</h3>
          <p>
            티칭 100시간은 혼자 채울 수 없습니다.
            같은 기수 동료와 팀을 이뤄 서로 가르치고 피드백하는 연습을 하기에
            충분한 공간과 기구가 마련되어 있습니다.
          </p>
        </article>
      </div>

      <div class="callout callout--accent reveal">
        <h3 class="callout__title">이용에 추가 비용이 없습니다</h3>
        <p>
          월 구독료 외에 별도 이용료가 없습니다. 운영시간 내에 이용 규칙만
          지켜주시면 교육 기간 내내 자유롭게 사용하실 수 있습니다.
          <span class="callout__sub">운영시간과 이용 방법은 아래 연락처로 문의해 주세요.</span>
        </p>
      </div>
    </div>
  </section>
"""


SITE = 'https://bpm.bodynox.com'


def ld(c, name, desc):
    """센터 페이지 구조화 데이터 — 주소를 아는 센터만 LocalBusiness 로 표기"""
    import json
    out = []
    addr = (c.get('address') or '').split('<')[0].strip()
    if addr:
        biz = {
            "@context": "https://schema.org",
            "@type": "SportsActivityLocation",
            "name": name,
            "description": desc,
            "url": '%s/center-%s.html' % (SITE, c['slug']),
            "image": SITE + "/assets/img/center-%s.jpg" % c['slug'],
            "address": {"@type": "PostalAddress", "streetAddress": addr,
                        "addressCountry": {'kr': 'KR', 'th': 'TH', 'id': 'ID'}[c['flag']]},
            "parentOrganization": {"@id": SITE + "/#organization"},
        }
        if c.get('phone'):
            biz["telephone"] = c.get('tel') or c['phone']
        out.append(biz)
    out.append({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "홈", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "교육센터", "item": SITE + "/#centers"},
            {"@type": "ListItem", "position": 3, "name": name},
        ],
    })
    blob = '\n'.join(
        '  <script type="application/ld+json">\n  %s\n  </script>' %
        json.dumps(o, ensure_ascii=False, indent=2).replace('\n', '\n  ')
        for o in out)
    return '\n  <!-- 구조화 데이터 -->\n' + blob + '\n'


def master_box(c, m, i):
    slug = c['slug']
    n = i + 1
    if m['name']:
        photo = ('        <img class="mbox__photo" src="./assets/img/%s?v=%s"\n'
                 '             alt="%s %s" width="900" height="1200" loading="lazy" decoding="async" />\n'
                 % (m['photo'], V, m['name'], m['role']))
        role = ' <span class="instructor__role">%s</span>' % m['role'] if m['role'] else ''
        head = '        <h3 class="mbox__name">%s%s</h3>\n' % (m['name'], role)
        field = '        <p class="mbox__field">%s</p>\n' % m['field'] if m['field'] else ''
        career = ('        <ul class="mbox__career">\n'
                  + ''.join('          <li>%s</li>\n' % x for x in m['career'])
                  + '        </ul>\n')
    else:
        photo = ('        <div class="photo-slot photo-slot--portrait">\n'
                 '          <span class="photo-slot__label">마스터 강사 사진</span>\n'
                 '          <span class="photo-slot__hint">assets/img/master-%s-%d.jpg</span>\n'
                 '        </div>\n' % (slug, n))
        head = '        <h3 class="mbox__name mbox__name--empty">마스터 강사 %d</h3>\n' % n
        field = ''
        career = ('        <ul class="mbox__career">\n'
                  '          <li class="mbox__todo">경력 사항 준비 중</li>\n'
                  '        </ul>\n')

    if m.get('intro'):
        # 줄바꿈으로 구분된 여러 문단을 각각 <p> 로 낸다
        paras = [x.strip() for x in m['intro'].strip().split('\n') if x.strip()]
        intro = ''.join('        <p class="mbox__intro">%s</p>\n' % x for x in paras)
    else:
        # 소개글이 없으면 '준비 중' 문구를 노출하지 않고 통째로 비운다
        intro = '        <!-- 마스터 강사 소개글 — 500자 이내로 작성하면 여기에 표시됩니다 -->\n'

    return ('      <article class="mbox reveal">\n'
            + photo
            + '        <div class="mbox__body">\n'
            + head + field + career + intro
            + '        </div>\n'
            + '      </article>\n')


def build(c):
    slug, name = c['slug'], c['name']
    desc = c.get('seo') or ('%s — BPM 지도자 교육이 진행되는 바디녹스 아카데미 교육센터입니다.' % name)
    s = HEAD.format(name=name, desc=desc, slug=slug, V=V)
    if c.get('hidden'):
        # 자료가 준비되지 않은 센터 — 목록·사이트맵에서 빼고 색인도 막는다
        s = s.replace('<meta name="theme-color"',
                      '<meta name="robots" content="noindex, nofollow" />\n  <meta name="theme-color"', 1)
    s = s.replace('</head>', ld(c, name, desc) + '</head>', 1)

    # ── 상단 ──
    s += '''
  <!-- ============ 센터 개요 ============ -->
  <section class="subhero subhero--narrow">
    <div class="container">
      <a class="backlink" href="./index.html#centers">
        <span aria-hidden="true">←</span> 교육센터 목록으로 돌아가기
      </a>

      <div class="apply-head reveal">
        <p class="eyebrow">{eyebrow}</p>
        <h1 class="subhero__title">
          <svg class="flag flag--title" role="img" aria-label="{country}"><use href="#flag-{flag}"/></svg>{name}
        </h1>
        <p class="subhero__lead">{lead}</p>
      </div>
    </div>
  </section>
'''.format(
        eyebrow='PRACTICE SPACE' if c.get('practice') else 'BPM CENTER',
        country=c['country'], flag=c['flag'], name=name,
        lead=('연습 공간의 확장 &mdash; 교육생이 자유롭게 연습할 수 있는 전용 공간입니다.'
              if c.get('practice')
              else c['note'] + ' · BPM 커리큘럼으로 동일하게 진행됩니다.'))

    if c.get('practice'):
        s += PRACTICE_SECTION
    else:
        s += '''
  <!-- ============ 마스터 강사 ============ -->
  <section class="section section--tint" id="masters">
    <div class="container">
      <div class="section__head reveal">
        <p class="eyebrow">MASTER INSTRUCTOR</p>
        <h2 class="section__title">마스터 강사</h2>
        <p class="section__desc">이 센터의 교육을 직접 담당하는 마스터 강사입니다.</p>
      </div>

      <div class="mboxes mboxes--%d">
''' % len(c['masters'])

        for i, m in enumerate(c['masters']):
            s += master_box(c, m, i)

        s += '''      </div>
    </div>
  </section>
'''

    s += '''
  <!-- ============ 스튜디오 사진 ============ -->
  <section class="section" id="studio">
    <div class="container">
      <div class="section__head reveal">
        <p class="eyebrow">STUDIO</p>
        <h2 class="section__title">스튜디오 둘러보기</h2>
        <p class="section__desc">좌우 화살표나 아래 점을 눌러 사진을 넘겨보세요.</p>
      </div>

      <div class="pslider reveal" data-slider aria-roledescription="carousel" aria-label="{name} 스튜디오 사진">
        <div class="pslider__viewport">
          <div class="pslider__track" data-slider-track>
'''.format(name=name)

    # 실제 사진이 assets/img 에 있으면 <img>, 없으면 사진 자리
    shown = 0
    for i in range(1, c['photos'] + 1):
        fname = 'studio-%s-%02d.jpg' % (c['slug'], i)
        fpath = os.path.join(OUT, 'assets', 'img', fname)
        if os.path.exists(fpath):
            shown += 1
            lazy = '' if shown == 1 else ' loading="lazy"'
            w, h = jpeg_size(fpath)
            cls = 'pslider__slide' + ('' if w >= h else ' pslider__slide--portrait')
            s += ('            <figure class="%s">\n'
                  '              <img src="./assets/img/%s?v=%s"\n'
                  '                   alt="%s 스튜디오 %d"\n'
                  '                   width="%d" height="%d"%s decoding="async" />\n'
                  '            </figure>\n' % (cls, fname, V, c['name'], i, w, h, lazy))
    if shown == 0:
        for i in range(1, c['photos'] + 1):
            s += ('            <figure class="pslider__slide">\n'
                  '              <div class="photo-slot photo-slot--wide">\n'
                  '                <span class="photo-slot__label">스튜디오 사진 %d</span>\n'
                  '                <span class="photo-slot__hint">assets/img/studio-%s-%02d.jpg</span>\n'
                  '              </div>\n'
                  '            </figure>\n' % (i, c['slug'], i))

    kind, url = c.get('chat') or ('kakao', KAKAO)
    if kind == 'line':
        chat = ('            <a class="btn btn--line" href="%s" target="_blank" rel="noopener noreferrer">\n'
                '%s              LINE 채팅\n'
                '            </a>' % (url, LINE_ICON))
    else:
        chat = ('            <a class="btn btn--kakao" href="%s" target="_blank" rel="noopener noreferrer">\n'
                '%s              채팅 문의\n'
                '            </a>' % (url, KAKAO_ICON))

    addr = c['address'] or '<span class="td-empty">추후 공지</span>'
    if c['phone']:
        href = c.get('tel') or c['phone'].replace('-', '')
        tel = '<a href="tel:%s">%s</a>' % (href, c['phone'])
    else:
        tel = '<span class="td-empty">추후 공지</span>'

    s += '''          </div>
        </div>
        <button class="pslider__nav pslider__nav--prev" type="button" data-slider-prev aria-label="이전 사진">
          <span aria-hidden="true">‹</span>
        </button>
        <button class="pslider__nav pslider__nav--next" type="button" data-slider-next aria-label="다음 사진">
          <span aria-hidden="true">›</span>
        </button>
        <div class="pslider__dots" data-slider-dots role="tablist" aria-label="사진 선택"></div>
      </div>
    </div>
  </section>

  <!-- ============ 센터 정보 ============ -->
  <section class="section section--dark" id="info">
    <div class="container">
      <div class="split">
        <div class="reveal">
          <p class="eyebrow">CONTACT</p>
          <h2 class="section__title">오시는 길 · 문의</h2>
          <dl class="cinfo">
            <div><dt>주소</dt><dd>{addr}</dd></div>
            <div><dt>연락처</dt><dd>{tel}</dd></div>
          </dl>
        </div>

        <div class="reveal">
          <h3 class="career__aside-title">바로 연결</h3>
          <div class="cinfo__actions">
{CHAT}
            <a class="btn btn--outline-light" href="{IG}" target="_blank" rel="noopener noreferrer">
              <svg class="btn__icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 2.16c3.2 0 3.58.01 4.85.07 1.17.05 1.8.25 2.23.41.56.22.96.48 1.38.9.42.42.68.82.9 1.38.16.42.36 1.06.41 2.23.06 1.27.07 1.65.07 4.85s-.01 3.58-.07 4.85c-.06 1.17-.26 1.8-.42 2.23-.22.56-.48.96-.9 1.38-.42.42-.82.68-1.38.9-.42.16-1.07.36-2.24.41-1.27.06-1.65.07-4.86.07s-3.59-.01-4.86-.07c-1.17-.06-1.82-.26-2.24-.42-.57-.22-.96-.48-1.38-.9-.42-.42-.69-.82-.9-1.38-.16-.42-.36-1.07-.42-2.24-.04-1.26-.06-1.65-.06-4.84s.02-3.59.06-4.86c.06-1.17.26-1.81.42-2.23.21-.57.48-.96.9-1.38.42-.42.81-.69 1.38-.9.42-.17 1.05-.36 2.22-.42C8.42 2.18 8.8 2.16 12 2.16zM12 0C8.74 0 8.33.01 7.05.07 5.78.13 4.91.33 4.14.63c-.79.31-1.46.72-2.13 1.38S.94 3.35.63 4.14C.33 4.91.13 5.78.07 7.05.01 8.33 0 8.74 0 12s.01 3.67.07 4.95c.06 1.28.26 2.15.56 2.91.31.79.72 1.46 1.38 2.13.67.67 1.34 1.08 2.13 1.38.77.3 1.64.5 2.91.56C8.33 23.99 8.74 24 12 24s3.67-.01 4.95-.07c1.28-.06 2.15-.26 2.91-.56.79-.31 1.46-.72 2.13-1.38.67-.67 1.08-1.34 1.38-2.13.3-.77.5-1.64.56-2.91.06-1.28.07-1.69.07-4.95s-.01-3.67-.07-4.95c-.06-1.28-.26-2.15-.56-2.91-.31-.79-.72-1.46-1.38-2.13-.67-.67-1.34-1.08-2.13-1.38-.77-.3-1.64-.5-2.91-.56C15.67.01 15.26 0 12 0zm0 5.84A6.16 6.16 0 1 0 12 18.16 6.16 6.16 0 0 0 12 5.84zM12 16a4 4 0 1 1 0-8 4 4 0 0 1 0 8zm7.85-10.4a1.44 1.44 0 1 1-2.88 0 1.44 1.44 0 0 1 2.88 0z"/></svg>
              인스타그램
            </a>
            <a class="btn btn--light" href="./index.html#schedule">교육일정 보기</a>
          </div>
        </div>
      </div>
    </div>
  </section>
'''.format(addr=addr, tel=tel, CHAT=chat, IG=IG)

    s += FOOT.replace('{V}', V)
    path = os.path.join(OUT, 'center-%s.html' % slug)
    open(path, 'w', encoding='utf-8').write(s)
    return path

for c in CENTERS:
    print('생성:', os.path.basename(build(c)))
