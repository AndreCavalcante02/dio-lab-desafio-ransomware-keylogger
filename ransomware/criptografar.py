from cryptography.fernet import Fernet
from pathlib import Path

# Diretório onde estão os arquivos de teste
DIRETORIO_TESTE = Path(__file__).parent / "arquivos_teste"

# Arquivo original que será utilizado no laboratório
ARQUIVO_ORIGINAL = DIRETORIO_TESTE / "documento_teste.txt"

# Arquivo que receberá o conteúdo criptografado
ARQUIVO_CRIPTOGRAFADO = DIRETORIO_TESTE / "documento_teste.txt.fernet"

# Arquivo que armazenará a chave de recuperação
ARQUIVO_CHAVE = DIRETORIO_TESTE / "chave.key"

def criptografar_arquivo():
    # Verifica se o arquivo original existe
    if not ARQUIVO_ORIGINAL.exists():
        print("Erro: arquivo de teste não encontrado.")
        return

    # Gera uma chave criptográfica
    chave = Fernet.generate_key()

    # Salva a chave em um arquivo
    ARQUIVO_CHAVE.write_bytes(chave)

    # Cria o objeto responsável pela criptografia
    fernet = Fernet(chave)

    # Lê o conteúdo do arquivo original
    conteudo = ARQUIVO_ORIGINAL.read_bytes()

    # Criptografa o conteúdo em memória
    conteudo_criptografado = fernet.encrypt(conteudo)

    # Salva a cópia criptografada
    ARQUIVO_CRIPTOGRAFADO.write_bytes(conteudo_criptografado)

    print("Arquivo de teste criptografado com sucesso!")
    print(f"Arquivo original preservado: {ARQUIVO_ORIGINAL.name}")
    print(f"Arquivo criptografado: {ARQUIVO_CRIPTOGRAFADO.name}")
    print(f"Chave salva em: {ARQUIVO_CHAVE.name}")

if __name__ == "__main__":
    criptografar_arquivo()
