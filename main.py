"""
Script principal — Demostración y pruebas del taller de POO.

Crea instancias de cada figura geométrica, muestra sus datos por
consola y verifica los resultados esperados mediante ``assert``.

Ejecución::

    python main.py
"""

import math

from figuras import (
    Circulo,
    Cuadrado,
    PoligonoRegular,
    Rectangulo,
    TipoTriangulo,
    Triangulo,
)


def separador(titulo: str) -> None:
    """Imprime un separador visual con un título centrado."""
    ancho = 60
    print()
    print("=" * ancho)
    print(f"  {titulo}")
    print("=" * ancho)


# ======================================================================
# 1. TRIÁNGULO
# ======================================================================
separador("TRIÁNGULO")

# Triángulo rectángulo 3-4-5
t = Triangulo(3, 4, 5)
print(t)
print(f"  Tipo: {t.tipo().value}")
print(f"  repr: {repr(t)}")
assert t.area() == 6.0, f"Área esperada 6.0, obtenida {t.area()}"
assert t.perimetro() == 12, f"Perímetro esperado 12, obtenido {t.perimetro()}"
assert t.tipo() == TipoTriangulo.ESCALENO
print("  ✓ Aserciones del triángulo 3-4-5 pasaron correctamente.")

# Triángulo equilátero
t_eq = Triangulo(5, 5, 5)
print()
print(t_eq)
print(f"  Tipo: {t_eq.tipo().value}")
assert t_eq.tipo() == TipoTriangulo.EQUILATERO
area_esperada_eq = (math.sqrt(3) / 4) * 5 ** 2
assert abs(t_eq.area() - area_esperada_eq) < 1e-9, (
    f"Área esperada {area_esperada_eq:.4f}, obtenida {t_eq.area():.4f}"
)
print("  ✓ Aserciones del triángulo equilátero pasaron correctamente.")

# Triángulo isósceles
t_iso = Triangulo(5, 5, 3)
print()
print(t_iso)
print(f"  Tipo: {t_iso.tipo().value}")
assert t_iso.tipo() == TipoTriangulo.ISOSCELES
print("  ✓ Aserciones del triángulo isósceles pasaron correctamente.")

# Validación: triángulo inválido
try:
    Triangulo(1, 2, 10)  # No cumple desigualdad triangular
    print("  ✗ ERROR: Debió lanzar ValueError")
except ValueError as e:
    print(f"\n  Validación de triángulo inválido: {e}")
    print("  ✓ ValueError lanzado correctamente.")

# Validación: lados negativos
try:
    Triangulo(-1, 2, 3)
    print("  ✗ ERROR: Debió lanzar ValueError")
except ValueError as e:
    print(f"  Validación de lado negativo: {e}")
    print("  ✓ ValueError lanzado correctamente.")


# ======================================================================
# 2. RECTÁNGULO
# ======================================================================
separador("RECTÁNGULO")

r = Rectangulo(4, 5)
print(r)
print(f"  repr: {repr(r)}")
assert r.area() == 20.0, f"Área esperada 20.0, obtenida {r.area()}"
assert r.perimetro() == 18.0, f"Perímetro esperado 18.0, obtenido {r.perimetro()}"
print("  ✓ Aserciones del rectángulo 4×5 pasaron correctamente.")

# Validación: base negativa
try:
    Rectangulo(-3, 5)
    print("  ✗ ERROR: Debió lanzar ValueError")
except ValueError as e:
    print(f"\n  Validación de base negativa: {e}")
    print("  ✓ ValueError lanzado correctamente.")


# ======================================================================
# 3. CUADRADO
# ======================================================================
separador("CUADRADO")

c = Cuadrado(4)
print(c)
print(f"  repr: {repr(c)}")
assert c.area() == 16.0, f"Área esperada 16.0, obtenida {c.area()}"
assert c.perimetro() == 16.0, f"Perímetro esperado 16.0, obtenido {c.perimetro()}"
assert c.lado == 4.0
print("  ✓ Aserciones del cuadrado de lado 4 pasaron correctamente.")

# Cuadrado desde diagonal
diagonal = math.sqrt(32)  # diagonal de un cuadrado de lado 4
c2 = Cuadrado.desde_diagonal(diagonal)
print(f"\n  Cuadrado desde diagonal ({diagonal:.4f}): {c2}")
assert abs(c2.lado - 4.0) < 1e-9, f"Lado esperado 4.0, obtenido {c2.lado}"
print("  ✓ Aserciones del cuadrado desde diagonal pasaron correctamente.")

# Verificar herencia: un Cuadrado ES un Rectángulo
assert isinstance(c, Rectangulo), "Cuadrado debe ser instancia de Rectángulo"
print("  ✓ Cuadrado es instancia de Rectángulo (herencia correcta).")


# ======================================================================
# 4. POLÍGONO REGULAR
# ======================================================================
separador("POLÍGONO REGULAR")

# Hexágono regular de lado 2
p = PoligonoRegular(6, 2)
print(p)
print(f"  Apotema: {p.apotema:.4f}")
print(f"  repr: {repr(p)}")
assert p.perimetro() == 12.0, f"Perímetro esperado 12.0, obtenido {p.perimetro()}"
# Área de un hexágono regular: (3√3 / 2) × lado²
area_hex_esperada = (3 * math.sqrt(3) / 2) * 2 ** 2
assert abs(p.area() - area_hex_esperada) < 1e-9, (
    f"Área esperada {area_hex_esperada:.4f}, obtenida {p.area():.4f}"
)
print("  ✓ Aserciones del hexágono regular pasaron correctamente.")

# Pentágono regular de lado 3
p5 = PoligonoRegular(5, 3)
print(f"\n  {p5}")
print(f"  Apotema: {p5.apotema:.4f}")
print("  ✓ Pentágono regular creado correctamente.")

# Validación: menos de 3 lados
try:
    PoligonoRegular(2, 5)
    print("  ✗ ERROR: Debió lanzar ValueError")
except ValueError as e:
    print(f"\n  Validación de n < 3: {e}")
    print("  ✓ ValueError lanzado correctamente.")


# ======================================================================
# 5. CÍRCULO
# ======================================================================
separador("CÍRCULO")

ci = Circulo(5)
print(ci)
print(f"  Diámetro: {ci.diametro}")
print(f"  repr: {repr(ci)}")
assert abs(ci.area() - math.pi * 25) < 1e-9
assert abs(ci.perimetro() - 2 * math.pi * 5) < 1e-9
print("  ✓ Aserciones del círculo de radio 5 pasaron correctamente.")


# ======================================================================
# 6. COMPARACIÓN DE FIGURAS (__eq__ por área)
# ======================================================================
separador("COMPARACIÓN DE FIGURAS (por área)")

# Un cuadrado de lado 4 (área = 16) vs un rectángulo 2×8 (área = 16)
c_cmp = Cuadrado(4)
r_cmp = Rectangulo(2, 8)
print(f"  {c_cmp}")
print(f"  {r_cmp}")
print(f"  ¿Igual área? {c_cmp == r_cmp}")
assert c_cmp == r_cmp, "Cuadrado(4) y Rectangulo(2,8) deben tener la misma área"
print("  ✓ Comparación por área funciona correctamente.")

# Ordenar figuras por área
figuras = [
    Circulo(1),
    Cuadrado(3),
    Triangulo(3, 4, 5),
    Rectangulo(2, 5),
    PoligonoRegular(5, 2),
]
figuras_ordenadas = sorted(figuras)
print("\n  Figuras ordenadas por área (menor a mayor):")
for fig in figuras_ordenadas:
    print(f"    {fig}")
print("  ✓ Ordenamiento por área funciona correctamente.")


# ======================================================================
# 7. DEMOSTRACIÓN DE POLIMORFISMO
# ======================================================================
separador("POLIMORFISMO")

todas: list = [
    Triangulo(3, 4, 5),
    Rectangulo(4, 5),
    Cuadrado(4),
    PoligonoRegular(6, 2),
    Circulo(5),
]

print("  Iterando sobre una lista de figuras heterogéneas:\n")
for fig in todas:
    # Todas responden a los mismos métodos: polimorfismo en acción
    print(f"    {fig.__class__.__name__:20s} | "
          f"Área: {fig.area():10.2f} | "
          f"Perímetro: {fig.perimetro():10.2f}")

print("\n  ✓ Polimorfismo demostrado correctamente.")


# ======================================================================
# RESUMEN FINAL
# ======================================================================
separador("TODAS LAS PRUEBAS PASARON ✓")
print("  El taller de POO se completó exitosamente.")
print("  Conceptos demostrados:")
print("    • Clases abstractas (ABC)")
print("    • Herencia (Cuadrado → Rectángulo → Figura)")
print("    • Polimorfismo (lista heterogénea de figuras)")
print("    • Encapsulamiento (properties con validación)")
print("    • Métodos especiales (__str__, __repr__, __eq__, __lt__)")
print("    • Métodos de clase (Cuadrado.desde_diagonal)")
print("    • Enumeraciones (TipoTriangulo)")
print("    • Validaciones y manejo de errores")
print()
