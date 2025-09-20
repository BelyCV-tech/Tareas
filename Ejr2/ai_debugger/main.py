import sys
from .core import intelligent_debugger

# --- Ejemplos de uso del sistema de debug ---

# Código con un error de sintaxis (falta de dos puntos)
syntax_bug_code = """
def my_function(a, b)
    print(a + b)
"""

# Código con un error de lógica (NameError)
logic_bug_code = """
def calculate():
    x = 10
    print(z) # 'z' no está definida
"""

# Código funcional sin errores
clean_code = """
def add_numbers(a, b):
    return a + b
result = add_numbers(5, 3)
print(result)
"""

if __name__ == "__main__":
    if len(sys.argv) > 1:
        # Permite analizar un archivo de código si se pasa como argumento
        file_path = sys.argv[1]
        try:
            with open(file_path, 'r') as file:
                code_to_debug = file.read()
            intelligent_debugger(code_to_debug)
        except FileNotFoundError:
            print(f"Error: El archivo '{file_path}' no fue encontrado.")
    else:
        # Si no se pasa un archivo, se ejecutan los ejemplos predefinidos
        print("=== Analizando código con SyntaxError ===")
        intelligent_debugger(syntax_bug_code)
        
        print("\n\n=== Analizando código con NameError ===")
        intelligent_debugger(logic_bug_code)
        
        print("\n\n=== Analizando código sin errores ===")
        intelligent_debugger(clean_code)