# Gerador de Senhas Fortes em Python

## Descrição
Este é um gerador de senhas simples implementado em Python que permite ao usuário definir o comprimento da senha e incluir ou excluir números e caracteres especiais. O projeto foca em demonstrar o uso do módulo `random` e a manipulação de strings.

## Funcionalidades

* Permite ao usuário especificar o tamanho da senha.
* Validação de entrada para garantir que o tamanho seja um número inteiro e superior a 4.
* Opções para incluir/excluir números e símbolos.
* Geração de senhas aleatórias a partir de uma base de caracteres customizável.

## 💻 Conceitos de Programação Aplicados

O projeto utiliza os seguintes fundamentos de Python:

* **Módulo `random`:** Uso da função `random.choice()` para selecionar caracteres aleatoriamente da base de dados (string).
* **Módulo `string`:** Utilização de constantes pré-definidas (`string.ascii_lowercase`, `string.digits`) para construir a base de caracteres de forma eficiente.
* **Controle de Fluxo:** Utilização de `while` para validação do tamanho da senha e condicionais (`if`) para montar a base de caracteres.
* **Tratamento de Exceções:** Implementação de `try...except ValueError` para garantir que a entrada do usuário seja um número.
* **Manipulação de Strings:** Concatenação de strings (`+=`) para construir a `base_caracteres` e a senha final.

## Como Executar o Projeto

1.  **Clone o Repositório:**
    ```bash
    git clone [SUA_URL_DO_REPOSITORIO]
    ```
2.  **Navegue até a Pasta:**
    ```bash
    cd [NOME_DA_PASTA_DO_GERADOR]
    ```
3.  **Execute o Script Python:**
    ```bash
    python gerador_senhas.py
    ```
4.  O programa irá solicitar o comprimento da senha e as opções de inclusão.
