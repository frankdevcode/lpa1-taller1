"""
Módulo ``cuadrado`` — Cuadrado como caso particular de Rectángulo.

Un cuadrado es un rectángulo cuya base y altura son iguales.
Hereda completamente los métodos ``area()`` y ``perimetro()`` de
:class:`~figuras.rectangulo.Rectangulo`, evitando duplicación de código.

Ejemplo de uso::

    >>> from figuras import Cuadrado
    >>> c = Cuadrado(4)
    >>> c.area()
    16.0
    >>> c.perimetro()
    16.0

    # Construcción a partir de la diagonal:
    >>> c2 = Cuadrado.desde_diagonal(math.sqrt(32))
    >>> c2.lado
    4.0
"""

from __future__ import annotations

import math

from figuras.rectangulo import Rectangulo


class Cuadrado(Rectangulo):
    """Cuadrado: rectángulo con todos los lados iguales.

    Internamente, ``base`` y ``altura`` se establecen con el mismo
    valor (``lado``).  Los métodos ``area()`` y ``perimetro()`` se
    **heredan** de :class:`Rectangulo` sin necesidad de redefinirlos.

    Parameters
    ----------
    lado : float
        Longitud del lado del cuadrado.

    Raises
    ------
    ValueError
        Si ``lado`` no es positivo.

    Examples
    --------
    >>> c = Cuadrado(5)
    >>> c.area()
    25.0
    >>> c.perimetro()
    20.0
    """

    # ------------------------------------------------------------------
    # Constructor
    # ------------------------------------------------------------------

    def __init__(self, lado: float) -> None:
        super().__init__(lado, lado)  # base = lado, altura = lado

    # ------------------------------------------------------------------
    # Propiedad de conveniencia: lado
    # ------------------------------------------------------------------

    @property
    def lado(self) -> float:
        """Longitud del lado del cuadrado.

        Es un alias de ``base`` (y de ``altura``, que siempre es igual).
        """
        return self._base

    @lado.setter
    def lado(self, valor: float) -> None:
        # Mantiene la consistencia: base y altura siempre iguales
        self.base = valor
        self.altura = valor

    # ------------------------------------------------------------------
    # Método de clase (constructor alternativo)
    # ------------------------------------------------------------------

    @classmethod
    def desde_diagonal(cls, diagonal: float) -> "Cuadrado":
        """Construye un cuadrado a partir de la longitud de su diagonal.

        La relación entre el lado (*l*) y la diagonal (*d*) es:

        .. math::

            d = l\\sqrt{2} \\implies l = \\frac{d}{\\sqrt{2}}

        Parameters
        ----------
        diagonal : float
            Longitud de la diagonal del cuadrado.

        Returns
        -------
        Cuadrado
            Nueva instancia de :class:`Cuadrado`.

        Raises
        ------
        ValueError
            Si ``diagonal`` no es positiva.

        Examples
        --------
        >>> c = Cuadrado.desde_diagonal(math.sqrt(32))
        >>> round(c.lado, 6)
        4.0
        """
        if diagonal <= 0:
            raise ValueError(
                f"La diagonal debe ser positiva, se recibió {diagonal}"
            )
        lado = diagonal / math.sqrt(2)
        return cls(lado)

    # ------------------------------------------------------------------
    # Representación
    # ------------------------------------------------------------------

    def descripcion(self) -> str:
        """Descripción con lado, área y perímetro.

        Returns
        -------
        str
            Cadena descriptiva del cuadrado.
        """
        return (
            f"Cuadrado (lado: {self.lado}): "
            f"área = {self.area():.2f}, "
            f"perímetro = {self.perimetro():.2f}"
        )

    def __repr__(self) -> str:
        return f"Cuadrado(lado={self.lado})"
