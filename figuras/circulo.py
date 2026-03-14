"""
Módulo ``circulo`` — Círculo definido por su radio.

Implementa la clase :class:`Circulo`, que modela un círculo con
cálculos estándar de área (π r²) y perímetro (2 π r).

Ejemplo de uso::

    >>> from figuras import Circulo
    >>> c = Circulo(5)
    >>> round(c.area(), 2)
    78.54
    >>> round(c.perimetro(), 2)
    31.42
"""

from __future__ import annotations

import math

from figuras.figura import Figura


class Circulo(Figura):
    """Círculo definido por su radio.

    Parameters
    ----------
    radio : float
        Radio del círculo (debe ser positivo).

    Raises
    ------
    ValueError
        Si ``radio`` no es positivo.

    Examples
    --------
    >>> c = Circulo(1)
    >>> round(c.area(), 6)
    3.141593
    >>> round(c.perimetro(), 6)
    6.283185
    """

    # ------------------------------------------------------------------
    # Constructor
    # ------------------------------------------------------------------

    def __init__(self, radio: float) -> None:
        self.radio = radio  # Usa el setter con validación

    # ------------------------------------------------------------------
    # Propiedad con validación
    # ------------------------------------------------------------------

    @property
    def radio(self) -> float:
        """Radio del círculo."""
        return self._radio

    @radio.setter
    def radio(self, valor: float) -> None:
        if valor <= 0:
            raise ValueError(
                f"El radio debe ser positivo, se recibió {valor}"
            )
        self._radio = float(valor)

    # ------------------------------------------------------------------
    # Propiedad derivada: diámetro
    # ------------------------------------------------------------------

    @property
    def diametro(self) -> float:
        """Diámetro del círculo (2 × radio)."""
        return 2 * self._radio

    # ------------------------------------------------------------------
    # Métodos de Figura (abstractos → concretos)
    # ------------------------------------------------------------------

    def area(self) -> float:
        """Calcula el área como π × radio².

        Returns
        -------
        float
            Área del círculo.
        """
        return math.pi * self._radio ** 2

    def perimetro(self) -> float:
        """Calcula el perímetro (circunferencia) como 2 × π × radio.

        Returns
        -------
        float
            Perímetro del círculo.
        """
        return 2 * math.pi * self._radio

    # ------------------------------------------------------------------
    # Representación
    # ------------------------------------------------------------------

    def descripcion(self) -> str:
        """Descripción con radio, área y perímetro.

        Returns
        -------
        str
            Cadena descriptiva del círculo.
        """
        return (
            f"Círculo (radio: {self._radio}): "
            f"área = {self.area():.2f}, "
            f"perímetro = {self.perimetro():.2f}"
        )

    def __repr__(self) -> str:
        return f"Circulo(radio={self._radio})"
