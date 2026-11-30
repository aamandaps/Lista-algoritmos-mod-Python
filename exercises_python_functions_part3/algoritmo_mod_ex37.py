import os

#variáveis globais
dir:str=''
arq:str=''
arquivo_ent:str=''
numero:int=0

def impar(num):

    #Verificando se é ímpar
    if(num % 2 == 0):
        return -1
    else:
        return num
    #Fim verificação
#Fim-impar

def leitura(entrada):
    global numero

    file:str=''
    linha:str=''
    num_impar:int=0
    
    if(os.path.exists(entrada) and os.path.isfile(entrada)):
        #TODO

        with open(entrada,'r',encoding="utf-8") as file:

            #FOR EACH
            for linha in file:

                numero=int(linha.strip().split("=")[1]) #Extraindo os numeros

                num_impar = impar(numero)

                #Verificando o conteúdo do retorno
                if(num_impar != -1):
                    print(num_impar)
                else:
                    #TODO: ignorar        
                    pass     
                #Fim verificação
            #Fim FOR EACH
        #Fim with open
    #Fim-condição
#Fim-leitura
        

def main():
    global dir,arq,numero,arquivo_ent

    dir='/tmp/exercicios' #caminho

    #verificando se existe e concedendo permissão
    os.makedirs(dir,exist_ok= True)
    os.chmod(dir, 0o744)

    arquivo_ent = '/tmp/exercicios/ex37.txt' #Arquivo de entrada

    leitura(arquivo_ent)


#Fim-main

if (__name__ == '__main__'):
    main()
#Chamando o main