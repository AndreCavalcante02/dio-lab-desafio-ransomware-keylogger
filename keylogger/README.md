# Demonstração Educacional de Captura de Teclas

## 1. Objetivo

Este projeto apresenta uma demonstração educacional, desenvolvida em Python, para compreender como aplicações podem receber e armazenar textos digitados por um usuário.

A implementação foi realizada em ambiente controlado, utilizando uma interface gráfica e interação voluntária.

## 2. Tecnologias utilizadas

- Python 3
- Tkinter
- pathlib

## 3. Funcionamento

A aplicação apresenta uma janela gráfica com:

- Campo de texto para digitação.
- Aviso informando que a captura ocorre somente no campo da própria aplicação.
- Botão **Salvar registro**, que grava voluntariamente o conteúdo digitado.
- Botão **Limpar campo**, que apaga o texto da interface sem alterar os registros anteriores.

Os registros são armazenados no arquivo:

`registros/captura.txt`

A gravação utiliza codificação UTF-8, permitindo preservar caracteres especiais e acentos.

## 4. Como executar

Com o ambiente virtual ativado, execute na raiz do projeto:

```bash
python keylogger/captura_teclas.py
```

Digite um texto no campo apresentado e clique em **Salvar registro**.

Para consultar os registros:

```bash
cat keylogger/registros/captura.txt
```

## 5. Testes realizados

| Teste | Resultado |
|---|---|
| Abertura da interface gráfica | Aprovado |
| Entrada de texto | Aprovado |
| Salvamento voluntário | Aprovado |
| Preservação de registros anteriores | Aprovado |
| Caracteres especiais e acentuação | Aprovado |
| Limpeza do campo de texto | Aprovado |
| Verificação de sintaxe com py_compile | Aprovado |

## 6. Limitações e segurança

Esta implementação não é um keylogger de sistema.

Ela não:
- Monitora o teclado globalmente.
- Captura digitação em outros programas.
- Opera de forma oculta.
- Captura senhas.
- Envia informações por e-mail ou pela internet.
- Executa persistência automática.

A gravação depende de uma ação explícita do usuário por meio do botão **Salvar registro**.

As técnicas de furtividade e envio de informações mencionadas no desafio são abordadas conceitualmente, considerando seus riscos e formas de prevenção, sem implementação de captura clandestina ou exfiltração.

## 7. Finalidade acadêmica

Projeto desenvolvido como atividade prática educacional da DIO, com foco em Python, interfaces gráficas, manipulação de arquivos e conscientização sobre ameaças digitais.
