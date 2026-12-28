"""번역할 줄을 번호와 함께 보여 준다. [키워드] 는 빨강이 들어갈 자리. 사용: prep_page.py parsed Page [Page...]"""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import u6lib as U
hdr = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'glossary', 'headers.json'), encoding='utf-8'))
for page in sys.argv[2:]:
    L = U.load(sys.argv[1], page); kws = U.page_keywords(L); sec = None
    print('=====', page, '| keywords:', ','.join(kws))
    for r in L:
        if r['kind'] == 'section': sec = r['raw'].strip('= ').lower()
        # 대화 절이 따로 없는 쪽(Lazeena): 첫 대사나 머리말부터는 Introduction 이 아니다
        elif sec == 'introduction' and (r['kind'] in ('kw_header', 'cond_header') or r['raw'].lstrip().startswith('"')): sec = None
        if r['kind'] == 'title': print('%d|T|%s' % (r['n'], r['raw']))
        elif r['kind'] == 'image': print('%d|I|%s' % (r['n'], r['raw']))
        elif r['kind'] in ('kw_header', 'cond_header'):
            c = re.search(r"'''(.+?)'''", r['raw']).group(1)
            auto = hdr['cond_headers'].get(c) if r['kind'] == 'cond_header' else None
            print('%d|%s|%s%s%s' % (r['n'], 'K' if r['kind'] == 'kw_header' else 'C', c, ' => auto:' + auto if auto else '', ' (done)' if 'pair' in r else ''))
        elif r['kind'] in U.CONTENT and r.get('lang') == 'en':
            s = (r['raw'] if sec == 'introduction' else U.mark_red(r['raw'], kws)).replace(U.RED_O, '[').replace(U.SPAN_C, ']').replace('<br>', '')
            print('%d|%s|%s%s' % (r['n'], r['kind'][0], s.strip(), ' (done)' if 'pair' in r else ''))
