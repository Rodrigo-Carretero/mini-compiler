class TACInterpreter:
    def __init__(self):
        self.memory = {}
        self.output = []
    
    def execute(self, tac_code):
        pc = 0
        labels = {}
        
        # Primera pasada: encontrar labels
        for i, line in enumerate(tac_code):
            if line.endswith(':'):
                label = line[:-1]
                labels[label] = i
        
        while pc < len(tac_code):
            line = tac_code[pc].strip()
            if not line or line.endswith(':'):
                pc += 1
                continue
                
            parts = line.split()
            if not parts:
                pc += 1
                continue
            
            if parts[0] == "goto":
                label = parts[1]
                pc = labels[label]
                continue
            elif parts[0] == "if":
                # if cond == 0 goto label
                cond = self.get_value(parts[1])
                label = parts[5]
                if cond == 0:
                    pc = labels[label]
                    continue
            elif parts[1] == ":=":
                dest = parts[0]
                if len(parts) == 3:
                    # Asignación simple: x := y
                    src = self.get_value(parts[2])
                    self.memory[dest] = src
                else:
                    # Operación: t1 := x op y
                    left = self.get_value(parts[2])
                    op = parts[3]
                    right = self.get_value(parts[4])
                    result = self.evaluate_binop(left, op, right)
                    self.memory[dest] = result
            elif parts[0] == "print":
                value = self.get_value(parts[1])
                self.output.append(str(value))
                print(value)
            
            pc += 1
        
        return self.output
    
    def get_value(self, identifier):
        if identifier.isdigit() or (identifier[0] == '-' and identifier[1:].isdigit()):
            return int(identifier)
        if identifier in ['true', 'false']:
            return 1 if identifier == 'true' else 0
        return self.memory.get(identifier, 0)
    
    def evaluate_binop(self, left, op, right):
        ops = {
            '+': lambda x, y: x + y,
            '-': lambda x, y: x - y,
            '*': lambda x, y: x * y,
            '/': lambda x, y: x // y if y != 0 else 0,
            '<': lambda x, y: 1 if x < y else 0,
            '<=': lambda x, y: 1 if x <= y else 0,
            '>': lambda x, y: 1 if x > y else 0,
            '>=': lambda x, y: 1 if x >= y else 0,
            '==': lambda x, y: 1 if x == y else 0,
            '!=': lambda x, y: 1 if x != y else 0,
            '&&': lambda x, y: 1 if x and y else 0,
            '||': lambda x, y: 1 if x or y else 0,
        }
        return ops[op](left, right)