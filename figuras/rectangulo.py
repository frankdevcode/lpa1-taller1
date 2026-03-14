"""
Módulo ``rectangulo`` — Rectángulo definido por base y altura.

Implementa la clase :class:`Rectangulo`, que modela un rectángulo
con validación de dimensiones positivas mediante propiedades.

Ejemplo de uso::

    >>> from figuras import Rectangulo
    >>> r = Rectangulo(4, 5)
    >>> r.area()
    20.0
    >>> r.perimetro()
    18.0
"""

from __future__ import annotations

from figuras.figura import Figura


class Rectangulo(Figura):
    """Rectángulo definido por su base y su altura.

    Ambas dimensiones deben ser estrictamente positivas.  El acceso
    se controla mediante *properties* que validan cada asignación.

    Parameters
    ----------
    base : float
        Longitud de la base del rectángulo.
    altura : float
        Longitud de la altura del rectángulo.

    Raises
    ------
    ValueError
        Si ``base`` o ``altura`` no son positivos.

    Examples
    --------
    >>> r = Rectangulo(4, 5)
    >>> r.area()
    20.0
    >>> r.perimetro()
    18.0
    """

    # ------------------------------------------------------------------
    # Constructor
    # ------------------------------------------------------------------

    def __init__(self, base: float, altura: float) -> None:
        self.base = base      # Usa el setter con validación
        self.altura = altura

    # ------------------------------------------------------------------
    # Propiedades con validación
    # ------------------------------------------------------------------

    @property
    def base(self) -> float:
        """Longitud de la base del rectángulo."""
        return self._base

    @base.setter
    def base(self, valor: float) -> None:
        if valor <= 0:
            raise ValueError(
                f"La base debe ser un valor positivo, se recibió {valor}"
            )
        self._base = float(valor)

    @property
    def altura(self) -> float:
        """Longitud de la altura del rectángulo."""
        return self._altura

    @altura.setter
    def altura(self, valor: float) -> None:
        if valor <= 0:
            raise ValueError(
                f"La altura debe ser un valor positivo, se recibió {valor}"
            )
        self._altura = float(valor)

    # ------------------------------------------------------------------
    # Métodos de Figura (abstractos → concretos)
    # ------------------------------------------------------------------

    def area(self) -> float:
        """Calcula el área como base × altura.

        Returns
        -------
        float
            Área del rectángulo.
        """
        return self._base * self._altura

    def perimetro(self) -> float:
        """Calcula el perímetro como 2 × (base + altura).

        Returns
        -------
        float
            Perímetro del rectángulo.
        """
        return 2 * (self._base + self._altura)

    # ------------------------------------------------------------------
    # Representación
    # ------------------------------------------------------------------

    def descripcion(self) -> str:
        """Descripción con dimensiones, área y perímetro.

        Returns
        -------
        str
            Cadena descriptiva del rectángulo.
        """
        return (
            f"Rectángulo (base: {self._base}, altura: {self._altura}): "
            f"área = {self.area():.2f}, "
            f"perímetro = {self.perimetro():.2f}"
        )

    def __repr__(self) -> str:
        return f"Rectangulo(base={self._base}, altura={self._altura})"
