import pytest
from calculadora import sumar, restar, multiplicar, dividir

def test_sumar_enteros():
    assert sumar(5, 3) == 8

def test_sumar_negativos():
    assert sumar(-5, -3) == -8

def test_restar():
    assert restar(10, 4) == 6

def test_multiplicar():
    assert multiplicar(5, 3) == 15

def test_multiplicar_por_cero():
    assert multiplicar(8, 0) == 0

def test_dividir():
    assert dividir(10, 2) == 5

def test_dividir_entre_cero():
    with pytest.raises(ValueError, match="No se puede dividir entre cero"):
        dividir(10, 0)

def test_dividir_resultado_decimal():
    assert dividir(7, 2) == 3.5
