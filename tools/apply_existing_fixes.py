#!/usr/bin/env python3
"""Apply the agreed fixes (reports/existing-16-review.md, section A) to pages that were already translated on the wiki.
Pages with a draft: patch translated/<Page>.wiki in place (run after build_page.py).
Pages without a draft: copy source/wiki_raw/<Page>.wiki to translated/<Page>.wiki, then patch.
Every fix must match exactly once (or already be applied); otherwise the page is reported and left unwritten.
usage: python3 -I tools/apply_existing_fixes.py   (from u6_translation/)
"""
import json, os, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fixes = json.load(open(os.path.join(root, 'glossary', 'existing_fixes.json'), encoding='utf-8'))
bad = 0
for page, fl in fixes.items():
    dst = os.path.join(root, 'translated', page + '.wiki')
    src = dst if os.path.exists(os.path.join(root, 'drafts', page + '.txt')) else os.path.join(root, 'source', 'wiki_raw', page + '.wiki')
    text = open(src, encoding='utf-8').read()
    ok = True; done = 0
    for old, new in fl:
        n = text.count(old)
        if n == 1:
            text = text.replace(old, new); done += 1
        elif n == 0 and new in text:
            pass
        else:
            print('FAIL %s: %d matches for %r' % (page, n, old[:50])); ok = False
    if ok:
        open(dst, 'w', encoding='utf-8').write(text)
        print('ok %s: applied %d of %d' % (page, done, len(fl)))
    else:
        bad += 1
sys.exit(1 if bad else 0)
