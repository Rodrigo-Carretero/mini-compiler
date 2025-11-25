class TACGenerator:
    def __init__(self):
        self.code = []
        self.temp_count = 0
        self.label_count = 0
    
    def new_temp(self):
        temp = f"t{self.temp_count}"
        self.temp_count += 1
        return temp
    
    def new_label(self):
        label = f"L{self.label_count}"
        self.label_count += 1
        return label
    
    def generate(self, ast):
        self.visit(ast)
        return self.code
    
    def visit(self, node):
        method_name = f'visit_{node[0]}'
        method = getattr(self, method_name, self.generic_visit)
        return method(node)
    
    def visit_program(self, node):
        for stmt in node[1]:
            self.visit(stmt)
    
    def visit_var_decl(self, node):
        pass
    
    def visit_assign(self, node):
        _, name, expr = node
        temp = self.visit(expr)
        self.code.append(f"{name} := {temp}")
        return name
    
    def visit_print(self, node):
        _, expr = node
        temp = self.visit(expr)
        self.code.append(f"print {temp}")
    
    def visit_block(self, node):
        _, stmts = node
        for stmt in stmts:
            self.visit(stmt)
    
    def visit_if(self, node):
        _, cond, then_blk, else_blk = node
        label_else = self.new_label()
        label_end = self.new_label()
        
        # Generar condición
        cond_temp = self.visit(cond)
        self.code.append(f"if {cond_temp} == 0 goto {label_else}")
        
        # Bloque then
        self.visit(then_blk)
        self.code.append(f"goto {label_end}")
        
        # Bloque else
        self.code.append(f"{label_else}:")
        if else_blk:
            self.visit(else_blk)
        
        self.code.append(f"{label_end}:")
    
    def visit_while(self, node):
        _, cond, body = node
        label_start = self.new_label()
        label_end = self.new_label()
        
        self.code.append(f"{label_start}:")
        cond_temp = self.visit(cond)
        self.code.append(f"if {cond_temp} == 0 goto {label_end}")
        self.visit(body)
        self.code.append(f"goto {label_start}")
        self.code.append(f"{label_end}:")
    
    def visit_binop(self, node):
        _, op, left, right = node
        left_temp = self.visit(left)
        right_temp = self.visit(right)
        result_temp = self.new_temp()
        
        self.code.append(f"{result_temp} := {left_temp} {op} {right_temp}")
        return result_temp
    
    def visit_unary(self, node):
        _, op, expr = node
        expr_temp = self.visit(expr)
        result_temp = self.new_temp()
        
        if op == '-':
            self.code.append(f"{result_temp} := -{expr_temp}")
        elif op == '!':
            self.code.append(f"{result_temp} := !{expr_temp}")
        
        return result_temp
    
    def visit_num(self, node):
        return node[1]
    
    def visit_id(self, node):
        return node[1]
    
    def generic_visit(self, node):
        raise Exception(f"Método de visita no implementado para {node[0]}")