import ast
from pathlib import Path

def test_area_script():
    with Path(__file__).with_name("area.py").open(encoding="utf-8") as f:
        student_code = f.read()

    tree = ast.parse(student_code)

    # 1. Check for 'import math'
    has_math_import = any(
        isinstance(node, ast.Import) and any(alias.name == "math" for alias in node.names)
        for node in ast.walk(tree)
    )
    assert has_math_import, "Falta importar la biblioteca 'math'."

    # 2. Check that a for loop iterates over the list of radii.
    iterates_over_radios = any(
        isinstance(node, ast.For)
        and isinstance(node.iter, ast.Name)
        and node.iter.id == "radios"
        for node in ast.walk(tree)
    )
    assert iterates_over_radios, "Debes recorrer la lista 'radios' con un bucle for."

    # 3. Check math.pi usage (checks both left and right sides of multiplication)
    uses_math_pi = any(
        isinstance(node, ast.Attribute) 
        and isinstance(node.value, ast.Name) 
        and node.value.id == "math" 
        and node.attr == "pi"
        for node in ast.walk(tree)
    )
    assert uses_math_pi, "Debes utilizar 'math.pi' para realizar el cálculo."

    # 4. Check print() function call
    has_print = any(
        isinstance(node, ast.Call) 
        and isinstance(node.func, ast.Name) 
        and node.func.id == "print"
        for node in ast.walk(tree)
    )
    assert has_print, "Debes utilizar la función 'print()' para mostrar el resultado."


if __name__ == "__main__":
    test_area_script()
    print("Prueba aprobada.")
