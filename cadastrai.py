linha = '=' * 40
print(linha)
print(f'\033[1m{"MENU":^40}\033[m')
print(linha)
print(f'1. {"Cadastrar Pessoa":<40}')
print(f'2. {"Ver Ficha":<40}')
print(f'3. {"Sair":<40}')
print(linha)
print()
opcao = input('Escolha a opção desejada: ').strip()

if opcao == '1':
    nome = input('Digite seu nome: ').strip()
    idade_txt = input('Digite sua idade: ').strip()
    altura = float(input('Digite sua altura (ex.: 1.70): '))
    peso = float(input('Digite o seu peso (kg): '))
    cidade_nascimento = input('Digite a cidade que você nasceu: ').strip()
    data_nascimento = input('Digite a data de nascimento (DD/MM/AAAA): ').strip()
    ano_atual_txt = input('Digite o ano atual: ').strip()
    email = input('Digite seu email: ').strip()

    partes = data_nascimento.split('/')
    data_ok = (len(partes) == 3 and partes[0].isnumeric()
               and partes[1].isnumeric() and partes[2].isnumeric())

    if idade_txt.isnumeric() and ano_atual_txt.isnumeric() and data_ok and altura > 0 and peso > 0:
        idade = int(idade_txt)
        ano_atual = int(ano_atual_txt)
        dia, mes, ano = int(partes[0]), int(partes[1]), int(partes[2])

        if idade < 18:
            print('\033[33mMENOR DE IDADE\033[m')
            print('\033[33mFavor Cadastrar com Responsável\033[m')
        else:
            imc = peso / (altura ** 2)
            print()
            print(linha)
            print(f'{"FICHA DE CADASTRO":^40}')
            print(linha)
            print(f'Nome: {nome}')
            print(f'Idade: {idade}')
            print(f'Altura: {altura:.2f}m')
            print(f'Peso: {peso}kg')
            print(f'Cidade que nasceu: {cidade_nascimento}')
            print(f'Data de nascimento: {dia:02d}/{mes:02d}/{ano:04d}')
            print(f'IMC: {imc:.1f}')
            print(linha)
            print(f'{"INFORMAÇÕES CALCULADAS":^40}')
            print(linha)
            print(f' 1. Você nasceu no ano de: {ano_atual - idade}')
            print(f' 2. Você tem {idade * 365} dias de vida aproximadamente')
            print(f' 3. Sua altura em centímetros: {altura * 100:.0f}cm')
            print(linha)
            print(f'Nome é só números ? {nome.isnumeric()}')
            print(f'Nome é letras (sem espaços) ? {nome.isalpha()}')
            print(f'Nome é capitalizado ? {nome.istitle()}')
            print(f'Nome em maiúsculo: {nome.upper()}')
            print(f'Email é alfanumérico ? {email.isalnum()}')
            if email.find('@') != -1 and email.find('.') != -1:
                print(f'Posição do @: {email.find("@")} e posição do .: {email.find(".")}')
            else:
                print('Valores não encontrados')
    else:
        print('\033[1;31mDADOS INVÁLIDOS\033[m')

elif opcao == '2':
    print('\033[33mNada Cadastrado Ainda Nessa Versão!\033[m')
elif opcao == '3':
    print('\033[36mAté Logo!\033[m')
else:
    print('\033[1;31mOpção Inválida\033[m')