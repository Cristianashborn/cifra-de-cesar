# Projeto 04 - Cifra de César do Grupo
# V2 - cifragem, decifragem, quebra-cabeça e menu de terminal
# Grupo: 04
# Integrantes: Harik, Thiago e Thyago
# K: calculado na execução a partir dos dois últimos dígitos das matrículas informadas (ler_k).
# [IA] Integração, correções, documentação e menu sugeridos com auxílio de IA.

ACENTOS = {
    'Á': 'A', 'À': 'A', 'Â': 'A', 'Ã': 'A',
    'É': 'E', 'È': 'E', 'Ê': 'E',
    'Í': 'I', 'Ì': 'I', 'Î': 'I',
    'Ó': 'O', 'Ò': 'O', 'Ô': 'O', 'Õ': 'O',
    'Ú': 'U', 'Ù': 'U', 'Û': 'U', 'Ü': 'U', 'Ç': 'C'
}

# MÓDULO 1 - NORMALIZAÇÃO
# Autoria: Harik, Thiago e Thyago
# [IA] Conversão para maiúsculas incorporada à função.
def normalizar_texto(texto):
    """Converte para maiúsculas e remove acentos e cedilha."""
    resultado = ""
    for letra in texto.upper():
        if letra in ACENTOS:
            resultado += ACENTOS[letra]
        else:
            resultado += letra
    return resultado

# MÓDULO 2 - CIFRAGEM E DECIFRAGEM
# Autoria: Harik, Thiago e Thyago
# [IA] Lógica original do módulo 2.
def calcular_deslocamento(k):
    """Calcula o deslocamento da cifra."""
    return (k % 25) + 1

# Autoria: Harik, Thiago e Thyago
# [IA] Lógica original do módulo 2.
def cifrar(texto, n):
    """Cifra o texto previamente normalizado."""
    resultado = ""
    for letra in texto:
        if "A" <= letra <= "Z":
            posicao = ord(letra) - ord("A")
            nova_posicao = (posicao + n) % 26
            resultado += chr(nova_posicao + ord("A"))
        else:
            resultado += letra
    return resultado

# Autoria: Harik, Thiago e Thyago
# [IA] Lógica original do módulo 2.
def decifrar(texto, n):
    """Decifra o texto utilizando o mesmo deslocamento."""
    resultado = ""
    for letra in texto:
        if "A" <= letra <= "Z":
            posicao = ord(letra) - ord("A")
            nova_posicao = (posicao - n) % 26
            resultado += chr(nova_posicao + ord("A"))
        else:
            resultado += letra
    return resultado

# MÓDULO 3 - ANÁLISE E QUEBRA-CABEÇA
# Autoria: Harik, Thiago e Thyago
# [IA] Dicionário local para evitar acúmulo entre chamadas.
def contar_letras(texto):
    """Conta as ocorrências de cada letra de A a Z."""
    alfabeto = {}
    for letra in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        alfabeto[letra] = 0
    for letra in normalizar_texto(texto):
        if letra in alfabeto:
            alfabeto[letra] += 1
    return alfabeto

# Autoria: Harik, Thiago e Thyago
# [IA] Ordenação original organizada em função.
def cinco_mais_frequentes(resultado):
    """Retorna até cinco letras presentes, por frequência decrescente."""
    letras_ordenadas = [(letra, quantidade) for letra, quantidade in resultado.items() if quantidade != 0]
    letras_ordenadas.sort(key=lambda item: item[1], reverse=True)
    return letras_ordenadas[:5]

# Autoria: Harik, Thiago e Thyago
# [IA] Implementação sugerida do quebra-cabeça.
def quebra_cabeca(texto):
    """Retorna as 25 possibilidades de decifragem."""
    possibilidades = []
    for n in range(1, 26):
        possibilidades.append((n, decifrar(texto, n)))
    return possibilidades

# Autoria: Harik, Thiago e Thyago
# [IA] Cálculo e validação das matrículas conforme o PDF.
def ler_k():
    """Calcula K pelos dois últimos dígitos das quatro matrículas."""
    soma = 0
    for i in range(1, 4):
        while True:
            digitos = input(f"Últimos dois dígitos da matrícula {i}: ").strip()
            if len(digitos) == 2 and all(c in '0123456789' for c in digitos):
                soma += int(digitos)
                break
            print("Entrada inválida. Digite dois algarismos.")
    k = soma % 50 + 10
    print(f"K = {soma} % 50 + 10 = {k}")
    return k

# Autoria: Harik, Thiago e Thyago
# [IA] Menu integrado com validação de opções.
def menu():
    """Executa o menu até o usuário escolher sair."""
    print("=== CIFRA DE CÉSAR ===")
    k = ler_k()
    n = calcular_deslocamento(k)
    print(f"Deslocamento N: {n}")
    while True:
        print("\n1 - Normalizar\n2 - Cifrar\n3 - Decifrar\n4 - Frequência\n5 - Quebra-cabeça\n0 - Sair")
        opcao = input("Opção: ").strip()
        if opcao == '0':
            print("Programa encerrado.")
            break
        if opcao not in ('1', '2', '3', '4', '5'):
            print("Opção inválida.")
            continue
        texto = normalizar_texto(input("Digite a mensagem: "))
        if opcao == '1':
            print("Texto normalizado:", texto)
        elif opcao == '2':
            print("Texto cifrado:", cifrar(texto, n))
        elif opcao == '3':
            print("Texto decifrado:", decifrar(texto, n))
        elif opcao == '4':
            resultado = contar_letras(texto)
            for letra, quantidade in resultado.items():
                print(f"{letra}: {quantidade:3d}")
            print("Cinco letras mais frequentes:")
            for letra, quantidade in cinco_mais_frequentes(resultado):
                print(f"{letra}: {quantidade:3d}")
        elif opcao == '5':
            for deslocamento, mensagem in quebra_cabeca(texto):
                print(f"N = {deslocamento:2d}: {mensagem}")

if __name__ == '__main__':
    menu()
