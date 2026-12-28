"""translated 파일에서 영어/한국어 짝을 간략히 보여 준다(빨강=[..], 파랑={..})."""
import sys, re
t = open(sys.argv[1], encoding='utf-8').read()
t = t.replace('<span style="color:red">', '[').replace('<span style="color:blue">', '{')
t = re.sub(r'\[([^\[\]{}]*?)</span>', r'[\1]', t); t = re.sub(r'\{([^{}]*?)</span>', r'{\1}', t)
L = [l for l in t.split('\n') if l.strip()]
lim = int(sys.argv[2]) if len(sys.argv) > 2 else 10**6
for i, l in enumerate(L[:lim]): print(l)
