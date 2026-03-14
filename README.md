# Taller de Programación Orientada a Objetos — Figuras Geométricas

Este repositorio contiene la solución profesional al taller de POO, implementando una jerarquía de figuras geométricas en Python.

## 🚀 Características

- **Abstracción**: Uso de clases base abstractas (`ABC`) para definir el contrato de las figuras.
- **Herencia**: Jerarquía bien definida (ej. `Cuadrado` heredando de `Rectangulo`).
- **Encapsulamiento**: Validación de datos mediante `@property` y `@setter`.
- **Polimorfismo**: Interfaz común para cálculo de área y perímetro.
- **Validaciones**: Control de errores para dimensiones negativas, desigualdad triangular y polígonos inválidos.
- **Documentación**: Docstrings en formato NumPy/Google para todas las clases y métodos.
- **Tipado Estático**: Uso de *type hints* para mayor claridad y soporte de IDEs.

## 📁 Estructura del Proyecto

```text
.
├── main.py                     # Script principal con casos de prueba y demostraciones
└── figuras/                    # Paquete principal
    ├── __init__.py             # Exportación simplificada de la API
    ├── figura.py               # Interfaz abstracta base
    ├── triangulo.py            # Implementación de Triángulo (y tipos de triángulo)
    ├── rectangulo.py           # Implementación de Rectángulo
    ├── cuadrado.py             # Implementación de Cuadrado
    ├── poligono_regular.py     # Implementación de Polígonos Regulares (n-lados)
    └── circulo.py              # Implementación de Círculo
```

## 🛠️ Instalación y Uso

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/frankdevcode/lpa1-taller1.git
   cd lpa1-taller1
   ```

2. Ejecutar las pruebas y demostración:
   ```bash
   python main.py
   ```

## 📐 Conceptos Implementados

### Fórmulas Matemáticas
- **Triángulo**: Fórmula de Herón para el área.
- **Polígono Regular**: Cálculo de apotema mediante trigonometría (`math.tan`).
- **Círculo**: Uso de constantes precisas (`math.pi`).

### Métodos Especiales (Dunder)
- `__str__`: Representación amigable para el usuario.
- `__repr__`: Representación técnica para desarrolladores.
- `__eq__`: Comparación de figuras por área.
- `__lt__`: Soporte para ordenamiento automático.

---
**Autor:** Frank (frankdevcode)
**Materia:** Taller de Programación Avanzada 1 (LPA1)
