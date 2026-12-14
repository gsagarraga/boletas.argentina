"""Cotejo interno por distrito. No verifica la vigencia jurídica."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
page = (root/'index.html').read_text(encoding='utf-8')
table = (root/'tabla.html').read_text(encoding='utf-8')
rows = json.JSONDecoder().raw_decode(table.split('const ROWS = ',1)[1])[0]
pairs = re.findall(r'name:"([^"]+)", cat:"(\w+)"', page)
labels = {'BUP':'bup', 'Partidaria':'partidaria', 'BUE':'electronica'}
expected = {row['provincia']:labels[row['boleta']] for row in rows}
if len(rows)!=24 or len(pairs)!=24 or len(expected)!=24 or dict(pairs)!=expected:
    raise ValueError('Revisar duplicados y diferencias', set(pairs) ^ set(expected.items()))
print('24 jurisdicciones coincidentes')
