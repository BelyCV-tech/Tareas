import pytest
from ai_debugger.core import intelligent_debugger

# Nota: Las pruebas para APIs externas como Gemini son complejas
# y a menudo se usan mocks. Este es un ejemplo conceptual.

def test_intelligent_debugger_with_syntax_error(capsys):
    """
    Verifica si el sistema de depuración maneja correctamente un error de sintaxis.
    """
    syntax_bug_code = """
def my_function(a, b)
    print(a + b)
"""
    intelligent_debugger(syntax_bug_code)
    captured = capsys.readouterr()
    
    assert "Análisis de Errores" in captured.out
    assert "error de sintaxis" in captured.out.lower()
    
def test_intelligent_debugger_with_name_error(capsys):
    """
    Verifica si el sistema de depuración maneja correctamente un NameError.
    """
    logic_bug_code = """
def calculate():
    x = 10
    print(z)
"""
    intelligent_debugger(logic_bug_code)
    captured = capsys.readouterr()
    
    assert "Análisis de Errores" in captured.out
    assert "no está definida" in captured.out.lower()

# Aquí se agregarían más pruebas para otros tipos de errores y casos sin errores