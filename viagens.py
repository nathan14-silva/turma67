print('\n------sistema de agencia de viagens------\n')

print('cadastro de destino  turístico\n')
nomes_destino=[]
valor_passagem=[]
quantidade_vagas=[]

while True:
    opc=str(input('\n\naperte 1 para cadastrar destino\naperte 2 para listar destinos disponívei\naperte 3 para Comprar passagem\naperte 4 para Consultar vagas restantes\naperte 5 para Encerrar sistema\n\n digite o número: '))
    
    if opc== '1':
        print('\n---cadastrar novo destino---')
        ndd=str(input('nome do destino: '))   #ndd = nome do destino
        nomes_destino.append(ndd)
        indice=nomes_destino.index(ndd)

        #valor da passagem
        try:
            vp=float(input('\nvalor da passagem: '))
            valor_passagem.append(vp)
        except:
            print('\nAPENAS NUMEROS!!!')
            continue

        #quantidade de vagas
        try:
            qv=int(input('\nquantidade de vaga: '))
            quantidade_vagas.append(qv)
        except:
            print('\nAPENAS NÚMEROS!!!')
            continue
        quantidades_destino=len(nomes_destino)
        print(f'nome do destino: {nomes_destino[indice]} \nvalor da passagem: {valor_passagem[indice]} \nquantidade de vagas: {quantidade_vagas[indice]}\nQuantidade de destinos: {quantidades_destino}')
    elif opc== '2':
        print('-----Destinos disponíveis-----\n')
        for i in range(len(nomes_destino)):
            if quantidade_vagas[i] > 0:
                print(f'Destino: {nomes_destino[i]}\nValor da passagem: R${valor_passagem[i]:.2f}\nVagas disponíveis: {quantidade_vagas[i]}\n\n')

    elif opc== '3':
        print('\n----Comprar Passagem----\n')
        buscar=str(input('Digite o nome do destino: '))
        if buscar in nomes_destino:
            print()


        # buscar=str(input('Digite o nome do destino: '))
        # if buscar in nomes_destino:
        #     print(f'comprar a passagem de {buscar}?')
        #     botao=str(input('aperte 1 para confirmar ou 2 para cancelar'))
        #     if botao == '1':
        #         print('')

    elif opc== '4':
        print('\ndestino não encontrado')
    else:
        print('\n404 Essa opção não existe...')
    # if opc== '4':
    # if opc== '5': 