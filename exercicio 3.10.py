#painel
import time
import random
import string


tarefas = []

nome = input('Insira seu nome: ')
while True:
    try:
        idade = int(input('Digite sua idade (apenas números.) '))
        break
    except ValueError:
        print('Operação inválida. Tente apenas com números.')


def efeito():
    text = input('Digite qualquer palavra: ')
    temp = ''
    for ch in text:
        time.sleep(0.13)
        temp += ch
        print(temp)


def repetir_palavra():
    palavra = input('Digite qualquer palavra: ')
    for i in range (1, 7):
        print(f'{i} {palavra}')
        time.sleep(1)


def adicionar_tarefa():
    nome = input('Digite o nome da terefa: ')
    tarefa = {'tarefa': nome, 'status' : 'pendente'}
    tarefas.append(tarefa)
    print(f'A tarefa {nome} foi adicionada com sucesso.')


def listar_tarefa():
    if not tarefas:
        print('Nenhuma tarefa encontrada.')
    else:
        for i, tarefa in enumerate(tarefas, start=1):
            print(f'{i}. {tarefa["tarefa"]} - {tarefa["status"]}')


def medi():
    n1 = int(input('Digite a primeira nota: '))                
    n2 = int(input('Digite a segunda nota: '))                
    n3 = int(input('Digite a terceira nota: '))
    media = (n1 + n2 + n3) / 3
    print(f'Média: {media:.2f}')


def sub():
    n1 = int(input('Digite o primeiro número: '))
    n2 = int(input('Digite o segundo número: '))
    result = n1 - n2
    print(result)


def adicao():
    n1 = int(input('Digite o primeiro número: '))
    n2 = int(input('Digite o segundo número: '))
    resultado = n1 + n2
    print (resultado)


def saudacao():
    print(f'Olá {nome}, Você tem {idade} anos.')


def contadorr():
    palavraa = input('Digite a palavra: ').lower()
    vogais = 'aeiou'
    contador = 0
    for letra in palavraa:
        if letra in vogais:
            contador += 1
    print(f'{palavraa} tem {contador} vogais!')

def imp():
    n = int(input('Digite o número: '))
    if n % 2 == 0:
        print('O número é par.')
    else:
        print('O número é impar.')


def multiplicar():
    n1 = int(input('Digite o primeiro número: '))
    n2 = int(input('Digite o segundo número: '))
    multi = n1 * n2
    print(multi)

def password_generator():
    print('Pass: ', ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(8)))


def game():
    print('O jogo consiste em você escolher um número entre 1 2 3 e 4, algum desses números irá cair de forma aleatória, caso você acerte o número, você ganhará o jogo, caso erre, você perderá.')
    numeros = [1, 2, 3, 4]
    gerar = random.choice(numeros)
    while True:
        palpite_st = input('Digite seu palpite: ')
        try:
            palpite = int(palpite_st)
        except ValueError:
            print('Não digite letras. Digite números de 1 a 4.')
            continue

        if palpite in numeros:
            break
        else:
            print('Digite apenas números de 1 a 4.')
 
    print(f'Seu palpite foi {palpite} e o número escolhido foi {gerar}')

    if palpite == (gerar):
        print('Você ganhou!')
    else:
        print('Você perdeu.')

def idd():
    idadee = int(input('Digite a idade: '))
    if idadee >=18:
        print('Maior de idade.')
    else:
        print('Menor de idade.')


def calculadora():
    n1 = int(input('Digite o primeiro número: '))
    n2 = int(input('Digite o segundo número: '))

    operacao = input('Digite a operação (+, -, /, *): ')

    match operacao:
        case '+':
            result = (n1  + n2)
            print(result)
        case '-':
            result = (n1 - n2)
            print(result)
        case '/':
            result = (n1 + n2) / 2
            print(result)
        case '*':
            result = n1 * n2
            print(result)
        case _:
            print('Operação inválida, tente novamente.')        


def ver():
    if idade >=18:
        print(f'Você tem {idade} anos e é maior de idade.')
    else:
        print(f'Você tem {idade} anos e é menor de idade.')

def pedra_papel_tesoura():
    palavras = ['pedra', 'papel', 'tesoura']
    rand = random.choice(palavras)
    while True:
        palpite = input('Digite seu palpite: ')
        if palpite in palavras:
            break
        else:
            print('Operação inválida. (Digite apenas pedra papel ou tesoura.)')

    print(f'Seu palpite foi {palpite} e o robô escolheu {rand}!')

    if palpite == (rand):
        print('Empate!')
    elif palpite == 'pedra' and rand == 'tesoura':
        print('Você ganhou.')
    elif palpite == 'papel' and rand == 'pedra':
        print('Você ganhou!')
    elif palpite == 'tesoura' and rand == 'papel':
        print('Você ganhou!')
    else:
        print('Você perdeu.')                               


while True:

    print(f'\n---PAINEL BÁSICO.---')
    print('digite 1 para ser saudado e listar sua idade.')
    print('digite 2 para somar dois números.')
    print('digite 3 para calcular uma média de três notas.')
    print('digite 4 para subtrair dois números.')
    print('digite 5 para multiplicar dois números.')
    print('digite 6 para verificar se um número é impar ou par. ')
    print('digite 7 para verificar se você é maior ou menor de idade.')
    print('digite 8 para verificar se outra pessoa é maior ou menor de idade.')
    print('digite 9 para contar as vogais de uma palavra.')
    print('digite 10 para repetir uma palavra de 1 a 6.')
    print('digite 11 para testar um efeito especial.')
    print('digite 12 para jogar o jogo da advinhação.')
    print('digite 13 para jogar o jogo do pedra papel e tesoura contra um robô.')
    print('digite 14 para gerar uma senha.')
    print('digite 15 para consultar uma calculadora de dois números.')
   

    print('digite 0 para sair do painel.')


    escolha = input('Digite o número: ')


    if escolha == '1':
        saudacao()

    elif escolha == '2':
        adicao()

    elif escolha == '3':
        medi()

    elif escolha == '4':
        sub()

    elif escolha == '5':
        multiplicar()

    elif escolha == '6':
        imp()

    elif escolha == '7':
        ver()

    elif escolha == '8':
        idd()

    elif escolha == '9':
        contadorr()

    elif escolha == '10':
        repetir_palavra()

    elif escolha == '11':
        efeito()

    elif escolha == '12':
        game()    

    elif escolha == '13':
        pedra_papel_tesoura()

    elif escolha == '14':
        password_generator()

    elif escolha == '15':
        calculadora()    
    
    elif escolha == '0':
        print('OBRIGADO.')
        break
    else:
        print('Tente novamente!')