# agent.py
import os
from dotenv import load_dotenv
from langchain.prompts import PromptTemplate
from langchain.llms import AzureOpenAI
from langchain.chains import LLMChain

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

# --- Configuração do Azure OpenAI ---
# Certifique-se de que estas variáveis estão no seu arquivo .env
AZURE_OPENAI_DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_API_VERSION = "2023-05-15" # Verifique a versão na sua configuração

llm = AzureOpenAI(
    deployment_name=AZURE_OPENAI_DEPLOYMENT_NAME,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    openai_api_key=AZURE_OPENAI_API_KEY,
    openai_api_version=AZURE_OPENAI_API_VERSION,
)

def gerar_testes_pytest(codigo_fonte: str) -> str:
    """
    Gera testes unitários em pytest para o código Python fornecido.
    """
    template = """
    Você é um especialista em testes de software e sua tarefa é gerar testes unitários
    em Python usando a biblioteca `pytest` para o código fornecido.

    Instruções:
    1. A primeira linha do arquivo deve ser `import pytest`.
    2. Crie funções de teste usando a convenção `def test_nomedafuncao()`.
    3. Inclua testes para cenários de sucesso (happy path).
    4. Inclua testes para cenários de falha ou casos de erro (edge cases), usando `pytest.raises`.
    5. O código deve ser puro Python, sem texto adicional.

    Código para testes:
    {codigo}

    ---
    """

    prompt = PromptTemplate(template=template, input_variables=["codigo"])
    llm_chain = LLMChain(prompt=prompt, llm=llm)

    testes_gerados = llm_chain.run(codigo=codigo_fonte)
    return "import pytest\n\n" + testes_gerados

if __name__ == "__main__":
    # Carrega o código do arquivo app.py
    try:
        with open("app.py", "r") as f:
            codigo_exemplo = f.read()

        # Gera os testes
        print("Gerando testes. Por favor, aguarde...")
        testes = gerar_testes_pytest(codigo_exemplo)

        # Salva em um arquivo de teste
        with open("test_app.py", "w") as f:
            f.write(testes)
        
        print("\nTestes gerados e salvos em test_app.py.")
        print("Para executá-los, use o comando: pytest")

    except FileNotFoundError:
        print("Erro: O arquivo 'app.py' não foi encontrado. Certifique-se de que ele está na mesma pasta que 'agent.py'.")
    except Exception as e:
        print(f"Ocorreu um erro ao gerar os testes: {e}")