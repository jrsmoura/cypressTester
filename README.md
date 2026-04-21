# cypressTester

Projeto de automação de testes criado com QA Automator, baseado
em agentes do Google ADK.

##  Frameworks Configurados

- Cypress

##  Começando

### 1. Configure o ambiente

Certifique-se de ter Python 3.10+ instalado.

### 2. Configure as variáveis de ambiente

Edite o arquivo `.env` e adicione sua `GOOGLE_API_KEY`:

```
GOOGLE_API_KEY=sua_chave_aqui
```

Para obter uma chave da API do Google:
1. Acesse [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Crie uma nova chave de API
3. Copie e cole no arquivo .env

### 3. Execute o agente

```bash
adk web
```

##  Estrutura do Projeto

```
cypressTester/
├── agent.py                # Agente orquestrador principal
├── prompt.py               # Configuração de prompts do orquestrador
├── main.py                 # Script de execução
├── tools.py                # Ferramentas customizadas
├── prompts/                # Prompts do sistema
│   └── prmt_main.py       # Prompts principais
├── subagent/              # Sub-agentes especializados
│   ├── cypress_subagent/  # Sub-agente Cypress (se selecionado)
│   └── karate_subagent/   # Sub-agente Karate (se selecionado)
├── .env                    # Variáveis de ambiente
└── requirements.txt        # Dependências Python
```

##  Como Funciona

Este projeto utiliza uma arquitetura de **agentes orquestradores**:

1. **Agente Orquestrador** (`agent.py`): Recebe as requisições do usuário e
identifica qual framework é mais adequado
2. **Sub-agentes Especializados** (`subagent/`): Cada um especializado em
gerar testes para um framework específico

##  Uso

Edite o arquivo `main.py` para customizar a execução do seu agente. Você pode:

- Adicionar prompts personalizados
- Integrar com outras ferramentas
- Automatizar fluxos de trabalho
- Criar novos sub-agentes

## ️ Desenvolvimento

### Adicionando Novos Sub-agentes

1. Crie um novo diretório em `subagent/`
2. Implemente `agent.py`, `prompt.py` e `prompts/`
3. Registre o sub-agente no orquestrador

### Personalizando Prompts

Edite os arquivos em `prompts/` para ajustar o comportamento do sistema.

##  Recursos

- [Documentação Google ADK](https://google.github.io/genai-agents/)
- [QA Automator](https://github.com/seu-usuario/qa-automator)

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues e pull
requests.

##  Licença

Este projeto foi gerado pelo QA Automator.
