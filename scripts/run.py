# Para correr ejemplo: python scripts/run.py output.tac (despues de compilar)


import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from runtime.tac_runner import TACInterpreter

def run_tac_file(tac_file):
    try:
        with open(tac_file, 'r') as f:
            tac_code = f.readlines()
        
        print("=== EJECUTANDO CÓDIGO TAC ===")
        interpreter = TACInterpreter()
        output = interpreter.execute(tac_code)
        
        print("\n=== RESULTADO ===")
        for line in output:
            print(line)
            
    except Exception as e:
        print(f"Error durante la ejecución: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python run.py <archivo.tac>")
        sys.exit(1)
    
    tac_file = sys.argv[1]
    run_tac_file(tac_file)