"""
Módulo ``figura`` — Clase base abstracta para figuras geométricas.

Define la interfaz común que toda figura geométrica debe implementar,
garantizando que las subclases provean las implementaciones concretas
de ``area()`` y ``perimetro()``.

Ejemplo de uso::

    # No se puede instanciar directamente:
    >>> f = Figura()  # TypeError

    # Las subclases concretas SÍ se pueden instanciar:
    >>> from figuras import Circulo
    >>> c = Circulo(5)
    >>> print(c)
    Circulo: área = 78.54, perímetro = 31.42
"""

from abc import ABC, abstractmethod


class Figura(ABC):
    """Clase base abstracta que representa una figura geométrica genérica.

    Toda subclase **debe** implementar los métodos ``area()`` y
    ``perimetro()``.  Además, la clase ofrece implementaciones por
    defecto de ``__str__``, ``__repr__`` y ``__eq__`` basadas en los
    valores que devuelvan dichos métodos.

    Attributes
    ----------
    (Ninguno propio — los atributos concretos los definen las subclases.)
    """

    # ------------------------------------------------------------------
    # Métodos abstractos
    # ------------------------------------------------------------------

    @abstractmethod
    def area(self) -> float:
        """Calcula y devuelve el área de la figura.

        Returns
        -------
        float
            Área de la figura en unidades cuadradas.
        """

    @abstractmethod
    def perimetro(self) -> float:
        """Calcula y devuelve el perímetro de la figura.

        Returns
        -------
        float
            Perímetro de la figura en unidades lineales.
        """

    # ------------------------------------------------------------------
    # Métodos concretos
    # ------------------------------------------------------------------

    def descripcion(self) -> str:
        """Devuelve una descripción textual de la figura.

        Returns
        -------
        str
            Cadena con el nombre de la clase, el área y el perímetro
            formateados a dos decimales.
        """
        return (
            f"{self.__class__.__name__}: "
            f"área = {self.area():.2f}, "
            f"perímetro = {self.perimetro():.2f}"
        )

    # ------------------------------------------------------------------
    # Métodos especiales (dunder)
    # ------------------------------------------------------------------

    def __str__(self) -> str:
        """Representación legible de la figura (llamada por ``print``).

        Delega en :meth:`descripcion` para mantener un único punto de
        formato.
        """
        return self.descripcion()

    def __repr__(self) -> str:
        """Representación formal de la figura (útil en depuración)."""
        return f"<{self.__class__.__name__} área={self.area():.4f} perímetro={self.perimetro():.4f}>"

    def __eq__(self, other: object) -> bool:
        """Compara dos figuras por su área.

        Dos figuras se consideran *iguales* si sus áreas coinciden con
        una tolerancia de ``1e-9`` (para evitar errores de punto
        flotante).

        Parameters
        ----------
        other : object
            Otra instancia de :class:`Figura` (o cualquier objeto).

        Returns
        -------
        bool
            ``True`` si ambas figuras tienen la misma área; ``False``
            en caso contrario o si *other* no es una :class:`Figura`.
        """
        if not isinstance(other, Figura):
            return NotImplemented
        return abs(self.area() - other.area()) < 1e-9

    def __lt__(self, other: "Figura") -> bool:
        """Permite ordenar figuras por área de menor a mayor."""
        if not isinstance(other, Figura):
            return NotImplemented
        return self.area() < other.area()

    def __le__(self, other: "Figura") -> bool:
        """Menor o igual comparando por área."""
        if not isinstance(other, Figura):
            return NotImplemented
        return self.area() <= other.area() or self == other
