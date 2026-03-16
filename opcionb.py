import sys
import ply.lex as lex
import ply.yacc as yacc

# --- DEFINICIÓN DEL LEXER ---
reserved = {
    'auto': 'AUTO',
    'allow-hotplug': 'HOTPLUG',
    'iface': 'IFACE',
    'inet': 'INET',
    'dhcp': 'METHOD',
    'static': 'METHOD',
    'loopback': 'METHOD',
    'address': 'OPTION',
    'netmask': 'OPTION',
    'gateway': 'OPTION'
}

tokens = ['ID', 'IP'] + list(set(reserved.values()))

t_ignore = ' \t'
t_ignore_COMMENT = r'\#.*'

# 1. Función para la IP (Debe ir ANTES del ID para tener máxima prioridad)
def t_IP(t):
    r'\d{1,3}(\.\d{1,3}){3}'
    return t

# 2. Función para el ID (Palabras genéricas)
def t_ID(t):
    r'[a-zA-Z0-9_-]+'
    t.type = reserved.get(t.value, 'ID')
    return t

def t_newline(t):
    r'\n+'
    t.lexer.lineno += t.value.count("\n")

def t_error(t):
    print(f"Caracter ilegal '{t.value[0]}'")
    t.lexer.skip(1)

lexer = lex.lex()

# --- DEFINICIÓN DEL PARSER ---
error_flag = False

def p_config(p):
    '''config : stmt config
              | empty'''
def p_stmt(p):
    '''stmt : AUTO ID
            | HOTPLUG ID
            | IFACE ID INET METHOD options'''
def p_options(p):
    '''options : OPTION IP options
               | empty'''
def p_empty(p):
    'empty :'
    pass

def p_error(p):
    global error_flag
    error_flag = True
    if p:
        print(f"Error sintáctico cerca de '{p.value}'")
    else:
        print("Error sintáctico al final del archivo")

parser = yacc.yacc()

# --- EJECUCIÓN ---
if __name__ == '__main__':
    with open(sys.argv[1], 'r') as f:
        parser.parse(f.read())
        if not error_flag:
            print("¡Opción B completada! PLY analizó el archivo sin errores sintácticos.")