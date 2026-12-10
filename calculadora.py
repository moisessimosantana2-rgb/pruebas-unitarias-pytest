"""Módulo de operaciones matemáticas básicas."""

def sumar(a, b):
    """Devuelve la suma de dos valores."""
    return a + b

def restar(a, b):
    """Devuelve la diferencia entre dos valores."""
    return a - b

def multiplicar(a, b):
    """Devuelve el producto de dos valores."""
    return a * b

def dividir(a, b):
    """Divide a entre b; rechaza la división entre cero."""
    if b == 0:
        raise ValueError("No se puede dividir entre cero")
    return a / b
