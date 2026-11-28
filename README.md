# Cifra de César em Python

Projeto 04 da disciplina Programação I (UNIFSA), Grupo 04.
Cifra e decifra mensagens em português com deslocamento N = K % 25 + 1.

## Funcionalidades
- Normalização do texto (maiúsculas, sem acentos e cedilha)
- Cifrar e decifrar com deslocamento N (Z volta para A)
- Números, espaços e pontuação permanecem inalterados
- Frequência de letras (5 mais frequentes)
- Modo quebra-cabeça (25 decifrações possíveis)

## Como executar
```
python cifra_cesar.py              # interface gráfica (v3)
python cifra_cesar.py --terminal   # menu de terminal
```

## Como testar
```
python test_cifra_cesar.py
```

## Versões
- **v1.0**: normalização de texto e contagem de letras
- **v2.0**: cifragem, decifragem, quebra-cabeça e menu de terminal
- **v3.0**: interface gráfica com Tkinter (menu de terminal preservado)

## Restrições do projeto
Sem bibliotecas de criptografia, `unicodedata` ou `str.maketrans`.
A remoção de acentos usa dicionário próprio e o deslocamento usa `ord()` e `chr()`.
Partes do código tiveram auxílio de IA, indicado nos comentários `[IA]`.

## Autores
Harik, Thiago e Thyago
