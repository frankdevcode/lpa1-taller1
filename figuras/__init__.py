"""
Paquete 'figuras' — Jerarquía de clases para figuras geométricas.

Este paquete implementa los conceptos fundamentales de la Programación
Orientada a Objetos (POO): clases abstractas, herencia, polimorfismo,
encapsulamiento y composición, a través de una colección de figuras
geométricas con cálculo de área y perímetro.

Clases exportadas:
    - Figura:          Clase base abstracta (ABC).
    - Triangulo:       Triángulo definido por tres lados.
    - Rectangulo:      Rectángulo definido por base y altura.
    - Cuadrado:        Caso particular de Rectángulo (lado = base = altura).
    - PoligonoRegular: Polígono regular de *n* lados iguales.
    - Circulo:         Círculo definido por su radio.
    - TipoTriangulo:   Enumeración de tipos de triángulo.
"""

from figuras.figura import Figura
from figuras.triangulo import Triangulo, TipoTriangulo
from figuras.rectangulo import Rectangulo
from figuras.cuadrado import Cuadrado
from figuras.poligono_regular import PoligonoRegular
from figuras.circulo import Circulo

__all__ = [
    "Figura",
    "Triangulo",
    "TipoTriangulo",
    "Rectangulo",
    "Cuadrado",
    "PoligonoRegular",
    "Circulo",
]
