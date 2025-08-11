# tests/test_main.py
import pytest
from ipv6_tool.ipv6_operations.ip_management import (
    comprimir_ipv6,
    expandir_ipv6,
    converter_para_binario,
    converter_para_inteiro,
    validar_ipv6
)

@pytest.mark.parametrize("endereco", [
    "2001:db8::1",
    "::1",
    "fe80::",
])
def test_validar_ipv6_valido(endereco):
    assert validar_ipv6(endereco) is True

@pytest.mark.parametrize("endereco", [
    "2001:::db8::1",
    "12345::",
    "ipv6",
])
def test_validar_ipv6_invalido(endereco):
    assert validar_ipv6(endereco) is False

def test_comprimir_ipv6():
    resultado = comprimir_ipv6("2001:0db8:0000:0000:0000:0000:0000:0001")
    assert resultado == "2001:db8::1"

def test_expandir_ipv6(capsys):
    expandir_ipv6("2001:db8::1")
    captured = capsys.readouterr()
    assert "2001:0db8:0000:0000:0000:0000:0000:0001" in captured.out

import re

def remover_ansi(texto):
    return re.sub(r"\x1b\[[0-9;]*m", "", texto)

def test_converter_para_binario(capsys):
    converter_para_binario("::1")
    captured = capsys.readouterr()
    output_limpo = remover_ansi(captured.out)
    assert output_limpo.strip().endswith("1")

def test_converter_para_inteiro(capsys):
    converter_para_inteiro("::1")
    captured = capsys.readouterr()
    assert "1" in captured.out

def test_comprimir_ipv6():
    original = "2001:0db8:0000:0000:0000:0000:0000:0001"
    esperado = "2001:db8::1"
    assert comprimir_ipv6(original) == esperado

def test_validar_ipv6_valido():
    endereco = "2001:db8::1"
    assert validar_ipv6(endereco) is True

def test_validar_ipv6_invalido():
    endereco = "2001:::db8::1"
    assert validar_ipv6(endereco) is False