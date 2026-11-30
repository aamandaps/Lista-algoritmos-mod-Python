# Lista de algoritmos modularizados em Python

## Parte 1
### Questão 1 - Baseado no Ex. 34, fazer:
> 34. Receba um número. Calcule e mostre os resultados da tabuada desse número.

A. Criar no Linux a pasta /tmp/exercicios 
   * Assegurar que ela tem permissão 744 (Fazer em Python)
     
B. Declarar como globais, as variáveis:
   * valor: int = 0
   * dir: str = ‘’
   * arq: str = ‘’
   * arq: str = ‘’

C. Um procedimento main() que use valor como global e inicie uma variável contador
e uma variável result, locais, peça ao usuário um valor entre 1 e 10 e chame 10 vezes
a função mult(vlr, tab), passando o valor e o contador como parâmetros. O retorno
da função deve ser retornado para a variável result. Por fim, ainda dentro da
estrutura de repetição, deve-se chamar o procedimento grava(c, rslt), passando o
contador e o result como parâmetros;

D. A função mult deve receber o valor passado pelo usuário e o contador, deve
declarar uma variável local res, que recebe a multiplicação de vlr e tab e é a variável
de retorno da função;

E. O procedimento grava recebe como parâmetros o contador da estrutura de
repetição e o resultado da multiplicação. Utilizando dir e arq como globais, que
devem ter dir = ‘/tmp/exercicios’ e arq = ‘ex34.txt’, deve declarar file, tipo, enc e linha
como str vazios. A variável linha deve receber o cast da variável rslt (str(rslt))
concatenado com uma quebra de linha (‘\n’). Criar, baseado no material de aula,
deve-se verificar se o diretório existe e é diretório e, em sendo verdadeiro, verificar
se o arquivo existe (Para definir se o tipo da operação será w (write) ou a (append)),
mas só pode mudar o tipo para ‘a’, se c for maior que 0. Gravar a linha no arquivo.

### Questão 2 - Baseado no Ex. 21, fazer:
> 21. Receba 4 notas bimestrais de um aluno. Calcule e mostre a média aritmética. Mostre a
mensagem de acordo com a média:
  > * Se a média for >= 6,0 exibir “APROVADO”;
  > * Se a média for >= 3,0 ou < 6,0 exibir “EXAME”;
  > * Se a média for < 3,0 exibir “RETIDO”.

A. Criar no Linux a pasta /tmp/exercicios
   * Assegurar que ela tem permissão 744 (Fazer em Python)
B. Declarar como globais, as variáveis:
   * nome: str = ‘’
   * nota1, nota2, nota3, nota4, valor_media como float
   * dir: str = ‘’
   *  arq: str = ‘’

C. Um procedimento main() que inicie uma variável contador, local e chame 5 vezes o
procedimento entrada;

D. O procedimento entrada, usando os globais nome, nota1, nota2, nota3, nota4 e
valor_media, pede a entrada do nome, das notas, chama uma função med(n1, n2,
n3, n4) que calcula e retorna o valor da média aritmética, exiba em console a média
e, por fim, chame o procedimento cadastro(nm, nt1, nt2, nt3, nt4, vlr_med);

E. A função med, recebe como parâmetros, as 4 notas, inicializa uma variável local
media (float), que recebe o cálculo da média aritmética das notas e será o retorno
da função;

F. O procedimento cadastro, recebe o nome do aluno, as 4 notas e a média como
parâmetros, declara linha, como str e usa arq e dir como globais que devem ter dir
= ‘/tmp/exercicios’ e arq = ‘ex21.txt’ . A variável linha deve receber uma operação de
concatenar de nome, todas as notas e a média, sempre separados por ‘;’ e com
quebra de linha ‘\n’ ao final. As variáveis numéricas, para serem concatenadas,
devem passar por uma operação de cast (str(n1)). Por fim, deve chamar o
procedimento escreveArq(caminho, arquivo, linha_arq).

G. A função escreveArq recebe, como parâmetros, o nome do diretório, o nome do
arquivo e a linha concatenada, para ser gravada no arquivo. Deve declarar file, tipo
e enc como str vazios. Baseado no material de aula, deve-se verificar se o diretório
existe e é diretório e, em sendo verdadeiro, verificar se o arquivo existe (Para definir
se o tipo da operação será w (write) ou a (append)) e gravar no arquivo o conteúdo
da variável linha_cad.

<br>

## Parte 2

**Questão 1 -** Resolver o exercício 38, gravando todos os valores num arquivo e, no final do arquivo, gravar o
maior e o menor, deixando escrito qual é o maior e qual é o menor. A gravação do arquivo deve
estar em um procedimento.
> 38. Receba 100 números inteiros reais. Verifique e mostre o maior e o menor valor. Obs.: somente valores positivos.

**Questão 2 -** Baseado na questão anterior, fazer um algoritmo modularizando que lê o arquivo de saída,
número a número e, se na linha não tiver os termos maior ou menor (sejam só números), converter
para inteiro, verificar se o número é múltiplo de 5 e, se for, gravar em outro arquivo.

**Questão 3 -** Resolver o exercício 36, modularizando a operações. Deve- se ter uma função que calcule e
retorne o fatorial de um número, pra função que calcule e retorne a divisão. Deve-se fazer um
procedimento que grave cada termo do somatório num arquivo e, por fim, o resultado final.
> 36. Receba um número N. Calcule e mostre a série 1 + 1/1! + 1/2! + ... + 1/N!

<br>

## Parte 3
**Questão 1-** Resolver o exercício 31, gravando todos os valores num arquivo. Deve-se fazer um procedimento
para gravação e caso o arquivo já exista, ele deve ser descartado e gravado do início novamente.
> 31.Calcule e mostre o quadrado dos números 10 - 150.

**Questão 2 -** Resolver o exercício 37, gravando todos os valores num arquivo. Deve-se fazer um procedimento
para gravação, sendo que, o arquivo deve ser atualizado a cada termo gerado. Na gravação do
primeiro termo, deve-se fazer uma verificação, caso o arquivo já exista, ele deve ser descartado e
gravado do início novamente.
> 37.Receba um número inteiro.Calcule e mostre a série de Fibonacci até o seu N'ésimo termo.

**Questão 3 -** Em complemento ao enunciado anterior, fazer uma aplicação Python, que leia o arquivo com os
termos da série de Fibonacci e imprima na tela só os números ímpares. A aplicação deve ter um
procedimento de leitura, uma função que valide se o número é ímpar e retorne o número para ser
impresso. Caso não seja ímpar, a função deve retornar -1, que não deve ser impresso em console.
