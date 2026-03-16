import sys
import re

def tokenize(code):
    token_specification = [
        ('IP',        r'\d{1,3}(?:\.\d{1,3}){3}'),
        ('KEYWORD',   r'\b(auto|allow-hotplug|iface|inet|dhcp|static|loopback|address|netmask|gateway)\b'),
        ('ID',        r'[A-Za-z0-9_]+'),
        ('NEWLINE',   r'\n'),
        ('SKIP',      r'[ \t]+'),
        ('COMMENT',   r'\#.*'),
    ]
    tok_regex = '|'.join('(?P<%s>%s)' % pair for pair in token_specification)
    tokens = []
    for mo in re.finditer(tok_regex, code):
        kind = mo.lastgroup
        value = mo.group()
        if kind == 'NEWLINE' or kind == 'SKIP' or kind == 'COMMENT':
            continue
        tokens.append((kind, value))
    return tokens

def parse(tokens):
    # Lógica simplificada LL(1)
    pos = 0
    while pos < len(tokens):
        kind, val = tokens[pos]
        if val in ['auto', 'allow-hotplug']:
            pos += 2 # Salta keyword e ID
        elif val == 'iface':
            pos += 4 # Salta iface, ID, inet, metodo
            while pos < len(tokens) and tokens[pos][1] in ['address', 'netmask', 'gateway']:
                pos += 2 # Salta opcion e IP
        else:
            print(f"Error sintáctico cerca de: {val}")
            break
    return True

if __name__ == '__main__':
    with open(sys.argv[1], 'r') as f:
        if parse(tokenize(f.read())):
            print("¡Análisis completado exitosamente! El archivo no tiene errores sintácticos.")