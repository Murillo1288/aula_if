while True:
    a = int(input('Entre com o valor de a'))
    b = int(input('Entre com o valor de b'))

    print('a == b',a == b)
    print('a != b',a != b)
    print('a <= b',a > b)
    print('a > b',a >= b)
    print('a <= b',a <= b)
    print('a <= b',a < b)

    condicao = (a >= b) or (a != b)
    if condicao:
        print('Executou o if da condicao')
    else:
        print('Executou o else da condicao')

    nome = input('Qual é o seu nome?')
    print('Ola, ', nome, 'seja bem vindo')
    idade = int(input('Qual a sua idade?'))
    print('Voce tem,', idade, 'anos, correto?')
    valor_da_compra = float(input('Qual o valor da compra?'))
    print('Voce fez uma compra de:', valor_da_compra)
    vip = input('Voce é vip?')
    print('Então voce ja é vip?', vip)
    
    desconto = 0

    if idade >= 50 or idade <= 70: 
        desconto += 10
        print('Ganhou 10% de desconto')

    if idade > 70 :
        desconto = desconto + 15
        print(' Ganhou 15% de desconto')

    if vip == '5' : 
        desconto = desconto + 5

    if valor_da_compra >= 500 :
        desconto += 5
        print('Ganhou 5% de desconto')

    if idade <= 30 or 50 :
        desconto = desconto + 5
        print('Ganhou 5% de desconto')









