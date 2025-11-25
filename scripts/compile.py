# Para compilar: python scripts/compile.py tests/basic1.src output.tac
#                                                  ^nombre del archivo ejemplo (en tests)



import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from lexer.lexer import analizador_lexico
from parser.parser import Parser
from semantics.semantics import analizar_semantica
from ir.codegen import TACGenerator

def compile_file(src_path, out_path):
    try:
        with open(src_path, 'r') as f:
            source_code = f.read()
        
        print("=== ANÁLISIS LÉXICO ===")
        tokens = analizador_lexico(source_code)
        for token in tokens:
            print(token)
        
        print("\n=== ANÁLISIS SINTÁCTICO ===")
        parser = Parser(tokens)
        ast = parser.parse()
        print("AST generado:", ast)
        
        print("\n=== ANÁLISIS SEMÁNTICO ===")
        errors, symtab = analizar_semantica(ast)
        if errors:
            print("Errores semánticos encontrados:")
            for error in errors:
                print(f" - {error}")
            return False
        else:
            print("Análisis semántico exitoso")
        
        print("\n=== GENERACIÓN DE CÓDIGO TAC ===")
        generator = TACGenerator()
        tac_code = generator.generate(ast)
        
        with open(out_path, 'w') as f:
            for instruction in tac_code:
                f.write(instruction + '\n')
        
        print("Código TAC generado:")
        for instruction in tac_code:
            print(instruction)
        
        return True
        
    except Exception as e:
        print(f"Error durante la compilación: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python compile.py <archivo_entrada.src> <archivo_salida.tac>")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    
    if compile_file(input_file, output_file):
        print(f"\nCompilación exitosa. Código TAC guardado en {output_file}")
    else:
        print("\nCompilación fallida")
        sys.exit(1)