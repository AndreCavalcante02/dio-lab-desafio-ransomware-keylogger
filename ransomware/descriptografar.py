from cryptography.fernet import Fernet, InvalidToken
from pathlib import Path

# Diretório dos arquivos de teste
DIRETORIO_TESTE = Path(__file__).parent / "arquivos_teste"

# Arquivo criptografado
ARQUIVO_CRIPTOGRAFADO = DIRETORIO_TESTE / "documento_teste.txt.fernet"

# Chave utilizada na criptografia
ARQUIVO_CHAVE = DIRETORIO_TESTE / "chave.key"

# Novo arquivo que receberá o conteúdo recuperado
ARQUIVO_RECUPERADO = DIRETORIO_TESTE / "documento_recuperado.txt"

def descriptografar_arquivo():
    # Verifica se o arquivo criptografado existe
    if not ARQUIVO_CRIPTOGRAFADO.exists():
        print("Erro: arquivo criptografado não encontrado.")
        return

    # Verifica se a chave existe
    if not ARQUIVO_CHAVE.exists():
        print("Erro: chave de recuperação não encontrada.")
        return

    # Lê a chave armazenada
    chave = ARQUIVO_CHAVE.read_bytes()

    # Prepara o mecanismo de descriptografia
    fernet = Fernet(chave)

    # Lê o conteúdo criptografado
    conteudo = ARQUIVO_CRIPTOGRAFADO.read_bytes()

    try:
        # Recupera o conteúdo original
        conteudo_recuperado = fernet.decrypt(conteudo)

        # Salva em um novo arquivo
        ARQUIVO_RECUPERADO.write_bytes(conteudo_recuperado)

        print("Arquivo recuperado com sucesso!")
        print(f"Arquivo recuperado: {ARQUIVO_RECUPERADO.name}")

    except InvalidToken:
        print("Erro: chave incorreta ou conteúdo inválido.")

if __name__ == "__main__":
    descriptografar_arquivo()
