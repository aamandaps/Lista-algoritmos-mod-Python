import os

#Variáveis globais
dir:str=''
arq:str=''
valor:int=0
prim:int=0
seg:int=1
termo:int=0

def calc_seq():
    global prim,seg

    prox:int

    prox = prim + seg
    
    #Atualizando os valores
    prim = seg
    seg = prox

    return prim
#Fim-calc

def grava (num,arquiv):

    enc='utf-8'

    with open(arquiv,'a',encoding=enc) as file:
        file.write(f'Número = {num}\n')
    #Fim with open
#Fim-grava

def main():
    global dir,arq,termo,valor

    arquivo:str=''
    cont:int=0

    dir = '/tmp/exercicios' 

    #Verificando se já existe e concedendo permissão
    os.makedirs(dir , exist_ok=True)
    os.chmod(dir , 0o744)

    arq = 'ex37.txt'

    arquivo = os.path.join(dir , arq) #/tmp/exercicios/ex37.txt

    #Verificando se o arquivo existe, e se existe, será descartado
    if(os.path.exists(arquivo)):
        open(arquivo , 'w').close()
    #Fim-condição

    #ENTRADA
    valor = int(input('Digite um número: '))

    for cont in range (valor):
        termo = calc_seq()
        grava(termo,arquivo)
    #Fim-loop
#Fim-main

if (__name__ == '__main__'):
    main()
#Chamando o main

