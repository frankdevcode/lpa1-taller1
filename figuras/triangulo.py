"""
Módulo ``triangulo`` — Triángulo definido por tres lados.

Implementa la clase :class:`Triangulo`, que modela un triángulo
genérico mediante sus tres lados, validando la desigualdad triangular
y calculando área mediante la fórmula de Herón.

También expone la enumeración :class:`TipoTriangulo` para clasificar
triángulos en equilátero, isósceles o escaleno.

Ejemplo de uso::

    >>> from figuras import Triangulo
    >>> t = Triangulo(3, 4, 5)
    >>> t.area()
    6.0
    >>> t.perimetro()
    12
    >>> t.tipo()
    <TipoTriangulo.ESCALENO: 'Escaleno'>
"""

from __future__ import annotations

import math
from enum import Enum

from figuras.figura import Figura


class TipoTriangulo(Enum):
    """Enumeración de los tipos de triángulo según sus lados.

    Attributes
    ----------
    EQUILATERO : str
        Los tres lados son iguales.
    ISOSCELES : str
        Exactamente dos lados son iguales.
    ESCALENO : str
        Todos los lados son diferentes.
    """

    EQUILATERO = "Equilátero"
    ISOSCELES = "Isósceles"
    ESCALENO = "Escaleno"


class Triangulo(Figura):
    """Triángulo definido por las longitudes de sus tres lados.

    El área se calcula mediante la **fórmula de Herón**:

    .. math::

        s = \\frac{a + b + c}{2}, \\quad
        A = \\sqrt{s(s-a)(s-b)(s-c)}

    Parameters
    ----------
    a : float
        Longitud del primer lado.
    b : float
        Longitud del segundo lado.
    c : float
        Longitud del tercer lado.

    Raises
    ------
    ValueError
        Si algún lado no es positivo o si los lados no satisfacen la
        desigualdad triangular.

    Examples
    --------
    >>> t = Triangulo(3, 4, 5)
    >>> t.area()
    6.0
    >>> t.perimetro()
    12
    """

    # ------------------------------------------------------------------
    # Constructor
    # ------------------------------------------------------------------

    def __init__(self, a: float, b: float, c: float) -> None:
        self.a = a  # Usa el setter con validación
        self.b = b
        self.c = c
        self._validar_desigualdad_triangular()

    # ------------------------------------------------------------------
    # Propiedades con validación
    # ------------------------------------------------------------------

    @property
    def a(self) -> float:
        """Longitud del lado *a*."""
        return self._a

    @a.setter
    def a(self, valor: float) -> None:
        if valor <= 0:
            raise ValueError(f"El lado 'a' debe ser positivo, se recibió {valor}")
        self._a = float(valor)

    @property
    def b(self) -> float:
        """Longitud del lado *b*."""
        return self._b

    @b.setter
    def b(self, valor: float) -> None:
        if valor <= 0:
            raise ValueError(f"El lado 'b' debe ser positivo, se recibió {valor}")
        self._b = float(valor)

    @property
    def c(self) -> float:
        """Longitud del lado *c*."""
        return self._c

    @c.setter
    def c(self, valor: float) -> None:
        if valor <= 0:
            raise ValueError(f"El lado 'c' debe ser positivo, se recibió {valor}")
        self._c = float(valor)

    # ------------------------------------------------------------------
    # Validación de la desigualdad triangular
    # ------------------------------------------------------------------

    def _validar_desigualdad_triangular(self) -> None:
        """Verifica que los tres lados cumplan la desigualdad triangular.

        La desigualdad establece que cada lado debe ser estrictamente
        menor que la suma de los otros dos.

        Raises
        ------
        ValueError
            Si la desigualdad no se cumple.
        """
        a, b, c = self._a, self._b, self._c
        if not (a + b > c and a + c > b and b + c > a):
            raise ValueError(
                f"Los lados ({a}, {b}, {c}) no forman un triángulo válido. "
                "Cada lado debe ser menor que la suma de los otros dos."
            )

    # ------------------------------------------------------------------
    # Métodos de Figura (abstractos → concretos)
    # ------------------------------------------------------------------

    def area(self) -> float:
        """Calcula el área usando la fórmula de Herón.

        Returns
        -------
        float
            Área del triángulo.
        """
        s = self.perimetro() / 2  # Semiperímetro
        return math.sqrt(s * (s - self._a) * (s - self._b) * (s - self._c))

    def perimetro(self) -> float:
        """Calcula el perímetro como la suma de los tres lados.

        Returns
        -------
        float
            Perímetro del triángulo.
        """
        return self._a + self._b + self._c

    # ------------------------------------------------------------------
    # Métodos propios
    # ------------------------------------------------------------------

    def tipo(self) -> TipoTriangulo:
        """Clasifica el triángulo según la igualdad de sus lados.

        Returns
        -------
        TipoTriangulo
            ``EQUILATERO``, ``ISOSCELES`` o ``ESCALENO``.
        """
        lados_unicos = len({self._a, self._b, self._c})
        if lados_unicos == 1:
            return TipoTriangulo.EQUILATERO
        elif lados_unicos == 2:
            return TipoTriangulo.ISOSCELES
        else:
            return TipoTriangulo.ESCALENO

    # ------------------------------------------------------------------
    # Representación
    # ------------------------------------------------------------------

    def descripcion(self) -> str:
        """Descripción detallada incluyendo tipo de triángulo.

        Returns
        -------
        str
            Descripción del triángulo con lados, tipo, área y perímetro.
        """
        return (
            f"Triángulo {self.tipo().value} "
            f"(lados: {self._a}, {self._b}, {self._c}): "
            f"área = {self.area():.2f}, "
            f"perímetro = {self.perimetro():.2f}"
        )

    def __repr__(self) -> str:
        return f"Triangulo(a={self._a}, b={self._b}, c={self._c})"
