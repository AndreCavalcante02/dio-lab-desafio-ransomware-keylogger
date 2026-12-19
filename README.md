# Desafio DIO — Ransomware e Keylogger em Python

## 1. Apresentação

Este repositório contém a implementação de um laboratório educacional desenvolvido como parte do desafio prático da DIO sobre Ransomware e Keylogger.

O projeto utiliza Python para demonstrar conceitos de criptografia simétrica, recuperação de arquivos, captura voluntária de texto e conscientização sobre ameaças digitais.

Todas as atividades foram realizadas em ambiente controlado, utilizando Kali Linux em uma máquina virtual VirtualBox.

## 2. Objetivos

- Compreender conceitos relacionados ao funcionamento de ransomware.
- Implementar criptografia e descriptografia de arquivos de teste.
- Desenvolver uma demonstração educacional de captura de texto.
- Compreender os riscos associados a keyloggers.
- Conhecer medidas de prevenção e proteção contra ameaças digitais.
- Praticar Python, manipulação de arquivos e controle de versão com Git.

## 3. Tecnologias utilizadas

- Python 3
- Biblioteca Cryptography
- Tkinter
- pathlib
- Git e GitHub
- Kali Linux
- VirtualBox

## 4. Estrutura do projeto

```text
dio-lab-desafio-ransomware-keylogger/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── ransomware/
│   ├── README.md
│   ├── NOTA_DE_RESGATE.txt
│   ├── criptografar.py
│   ├── descriptografar.py
│   └── arquivos_teste/
│       └── documento_teste.txt
│
├── keylogger/
│   ├── README.md
│   ├── captura_teclas.py
│   └── registros/
│
└── defesa/
    └── medidas_protecao.md
```

## 5. Projeto Ransomware

O módulo Ransomware demonstra o uso de criptografia simétrica por meio da biblioteca Cryptography, utilizando o algoritmo Fernet.

### Funcionalidades

- Geração de chave criptográfica.
- Criptografia de um arquivo fictício.
- Armazenamento da chave para recuperação.
- Descriptografia do arquivo.
- Recuperação do conteúdo original.
- Nota de resgate simulada para fins educacionais.

### Execução

Na raiz do projeto, com o ambiente virtual ativado:

```bash
python ransomware/criptografar.py
```

Para recuperar o arquivo:

```bash
python ransomware/descriptografar.py
```

Para comparar o arquivo original com o recuperado:

```bash
cmp ransomware/arquivos_teste/documento_teste.txt ransomware/arquivos_teste/documento_recuperado.txt
```

A ausência de saída e o código de retorno zero indicam que os arquivos são idênticos.

**Atenção:** a execução da criptografia gera uma nova chave e substitui a chave anteriormente armazenada. Preserve a chave correspondente ao arquivo criptografado antes de repetir o processo.

## 6. Demonstração Educacional de Captura de Texto

O módulo Keylogger apresenta uma aplicação gráfica desenvolvida com Tkinter.

A implementação permite compreender como textos digitados em uma aplicação podem ser armazenados em um arquivo.

### Funcionalidades

- Interface gráfica.
- Campo de texto para digitação voluntária.
- Botão para salvar os registros.
- Botão para limpar o campo.
- Armazenamento em arquivo TXT.
- Suporte a caracteres especiais e acentuação.

### Execução

```bash
python keylogger/captura_teclas.py
```

Os registros são armazenados localmente em:

```text
keylogger/registros/captura.txt
```

**Limitação:** esta implementação não realiza monitoramento global do teclado, não captura digitação em outros programas, não opera de forma oculta e não transmite informações pela internet.

A gravação depende de uma ação explícita do usuário.

## 7. Instalação e dependências

Clone o repositório:

```bash
git clone https://github.com/AndreCavalcante02/dio-lab-desafio-ransomware-keylogger.git
```

Entre no diretório:

```bash
cd dio-lab-desafio-ransomware-keylogger
```

Crie o ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente no Kali Linux:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

O Tkinter também precisa estar disponível no ambiente Python para executar a interface gráfica.

## 8. Medidas de segurança

O projeto inclui documentação sobre prevenção e proteção contra ameaças digitais.

Entre as medidas abordadas estão:

- Backups offline e versionados.
- Atualização do sistema operacional e dos programas.
- Controle de privilégios.
- Autenticação multifator.
- Antivírus e firewall.
- Monitoramento de atividades suspeitas.
- Utilização de ambientes isolados.
- Procedimentos de resposta a incidentes.

Consulte:

`defesa/medidas_protecao.md`

## 9. Segurança e limitações do laboratório

Este projeto possui finalidade exclusivamente educacional.

O módulo Ransomware atua somente sobre um arquivo fictício previamente definido no diretório de testes.

A demonstração de captura de texto funciona somente dentro de sua própria interface e exige ação voluntária para salvar os dados.

Não foram implementados mecanismos de:
- Propagação.
- Persistência maliciosa.
- Ocultação.
- Evasão de ferramentas de segurança.
- Captura global de teclado.
- Exfiltração de informações.
- Extorsão ou solicitação de pagamento.

As técnicas de furtividade e envio automático de informações mencionadas no desafio são abordadas conceitualmente, sob a perspectiva de riscos e defesa.

## 10. Conclusão

O desenvolvimento deste laboratório proporcionou experiência prática com Python, criptografia simétrica, manipulação de arquivos, interfaces gráficas, documentação técnica e controle de versão.

Além da implementação dos exemplos, o projeto reforça a importância da prevenção, da proteção de dados e da utilização responsável de conhecimentos em segurança da informação.

---

**Projeto acadêmico desenvolvido para o desafio da DIO — Ransomware e Keylogger.**
