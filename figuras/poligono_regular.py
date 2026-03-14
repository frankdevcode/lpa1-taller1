"""
Módulo ``poligono_regular`` — Polígono regular de *n* lados iguales.

Implementa la clase :class:`PoligonoRegular` que calcula el apotema
automáticamente a partir del número de lados y la longitud de cada
lado, usando la fórmula trigonométrica correspondiente.

Ejemplo de uso::

    >>> from figuras import PoligonoRegular
    >>> hexagono = PoligonoRegular(6, 2)   # Hexágono regular de lado 2
    >>> print(hexagono)
    Polígono Regular (6 lados de longitud 2.0): área = 10.39, perímetro = 12.00
"""

from __future__ import annotations

import math

from figuras.figura import Figura


class PoligonoRegular(Figura):
    """Polígono regular de *n* lados, cada uno de longitud *lado*.

    El **apotema** se calcula internamente como:

    .. math::

        a = \\frac{\\text{lado}}{2 \\cdot \\tan(\\pi / n)}

    Y el **área** se obtiene mediante:

    .. math::

        A = \\frac{\\text{perímetro} \\times a}{2}

    Parameters
    ----------
    n : int
        Número de lados del polígono (≥ 3).
    lado : float
        Longitud de cada lado.

    Raises
    ------
    ValueError
        Si ``n < 3`` o si ``lado`` no es positivo.

    Examples
    --------
    >>> p = PoligonoRegular(6, 2)
    >>> p.perimetro()
    12.0
    >>> round(p.area(), 2)
    10.39
    """

    # ------------------------------------------------------------------
    # Constructor
    # ------------------------------------------------------------------

    def __init__(self, n: int, lado: float) -> None:
        self.n = n        # Usa el setter con validación
        self.lado = lado

    # ------------------------------------------------------------------
    # Propiedades con validación
    # ------------------------------------------------------------------

    @property
    def n(self) -> int:
        """Número de lados del polígono."""
        return self._n

    @n.setter
    def n(self, valor: int) -> None:
        if not isinstance(valor, int):
            raise TypeError(
                f"El número de lados debe ser un entero, se recibió {type(valor).__name__}"
            )
        if valor < 3:
            raise ValueError(
                f"Un polígono debe tener al menos 3 lados, se recibió {valor}"
            )
        self._n = valor

    @property
    def lado(self) -> float:
        """Longitud de cada lado del polígono."""
        return self._lado

    @lado.setter
    def lado(self, valor: float) -> None:
        if valor <= 0:
            raise ValueError(
                f"La longitud del lado debe ser positiva, se recibió {valor}"
            )
        self._lado = float(valor)

    # ------------------------------------------------------------------
    # Cálculo del apotema
    # ------------------------------------------------------------------

    @property
    def apotema(self) -> float:
        """Apotema del polígono regular.

        Se calcula como ``lado / (2 × tan(π / n))``.

        Returns
        -------
        float
            Longitud del apotema.
        """
        return self._lado / (2 * math.tan(math.pi / self._n))

    # ------------------------------------------------------------------
    # Métodos de Figura (abstractos → concretos)
    # ------------------------------------------------------------------

    def perimetro(self) -> float:
        """Calcula el perímetro como n × lado.

        Returns
        -------
        float
            Perímetro del polígono.
        """
        return self._n * self._lado

    def area(self) -> float:
        """Calcula el área como (perímetro × apotema) / 2.

        Returns
        -------
        float
            Área del polígono.
        """
        return (self.perimetro() * self.apotema) / 2

    # ------------------------------------------------------------------
    # Representación
    # ------------------------------------------------------------------

    def descripcion(self) -> str:
        """Descripción con n, lado, apotema, área y perímetro.

        Returns
        -------
        str
            Cadena descriptiva del polígono regular.
        """
        return (
            f"Polígono Regular ({self._n} lados de longitud {self._lado}): "
            f"área = {self.area():.2f}, "
            f"perímetro = {self.perimetro():.2f}"
        )

    def __repr__(self) -> str:
        return f"PoligonoRegular(n={self._n}, lado={self._lado})"
