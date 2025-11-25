import re

class Token:
    def __init__(self, tipo, valor, line=1, col=1):
        self.tipo = tipo
        self.valor = valor
        self.line = line
        self.col = col

    def __repr__(self):
        return f"Token({self.tipo}, '{self.valor}', {self.line}:{self.col})"

def analizador_lexico(codigo):
    patron_token = [
        ("NUM",      r"\d+(\.\d+)?"),
        ("ID",       r"[a-zA-Z_][a-zA-Z0-9_]*"),
        ("ASSIGN",   r"="),
        ("PLUS",     r"\+"),
        ("MINUS",    r"-"),
        ("MULT",     r"\*"),
        ("DIV",      r"/"),
        ("LT",       r"<"),
        ("LE",       r"<="),
        ("GT",       r">"),
        ("GE",       r">="),
        ("EQ",       r"=="),
        ("NE",       r"!="),
        ("AND",      r"&&"),
        ("OR",       r"\|\|"),
        ("NOT",      r"!"),
        ("SEMICOLON", r";"),
        ("COMMA",    r","),
        ("LPAREN",   r"\("),
        ("RPAREN",   r"\)"),
        ("LBRACE",   r"\{"),
        ("RBRACE",   r"\}"),
        ("SPACE",    r"[ \t]+"),
        ("NEWLINE",  r"\n"),
        ("COMMENT",  r"//[^\n]*"),
    ]

    keywords = {
        'int', 'bool', 'if', 'else', 'while', 'print', 
        'true', 'false'
    }

    tokens = []
    line = 1
    col = 1
    pos = 0

    while pos < len(codigo):
        match = None
        for token_type, pattern in patron_token:
            regex = re.compile(pattern)
            match = regex.match(codigo, pos)
            if match:
                text = match.group(0)
                if token_type == "NEWLINE":
                    line += 1
                    col = 1
                elif token_type == "COMMENT":
                    pass  # Ignorar comentarios
                elif token_type != "SPACE":
                    if token_type == "ID" and text in keywords:
                        token_type = text.upper()
                    tokens.append(Token(token_type, text, line, col))
                    col += len(text)
                pos = match.end()
                break
        
        if not match:
            raise SyntaxError(f"Carácter inesperado: '{codigo[pos]}' en línea {line}, columna {col}")
    
    tokens.append(Token("EOF", "", line, col))
    return tokens