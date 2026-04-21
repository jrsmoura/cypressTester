"""
cypressTester - Main Agent Runner
Executar: python main.py
"""
import os
from dotenv import load_dotenv
from agent import root_agent

# Carregar variáveis de ambiente
load_dotenv()


def main():
    """Função principal para executar o agente orquestrador"""
    print(" Iniciando cypressTester...")
    
    # Verificar se a API key está configurada
    if not os.getenv('GOOGLE_API_KEY'):
        print(" ERRO: GOOGLE_API_KEY não configurada no arquivo .env")
        print("Configure a chave da API antes de continuar.")
        return
    
    print(" Ambiente configurado")
    print("=" * 60)
    
    # Aqui você pode adicionar a lógica de execução do seu agente
    # Por exemplo:
    # response = root_agent.run("Seu prompt aqui")
    # print(response)
    
    print("
💡 Agente pronto para uso!")
    print("Edite este arquivo (main.py) para personalizar a execução.")


if __name__ == "__main__":
    main()
