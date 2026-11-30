import os

#Variáveis globais
dir:str=''
arq:str=''
num:int=10
qua:int=0

def calc_quadrado(n):

    return n*n
#Fim-calc

def grava(arquiv,numero,quadrado):
    
    enc='utf-8'

    with open(arquiv,'a',encoding=enc) as file:
        file.write(f'Número = {numero} e o quadrado = {quadrado}\n')
    #Fim with open
#Fim-grava

def main():
    global dir, arq, num, qua

    arquivo:str=''

    dir = '/tmp/exercicios'

    os.makedirs(dir , exist_ok=True) #Criando a pasta e verificando se ela já existe
    os.chmod(dir , 0o744) #Concedendo permissão

    arq = "ex31.txt"
    arquivo = os.path.join(dir,arq) #/tmp/exercicios/ex31.txt

    #Verificando se o arquivo existe, e se existe, será descartado
    if(os.path.exists(arquivo)):
        open(arquivo , 'w').close()
    #Fim-condição

    while num<=150:
        qua = calc_quadrado(num)
        grava(arquivo,num,qua)

        num +=1 
    #Fim-loop
#fim-main

if (__name__ == '__main__'):
    main()
#Chamando o main

