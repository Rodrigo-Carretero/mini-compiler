class SemanticError(Exception):
    pass

class Symbol:
    def __init__(self, name, tipo):
        self.name = name
        self.tipo = tipo

class SymbolTable:
    def __init__(self):
        self.scopes = [{}]

    def enter_scope(self):
        self.scopes.append({})

    def exit_scope(self):
        self.scopes.pop()

    def current_scope(self):
        return self.scopes[-1]

    def declare(self, name, tipo):
        scope = self.current_scope()
        if name in scope:
            return False
        scope[name] = Symbol(name, tipo)
        return True

    def lookup(self, name):
        for s in reversed(self.scopes):
            if name in s:
                return s[name]
        return None

TIPOS = {"int", "bool"}

def tipos_compatibles(t_dest, t_src):
    if t_dest == t_src:
        return True
    return False

def eval_expr(expr, symtab, errores):
    kind = expr[0]
    if kind == "num":
        lit = expr[1]
        if lit in ['1', '0']:
            return "bool"
        return "int"
    if kind == "id":
        name = expr[1]
        sym = symtab.lookup(name)
        if not sym:
            errores.append(f"Variable no declarada: {name}")
            return None
        return sym.tipo
    if kind == "binop":
        _, op, left, right = expr
        t1 = eval_expr(left, symtab, errores)
        t2 = eval_expr(right, symtab, errores)
        if t1 is None or t2 is None:
            return None
        
        if op in ['+', '-', '*', '/']:
            if t1 == "int" and t2 == "int":
                return "int"
            errores.append(f"Operación aritmética con tipos no enteros: {t1} {op} {t2}")
        elif op in ['<', '<=', '>', '>=', '==', '!=']:
            if t1 == t2:
                return "bool"
            errores.append(f"Operación relacional con tipos diferentes: {t1} {op} {t2}")
        elif op in ['&&', '||']:
            if t1 == "bool" and t2 == "bool":
                return "bool"
            errores.append(f"Operación lógica con tipos no booleanos: {t1} {op} {t2}")
        return None
    if kind == "unary":
        _, op, sub = expr
        t = eval_expr(sub, symtab, errores)
        if op == '!' and t == "bool":
            return "bool"
        elif op == '-' and t == "int":
            return "int"
        errores.append(f"Operación unaria inválida: {op} {t}")
        return None
    return None

def analizar_semantica(ast_root):
    symtab = SymbolTable()
    errores = []

    def visit(node):
        kind = node[0]
        if kind == "program":
            for stmt in node[1]:
                visit(stmt)
        elif kind == "var_decl":
            _, name, tipo = node
            if tipo not in TIPOS:
                errores.append(f"Tipo desconocido '{tipo}' para {name}")
            else:
                ok = symtab.declare(name, tipo)
                if not ok:
                    errores.append(f"Redeclaracion de variable '{name}'")
        elif kind == "assign":
            _, name, expr = node
            sym = symtab.lookup(name)
            if not sym:
                errores.append(f"Asignacion a variable no declarada '{name}'")
            else:
                t_expr = eval_expr(expr, symtab, errores)
                if t_expr and not tipos_compatibles(sym.tipo, t_expr):
                    errores.append(f"Incompatibilidad de tipos: no se puede asignar {t_expr} a {sym.tipo} en '{name}'")
        elif kind == "print":
            _, expr = node
            eval_expr(expr, symtab, errores)
        elif kind == "block":
            _, stmts = node
            symtab.enter_scope()
            for s in stmts:
                visit(s)
            symtab.exit_scope()
        elif kind == "if":
            _, cond, then_blk, else_blk = node
            t_cond = eval_expr(cond, symtab, errores)
            if t_cond and t_cond != "bool":
                errores.append(f"Condición del if debe ser booleana, no {t_cond}")
            visit(then_blk)
            if else_blk:
                visit(else_blk)
        elif kind == "while":
            _, cond, body = node
            t_cond = eval_expr(cond, symtab, errores)
            if t_cond and t_cond != "bool":
                errores.append(f"Condición del while debe ser booleana, no {t_cond}")
            visit(body)
        else:
            pass

    visit(ast_root)
    return errores, symtab