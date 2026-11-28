# Projeto 04 - Cifra de César do Grupo
# Grupo: 04
# Integrantes: Harik, Thiago e Thyago
# K: calculado na execução a partir dos dois últimos dígitos das matrículas informadas (ler_k).
# [IA] Integração, correções, documentação e menu sugeridos com auxílio de IA.
# V3 - 24/11/2026 - revisão da interface
# [IA] Alterações solicitadas: interface Tkinter inspirada na imagem enviada,
# cabeçalho UNIFSA, paleta azul-marinho/branco/dourado, campos lado a lado,
# botões de operações, alfabeto visual, copiar/limpar e cálculo de K na tela.
# [IA] Menu de terminal preservado (requisito da página 3 do PDF).
# [IA] Deslocamento fixado pelo K real; não há controle livre de N na cifra oficial.
# [IA] Corrigida a docstring que ainda mencionava quatro matrículas.
# A adaptação para três integrantes precisa de autorização do professor.
# Autoria das novas funções: Harik, Thiago e Thyago.
# Uso de IA: registrar no relatório o pedido de interface, alterações e testes reais.
# [IA] Na integração das funções preexistentes de normalização e frequência,
# incorporou-se upper() à normalização, tornou-se local o dicionário de contagem
# para evitar acúmulo e organizou-se a ordenação em função com docstring.
# A lógica original dessas funções pertence aos integrantes; o arquivo original
# freqenorm.py também registra auxílio de IA na correção da contagem.
# Nenhuma biblioteca de criptografia, unicodedata ou str.maketrans é usada.


ACENTOS = {
    'Á': 'A', 'À': 'A', 'Â': 'A', 'Ã': 'A',
    'É': 'E', 'È': 'E', 'Ê': 'E',
    'Í': 'I', 'Ì': 'I', 'Î': 'I',
    'Ó': 'O', 'Ò': 'O', 'Ô': 'O', 'Õ': 'O',
    'Ú': 'U', 'Ù': 'U', 'Û': 'U', 'Ü': 'U', 'Ç': 'C'
}

# MÓDULO 1 - NORMALIZAÇÃO
# Autoria: Harik, Thiago e Thyago
# Lógica original do integrante: normalização por dicionário.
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
# Lógica original do integrante: contagem por dicionário.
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
# Lógica original do integrante: ordenação por frequência.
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
# [IA] Cálculo conforme fórmula do PDF, adaptado a três integrantes a pedido do grupo.
def ler_k():
    """Calcula K pelos dois últimos dígitos das três matrículas."""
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
    print("=== UNIFSA - Projeto Cifra de Cesar ===")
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


# INTERFACE GRÁFICA ADICIONAL
# Autoria: Harik, Thiago e Thyago
# [IA] Interface gráfica com Tkinter; reutiliza as funções originais.
def interface_grafica():
    """Abre a interface visual e mantém o deslocamento oficial do grupo."""
    import tkinter as tk
    from tkinter import messagebox

    fundo = "#142740"
    painel = "#203953"
    ouro = "#E8B84D"
    branco = "#F7F8FA"
    janela = tk.Tk()
    janela.title("UNIFSA - Projeto Cifra de Cesar")
    janela.geometry("1100x760")
    janela.minsize(760, 650)
    janela.configure(bg=fundo)
    janela.columnconfigure(0, weight=1)
    janela.rowconfigure(0, weight=1)
    corpo = tk.Frame(janela, bg=fundo, padx=24, pady=18)
    corpo.grid(sticky="nsew")
    corpo.columnconfigure(0, weight=1)
    corpo.rowconfigure(4, weight=1)
    tk.Label(corpo, text="UNIFSA - Projeto Cifra de Cesar", bg=fundo,
             fg=branco, font=("Arial", 25, "bold"), anchor="w").grid(row=0, sticky="ew")
    tk.Label(corpo, text="Programação I • Grupo 04 • Cifragem, decifragem e análise",
             bg=fundo, fg="#C8D6E5", anchor="w", font=("Arial", 11)).grid(row=1, sticky="ew", pady=(4, 14))
    faixa = tk.Frame(corpo, bg=painel, padx=12, pady=10)
    faixa.grid(row=2, sticky="ew")
    entradas = []
    for i in range(3):
        tk.Label(faixa, text=f"Matrícula {i+1} (2 dígitos)", bg=painel, fg=branco).grid(row=0, column=i, padx=6)
        campo = tk.Entry(faixa, width=12, justify="center", font=("Arial", 13))
        campo.grid(row=1, column=i, padx=6, pady=4)
        entradas.append(campo)
    estado = {"n": None, "modo": "Cifrar"}
    chave = tk.StringVar(value="Informe as três matrículas")
    tk.Label(faixa, textvariable=chave, bg=painel, fg=ouro, font=("Arial", 11, "bold")).grid(row=1, column=4, padx=10)
    abas = tk.Frame(corpo, bg=fundo)
    abas.grid(row=3, sticky="ew", pady=14)
    textos = tk.Frame(corpo, bg=fundo)
    textos.grid(row=4, sticky="nsew")
    textos.rowconfigure(1, weight=1)
    textos.columnconfigure(0, weight=1, uniform="texto")
    textos.columnconfigure(1, weight=1, uniform="texto")
    tk.Label(textos, text="Sua mensagem", bg=fundo, fg=branco, font=("Arial", 12, "bold")).grid(row=0, column=0, sticky="w")
    tk.Label(textos, text="Resultado", bg=fundo, fg=branco, font=("Arial", 12, "bold")).grid(row=0, column=1, sticky="w", padx=10)
    origem = tk.Text(textos, wrap="word", height=8, font=("Arial", 13), bg=branco, fg=fundo, padx=12, pady=12)
    origem.grid(row=1, column=0, sticky="nsew", padx=(0, 8), pady=6)
    caixa = tk.Frame(textos, bg=fundo)
    caixa.grid(row=1, column=1, sticky="nsew", padx=(8, 0), pady=6)
    caixa.rowconfigure(0, weight=1)
    caixa.columnconfigure(0, weight=1)
    saida = tk.Text(caixa, wrap="word", height=8, font=("Arial", 13), bg="#E4EDF4", fg=fundo, padx=12, pady=12, state="disabled")
    saida.grid(row=0, column=0, sticky="nsew")
    barra = tk.Scrollbar(caixa, command=saida.yview)
    barra.grid(row=0, column=1, sticky="ns")
    saida.configure(yscrollcommand=barra.set)
    regua = tk.Frame(corpo, bg=painel, padx=12, pady=12)
    regua.grid(row=6, sticky="ew", pady=(12, 0))
    desenho = tk.Canvas(regua, height=92, bg=painel, highlightthickness=0)
    desenho.pack(fill="x")
    legenda = tk.StringVar(value="N = — | Deslocamento definido pelas matrículas")
    tk.Label(regua, textvariable=legenda, bg=painel, fg=ouro, font=("Arial", 11)).pack(anchor="w")
    botoes = {}

    # Autoria: Harik, Thiago e Thyago
    # [IA] Régua visual do alfabeto, sem modificar a cifra oficial.
    def desenhar(evento=None):
        """Mostra as correspondências do alfabeto para o modo atual."""
        desenho.delete("all")
        largura = max(desenho.winfo_width(), 26)
        passo = largura / 26
        n = estado["n"]
        inverso = estado["modo"] == "Decifrar"
        for i in range(26):
            letra = chr(65 + i)
            destino = "–" if n is None else chr(65 + (i + (-n if inverso else n)) % 26)
            x = i * passo
            desenho.create_rectangle(x+1, 20, x+passo-1, 50, fill=branco, outline="")
            desenho.create_rectangle(x+1, 52, x+passo-1, 82, fill=ouro if i == 0 else "#DCE7F0", outline="")
            desenho.create_text(x+passo/2, 10, text=str(i), fill=branco, font=("Arial", 9))
            desenho.create_text(x+passo/2, 35, text=letra, fill=fundo, font=("Arial", 13, "bold"))
            desenho.create_text(x+passo/2, 67, text=destino, fill=fundo, font=("Arial", 13, "bold"))
        if n is not None:
            legenda.set(f"N = {n} | {'D(x) = (x - N) % 26' if inverso else 'E(x) = (x + N) % 26'} | Régua da cifra oficial")

    # Autoria: Harik, Thiago e Thyago
    # [IA] Atualização do resultado usando os algoritmos existentes.
    def atualizar(evento=None):
        """Executa a operação selecionada sobre o texto normalizado."""
        texto = normalizar_texto(origem.get("1.0", "end-1c"))
        modo = estado["modo"]
        n = estado["n"]
        if modo == "Normalizar":
            resultado = texto
        elif modo == "Frequência":
            contagem = contar_letras(texto)
            resultado = "Cinco letras mais frequentes:\n" + "\n".join(f"{l}: {q}" for l, q in cinco_mais_frequentes(contagem))
            resultado += "\n\nContagem completa:\n" + "\n".join(f"{l}: {q}" for l, q in contagem.items())
        elif modo == "Quebra-cabeça":
            resultado = "\n".join(f"N = {d:2d}: {m}" for d, m in quebra_cabeca(texto)) if texto else ""
        elif n is None:
            resultado = "Calcule K e N pelas matrículas para usar a cifra."
        elif modo == "Cifrar":
            resultado = cifrar(texto, n)
        else:
            resultado = decifrar(texto, n)
        saida.configure(state="normal")
        saida.delete("1.0", "end")
        saida.insert("1.0", resultado)
        saida.configure(state="disabled")
        desenhar()

    # Autoria: Harik, Thiago e Thyago
    # [IA] Validação e cálculo das três matrículas na interface.
    def calcular_chave():
        """Valida os três pares de dígitos e calcula K e N."""
        valores = [campo.get().strip() for campo in entradas]
        for valor in valores:
            if len(valor) != 2 or not all(c in "0123456789" for c in valor):
                messagebox.showerror("Entrada inválida", "Informe dois algarismos em cada matrícula.")
                return
        soma = sum(int(valor) for valor in valores)
        k = soma % 50 + 10
        estado["n"] = calcular_deslocamento(k)
        chave.set(f"K = {k}  |  N = {estado['n']}")
        atualizar()

    # Autoria: Harik, Thiago e Thyago
    # [IA] Invalida a chave quando os dados são editados.
    def invalidar(evento=None):
        """Exige novo cálculo após edição das matrículas."""
        estado["n"] = None
        chave.set("Recalcule K e N")
        legenda.set("N = — | Deslocamento definido pelas matrículas")
        atualizar()

    # Autoria: Harik, Thiago e Thyago
    # [IA] Seleção visual da operação.
    def selecionar(modo):
        """Troca a operação ativa e destaca o botão correspondente."""
        estado["modo"] = modo
        for nome, botao in botoes.items():
            botao.configure(bg=ouro if nome == modo else painel, fg=fundo if nome == modo else branco)
        atualizar()

    # Autoria: Harik, Thiago e Thyago
    # [IA] Ações de limpeza e cópia.
    def limpar():
        """Limpa a mensagem e atualiza o resultado."""
        origem.delete("1.0", "end")
        atualizar()

    # Autoria: Harik, Thiago e Thyago
    # [IA] Cópia do resultado para a área de transferência.
    def copiar():
        """Copia o conteúdo do resultado."""
        janela.clipboard_clear()
        janela.clipboard_append(saida.get("1.0", "end-1c"))

    tk.Button(faixa, text="Calcular K e N", command=calcular_chave, bg=ouro, fg=fundo, relief="flat", padx=10).grid(row=1, column=3, padx=8)
    for campo in entradas:
        campo.bind("<KeyRelease>", invalidar)
    for modo in ("Normalizar", "Cifrar", "Decifrar", "Frequência", "Quebra-cabeça"):
        botao = tk.Button(abas, text=modo, command=lambda m=modo: selecionar(m), relief="flat", padx=14, pady=8, font=("Arial", 11, "bold"))
        botao.pack(side="left", padx=(0, 5))
        botoes[modo] = botao
    acoes = tk.Frame(corpo, bg=fundo)
    acoes.grid(row=5, sticky="ew")
    tk.Button(acoes, text="Limpar", command=limpar, bg=painel, fg=branco, relief="flat", padx=14).pack(side="left")
    tk.Button(acoes, text="Copiar resultado", command=copiar, bg=ouro, fg=fundo, relief="flat", padx=14).pack(side="right")
    tk.Button(acoes, text="Sair", command=janela.destroy, bg=painel, fg=branco, relief="flat", padx=14).pack(side="right", padx=8)
    origem.bind("<KeyRelease>", atualizar)
    desenho.bind("<Configure>", desenhar)
    selecionar("Cifrar")
    janela.mainloop()


# [IA] Inicialização: interface gráfica por padrão; --terminal preserva o menu obrigatório.
if __name__ == '__main__':
    import sys
    if '--terminal' in sys.argv:
        menu()
    else:
        try:
            interface_grafica()
        except ImportError:
            print("Tkinter indisponível. Iniciando modo terminal.")
            menu()
        except Exception as erro:
            if type(erro).__name__ == 'TclError':
                print("Interface gráfica indisponível. Iniciando modo terminal.")
                menu()
            else:
                raise
