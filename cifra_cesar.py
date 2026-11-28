# Projeto 04 - Cifra de César do Grupo 04
# Versão 1 - normalização de texto e contagem de letras
# Integrantes do grupo: Harik, Thiago e Thyago
# Autores desta versão: Harik e Thiago
# [IA] Função de contagem corrigida com auxílio de IA (comentário original abaixo).
# Nenhuma biblioteca de criptografia, unicodedata ou str.maketrans é usada.

ACENTOS = {
    'Á': 'A', 'À': 'A', 'Â': 'A', 'Ã': 'A',
    'É': 'E', 'È': 'E', 'Ê': 'E',
    'Í': 'I', 'Ì': 'I', 'Î': 'I',
    'Ó': 'O', 'Ò': 'O', 'Ô': 'O', 'Õ': 'O',
    'Ú': 'U', 'Ù': 'U', 'Û': 'U', 'Ü': 'U',
    'Ç': 'C'
}

alfabeto = {"A": 0, "B": 0, "C": 0, "D": 0,
        "E": 0, "F": 0, "G": 0, "H": 0,
        "I": 0, "J": 0, "K": 0, "L": 0,
        "M": 0, "N": 0, "O": 0, "P": 0,
        "Q": 0, "R": 0, "S": 0, "T": 0,
        "U": 0, "V": 0, "W": 0, "X": 0,
        "Y": 0, "Z": 0}

def normalizar_texto(texto):
    resultado = ""
    for letra in texto:
        if letra in ACENTOS:
            resultado += ACENTOS[letra]
        else:
            resultado += letra
    return resultado

#correção de função com a ia, devido ao mal funcionamento

def contar_letras(texto):
  
  for letra in texto.upper():
   
      if letra in alfabeto:
        alfabeto[letra] +=1
      
  return alfabeto 

print("Olá, seja bem vindo ao programa Cifra de César,\n vamos seguir o passo a passo e entender como funciona!")
print("----------------------------------------------------------------")

texto = input(
    "Digite uma frase ou palavra para normalizarmos: ").upper()

print("Texto normalizado: ", normalizar_texto(texto))

resultado = contar_letras(normalizar_texto(texto))

print(resultado)

letras_ordenadas = [(letra, quantidade) for letra , quantidade in resultado.items() if quantidade !=0]
letras_ordenadas.sort(key=lambda item:item[1], reverse=True)
print("Essas são as 5 letras que mais aparecem, e a quantidade de vezes que aparecem:")
for letra, quantidade in letras_ordenadas [:5]:
    
     print(f"{letra}: {quantidade}")

