import os
import sys
import ast
import subprocess
import importlib.util
import sysconfig


# ============================================================
# Bibliotecas padrão que não precisam ser instaladas via pip
# ============================================================
def obter_bibliotecas_padrao():
    """
    Retorna um conjunto com os nomes das bibliotecas padrão do Python.
    """
    libs = set(sys.builtin_module_names)

    try:
        stdlib_path = sysconfig.get_paths()["stdlib"]
        for nome in os.listdir(stdlib_path):
            if nome.endswith(".py"):
                libs.add(nome[:-3])
            elif os.path.isdir(os.path.join(stdlib_path, nome)):
                libs.add(nome)
    except Exception:
        pass

    return libs


# ============================================================
# Algumas bibliotecas têm nome de import diferente do nome pip
# ============================================================
MAPEAMENTO_PIP = {
    "PIL": "Pillow",
    "cv2": "opencv-python",
    "sklearn": "scikit-learn",
    "bs4": "beautifulsoup4",
    "docx": "python-docx",
    "pptx": "python-pptx",
    "yaml": "PyYAML",
    "fitz": "PyMuPDF",
    "dotenv": "python-dotenv",
    "serial": "pyserial",
    "Crypto": "pycryptodome",
    "mysql": "mysql-connector-python",
}


# ============================================================
# Listar arquivos .py da pasta atual
# ============================================================
def listar_arquivos_py():
    arquivo_atual = os.path.basename(__file__)

    arquivos = [
        arquivo for arquivo in os.listdir(".")
        if arquivo.endswith(".py") and arquivo != arquivo_atual
    ]

    return arquivos


# ============================================================
# Escolher arquivo se houver mais de um
# ============================================================
def escolher_arquivo(arquivos):
    if not arquivos:
        print("Nenhum arquivo .py encontrado na pasta atual.")
        sys.exit(1)

    if len(arquivos) == 1:
        print(f"Arquivo encontrado: {arquivos[0]}")
        return arquivos[0]

    print("\nArquivos Python encontrados:\n")

    for i, arquivo in enumerate(arquivos, start=1):
        print(f"{i}. {arquivo}")

    while True:
        escolha = input("\nDigite o número do arquivo que deseja verificar e executar: ")

        if escolha.isdigit():
            indice = int(escolha)

            if 1 <= indice <= len(arquivos):
                return arquivos[indice - 1]

        print("Opção inválida. Tente novamente.")


# ============================================================
# Extrair imports usando AST
# ============================================================
def extrair_imports(caminho_arquivo):
    """
    Lê o arquivo .py e extrai os imports principais.
    Exemplo:
        import pandas as pd -> pandas
        from matplotlib import pyplot -> matplotlib
    """
    imports = set()

    with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
        conteudo = arquivo.read()

    try:
        arvore = ast.parse(conteudo)
    except SyntaxError as erro:
        print(f"Erro de sintaxe no arquivo {caminho_arquivo}:")
        print(erro)
        sys.exit(1)

    for no in ast.walk(arvore):
        if isinstance(no, ast.Import):
            for alias in no.names:
                nome = alias.name.split(".")[0]
                imports.add(nome)

        elif isinstance(no, ast.ImportFrom):
            if no.module:
                nome = no.module.split(".")[0]
                imports.add(nome)

    return imports


# ============================================================
# Verificar se biblioteca está instalada
# ============================================================
def biblioteca_instalada(nome_import):
    return importlib.util.find_spec(nome_import) is not None


# ============================================================
# Instalar biblioteca via pip
# ============================================================
def instalar_biblioteca(nome_import):
    nome_pip = MAPEAMENTO_PIP.get(nome_import, nome_import)

    print(f"\nInstalando biblioteca ausente: {nome_pip}")

    try:
        subprocess.check_call([
            sys.executable,
            "-m",
            "pip",
            "install",
            nome_pip
        ])

        print(f"Biblioteca instalada com sucesso: {nome_pip}")
        return True

    except subprocess.CalledProcessError:
        print(f"Falha ao instalar: {nome_pip}")
        return False


# ============================================================
# Verificar e instalar dependências
# ============================================================
def verificar_dependencias(caminho_arquivo):
    print(f"\nVerificando dependências de: {caminho_arquivo}")

    imports = extrair_imports(caminho_arquivo)
    bibliotecas_padrao = obter_bibliotecas_padrao()

    faltando = []

    for biblioteca in sorted(imports):
        if biblioteca in bibliotecas_padrao:
            continue

        if biblioteca.startswith("_"):
            continue

        if not biblioteca_instalada(biblioteca):
            faltando.append(biblioteca)

    if not faltando:
        print("Todas as bibliotecas necessárias parecem estar instaladas.")
        return True

    print("\nBibliotecas ausentes detectadas:")
    for biblioteca in faltando:
        nome_pip = MAPEAMENTO_PIP.get(biblioteca, biblioteca)
        print(f"- import: {biblioteca}  |  pip: {nome_pip}")

    print("\nIniciando instalação automática...")

    sucesso_total = True

    for biblioteca in faltando:
        sucesso = instalar_biblioteca(biblioteca)

        if not sucesso:
            sucesso_total = False

    return sucesso_total


# ============================================================
# Executar o programa escolhido
# ============================================================
def executar_programa(caminho_arquivo):
    print(f"\nExecutando: {caminho_arquivo}\n")
    print("=" * 60)

    try:
        subprocess.call([sys.executable, caminho_arquivo])

    except KeyboardInterrupt:
        print("\nExecução interrompida pelo usuário.")

    except Exception as erro:
        print(f"\nErro ao executar o programa: {erro}")


# ============================================================
# Função principal
# ============================================================
def main():
    print("=" * 60)
    print("VERIFICADOR DE BIBLIOTECAS E EXECUTOR DE PROGRAMAS PYTHON")
    print("=" * 60)

    arquivos = listar_arquivos_py()
    arquivo_escolhido = escolher_arquivo(arquivos)

    dependencias_ok = verificar_dependencias(arquivo_escolhido)

    if dependencias_ok:
        executar_programa(arquivo_escolhido)
    else:
        print("\nNem todas as dependências foram instaladas.")
        resposta = input("Deseja tentar executar mesmo assim? [s/N]: ").strip().lower()

        if resposta == "s":
            executar_programa(arquivo_escolhido)
        else:
            print("Execução cancelada.")


if __name__ == "__main__":
    main()