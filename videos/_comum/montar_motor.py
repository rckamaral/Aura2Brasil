# Gera o motor comum a partir dos arquivos aprovados do vídeo do Sol.
import ast, shutil
from pathlib import Path
AQUI = Path(__file__).parent; SOL = AQUI.parent/'e-se-o-sol-apagasse/_CLAUDE/tools'
shutil.copy(SOL/'base.py', AQUI/'base.py')
render = (SOL/'render.py').read_text(encoding='utf-8'); cenas = (SOL/'cenas.py').read_text(encoding='utf-8')
ini = render.index("AMARELO = 0xffd83d"); fim = render.index("exec(compile((Path(__file__).parent/'cenas.py')")
quero = {'L', 'Q', 'sol', 'lua', 'noite', 'relogio', 'neve', 'praia', 'flor', 'peixe', 'pinguim'}
extra = '\n\n'.join(ast.get_source_segment(cenas, n) for n in ast.parse(cenas).body if isinstance(n, ast.FunctionDef) and n.name in quero and n.name != 'Q')
cab = render[ini:fim]
cab = cab.replace("def W_(n, palavra, k=0):\n    return [w['start'] for w in T['words'] if w['line'] == n and w['word'].lower().strip('.,:!?') == palavra.lower()][k]",
'''def W_(n, palavra, k=0):
    achadas = [w['start'] for w in T['words'] if w['line'] == n and w['word'].lower().strip('.,:!?') == palavra.lower()]
    if len(achadas) > k: return achadas[k]
    s = T['shots'][n-1]; print('palavra não achada', n, palavra)
    return (s['start']+s['end'])/2''')
(AQUI/'desenhos.py').write_text(cab+extra+"\n\ndef Q(n, p, k=0): return W_(n, p, k)-L(n)\n", encoding='utf-8')
print('ok')
