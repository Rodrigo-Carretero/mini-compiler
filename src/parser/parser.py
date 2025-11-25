class ParserError(Exception):
    pass

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.current_token = self.tokens[0]

    def eat(self, token_type):
        if self.current_token.tipo == token_type:
            self.pos += 1
            if self.pos < len(self.tokens):
                self.current_token = self.tokens[self.pos]
            else:
                self.current_token = None
        else:
            raise ParserError(f"Se esperaba {token_type}, se encontró {self.current_token.tipo}")

    def parse(self):
        return self.program()

    def program(self):
        statements = []
        while self.current_token and self.current_token.tipo != 'EOF':
            if self.current_token.tipo in ['INT', 'BOOL']:
                statements.append(self.var_decl())
            elif self.current_token.tipo == 'ID':
                statements.append(self.assignment())
            elif self.current_token.tipo == 'IF':
                statements.append(self.if_stmt())
            elif self.current_token.tipo == 'WHILE':
                statements.append(self.while_stmt())
            elif self.current_token.tipo == 'PRINT':
                statements.append(self.print_stmt())
            elif self.current_token.tipo == 'LBRACE':
                statements.append(self.block())
            else:
                self.eat(self.current_token.tipo)
        return ('program', statements)

    def var_decl(self):
        tipo = self.current_token.tipo.lower()
        self.eat(self.current_token.tipo)  # INT o BOOL
        name = self.current_token.valor
        self.eat('ID')
        self.eat('SEMICOLON')
        return ('var_decl', name, tipo)

    def assignment(self):
        name = self.current_token.valor
        self.eat('ID')
        self.eat('ASSIGN')
        expr = self.expression()
        self.eat('SEMICOLON')
        return ('assign', name, expr)

    def if_stmt(self):
        self.eat('IF')
        self.eat('LPAREN')
        cond = self.expression()
        self.eat('RPAREN')
        then_blk = self.statement()
        else_blk = None
        if self.current_token and self.current_token.tipo == 'ELSE':
            self.eat('ELSE')
            else_blk = self.statement()
        return ('if', cond, then_blk, else_blk)

    def while_stmt(self):
        self.eat('WHILE')
        self.eat('LPAREN')
        cond = self.expression()
        self.eat('RPAREN')
        body = self.statement()
        return ('while', cond, body)

    def print_stmt(self):
        self.eat('PRINT')
        self.eat('LPAREN')
        expr = self.expression()
        self.eat('RPAREN')
        self.eat('SEMICOLON')
        return ('print', expr)

    def block(self):
        self.eat('LBRACE')
        statements = []
        while self.current_token and self.current_token.tipo != 'RBRACE':
            statements.append(self.statement())
        self.eat('RBRACE')
        return ('block', statements)

    def statement(self):
        if self.current_token.tipo in ['INT', 'BOOL']:
            return self.var_decl()
        elif self.current_token.tipo == 'ID':
            return self.assignment()
        elif self.current_token.tipo == 'IF':
            return self.if_stmt()
        elif self.current_token.tipo == 'WHILE':
            return self.while_stmt()
        elif self.current_token.tipo == 'PRINT':
            return self.print_stmt()
        elif self.current_token.tipo == 'LBRACE':
            return self.block()
        else:
            raise ParserError(f"Declaración inválida: {self.current_token}")

    def expression(self):
        return self.logical_or()

    def logical_or(self):
        node = self.logical_and()
        while self.current_token and self.current_token.tipo == 'OR':
            op = self.current_token.valor
            self.eat('OR')
            node = ('binop', op, node, self.logical_and())
        return node

    def logical_and(self):
        node = self.equality()
        while self.current_token and self.current_token.tipo == 'AND':
            op = self.current_token.valor
            self.eat('AND')
            node = ('binop', op, node, self.equality())
        return node

    def equality(self):
        node = self.relational()
        while self.current_token and self.current_token.tipo in ['EQ', 'NE']:
            op = self.current_token.valor
            self.eat(self.current_token.tipo)
            node = ('binop', op, node, self.relational())
        return node

    def relational(self):
        node = self.additive()
        while self.current_token and self.current_token.tipo in ['LT', 'LE', 'GT', 'GE']:
            op = self.current_token.valor
            self.eat(self.current_token.tipo)
            node = ('binop', op, node, self.additive())
        return node

    def additive(self):
        node = self.term()
        while self.current_token and self.current_token.tipo in ['PLUS', 'MINUS']:
            op = self.current_token.valor
            self.eat(self.current_token.tipo)
            node = ('binop', op, node, self.term())
        return node

    def term(self):
        node = self.factor()
        while self.current_token and self.current_token.tipo in ['MULT', 'DIV']:
            op = self.current_token.valor
            self.eat(self.current_token.tipo)
            node = ('binop', op, node, self.factor())
        return node

    def factor(self):
        token = self.current_token
        if token.tipo == 'NUM':
            self.eat('NUM')
            return ('num', token.valor)
        elif token.tipo == 'ID':
            self.eat('ID')
            return ('id', token.valor)
        elif token.tipo == 'TRUE':
            self.eat('TRUE')
            return ('num', '1')
        elif token.tipo == 'FALSE':
            self.eat('FALSE')
            return ('num', '0')
        elif token.tipo == 'LPAREN':
            self.eat('LPAREN')
            node = self.expression()
            self.eat('RPAREN')
            return node
        elif token.tipo == 'NOT':
            self.eat('NOT')
            return ('unary', '!', self.factor())
        elif token.tipo == 'MINUS':
            self.eat('MINUS')
            return ('unary', '-', self.factor())
        else:
            raise ParserError(f"Factor inválido: {token}")