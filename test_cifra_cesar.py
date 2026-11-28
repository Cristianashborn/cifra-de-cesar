# Testes do Projeto 04 - Cifra de César (Grupo 04)
# Execute com: python test_cifra_cesar.py
from cifra_cesar import (normalizar_texto, calcular_deslocamento, cifrar,
                         decifrar, contar_letras, cinco_mais_frequentes,
                         quebra_cabeca)


def testar_normalizacao():
    assert normalizar_texto("coração") == "CORACAO"
    assert normalizar_texto("áàâã éèê íìî óòôõ úùûü") == "AAAA EEE III OOOO UUUU"
    assert normalizar_texto("Dia 25 de março, às 14h!") == "DIA 25 DE MARCO, AS 14H!"
    assert normalizar_texto("OLA MUNDO") == "OLA MUNDO"
    assert normalizar_texto("") == ""
    t = "Pão de açúcar, 3 unidades."
    assert normalizar_texto(normalizar_texto(t)) == normalizar_texto(t)


def testar_deslocamento():
    assert calcular_deslocamento(10) == 11
    assert calcular_deslocamento(24) == 25
    assert calcular_deslocamento(25) == 1
    assert calcular_deslocamento(59) == 10


def testar_fim_do_alfabeto():
    # X, Y, Z devem voltar para o começo do alfabeto
    assert cifrar("XYZ", 3) == "ABC"
    assert decifrar("ABC", 3) == "XYZ"
    assert cifrar("Z", 1) == "A"
    assert decifrar("A", 1) == "Z"


def testar_preserva_nao_letras():
    assert cifrar("ABC 123, XYZ!", 2) == "CDE 123, ZAB!"
    assert decifrar("CDE 123, ZAB!", 2) == "ABC 123, XYZ!"


def testar_ida_e_volta():
    original = normalizar_texto("Ação, coração e pão: 25 de março às 14h!")
    for n in range(1, 26):
        assert decifrar(cifrar(original, n), n) == original


def testar_comparacao_manual():
    # Substituir pela mensagem cifrada à mão (no papel) pelo grupo.
    # Exemplo calculado manualmente com N = 3: CASA -> FDVD
    assert cifrar("CASA", 3) == "FDVD"


def testar_frequencia():
    contagem = contar_letras("Banana")
    assert contagem["A"] == 3 and contagem["N"] == 2 and contagem["B"] == 1
    assert cinco_mais_frequentes(contagem) == [("A", 3), ("N", 2), ("B", 1)]
    # a contagem não acumula entre chamadas
    assert contar_letras("A")["A"] == 1
    assert contar_letras("A")["A"] == 1


def testar_quebra_cabeca():
    original = "ATAQUE AO AMANHECER"
    possibilidades = quebra_cabeca(cifrar(original, 7))
    assert len(possibilidades) == 25
    assert (7, original) in possibilidades


if __name__ == "__main__":
    testar_normalizacao()
    testar_deslocamento()
    testar_fim_do_alfabeto()
    testar_preserva_nao_letras()
    testar_ida_e_volta()
    testar_comparacao_manual()
    testar_frequencia()
    testar_quebra_cabeca()
    print("Todos os testes passaram!")
