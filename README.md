# 📄 Auditor de Conformidade de Contratos com IA

Um assistente inteligente e de alta performance desenvolvido para automatizar a análise e auditoria de contratos legais, identificando cláusulas abusivas, riscos financeiros, inconformidades regulatórias e termos críticos de forma estruturada.

O projeto utiliza a infraestrutura de inferência ultra-rápida da **Groq** aliada ao modelo **Llama 3.3 70B** e validação estrita via **Pydantic**, garantindo respostas estruturadas em formato JSON/Schema prontos para integração.

---

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python 3.10+
- **Provedor de LLM:** [Groq Cloud](https://groq.com/) (Llama 3.3 70B Versatile)
- **Framework de Agentes/Prompts:** LangChain
- **Validação de Dados:** Pydantic v2
- **Interface Web:** Streamlit
- **Gerenciamento de Variáveis de Ambiente:** python-dotenv

---

## 🎯 Principais Funcionalidades

- **Análise Automática de Cláusulas Críticas:** Extração inteligente de rescisão, penalidades, reajustes e prazos.
- **Validação com Garanti de Schema (Structured Output):** Respostas forçadas no formato Pydantic, eliminando alucinações de formato.
- **Detecção de Riscos e Inconformidades:** Classificação de risco por níveis (Baixo, Médio, Alto) com sugestão de reescrita técnica.
- **Inferência Ultra-rápida:** Processamento em tempo real com baixa latência via Groq API.
- **Interface Amigável:** Dashboard interativo em Streamlit para upload de documentos e visualização rápida do relatório.

---

## 🏗️ Arquitetura e Fluxo de Dados

```text
[ Documento / Contrato ]
           │
           ▼
[ Interface Streamlit ]
           │
           ▼
[ LangChain Prompt Pipeline ] ──► [ Model: Llama-3.3-70b via Groq ]
                                                 │
                                                 ▼
[ Relatório Estruturado ] ◄─── [ Pydantic Output Parser ]


```
🚀 Como Executar o Projeto Localmente

1. Pré-requisitos
Certifique-se de ter instalado em sua máquina:

Python 3.10+

Git

2. Clonar o Repositório

git clone [https://github.com/elder-moura/auditor_de_contratos.git](https://github.com/elder-moura/auditor_de_contratos.git)
cd auditor_de_contratos

3. Configurar o Ambiente Virtual

# No Linux/Mac:
python3 -m venv .venv
source .venv/bin/activate

# No Windows (PowerShell):
python -m venv .venv
.venv\Scripts\Activate.ps1

4. Instalar as Dependências

pip install -r requirements.txt

5. Configurar as Variáveis de Ambiente

Crie um arquivo chamado .env na raiz do projeto seguindo o modelo do .env.example:

GROQ_API_KEY=gsk_sua_chave_groq_aqui

6. Executar a Aplicação

streamlit run app.py

📁 Estrutura do Repositório

auditor_de_contratos/
│
├── app.py              # Interface principal em Streamlit

├── schemas.py          # Modelos de dados Pydantic para saída estruturada

├── chain.py            # Pipelines e integração com a API Groq via LangChain

├── .gitignore          # Proteção para dados sensíveis e cache

├── .env.example        # Modelo de variáveis de ambiente

├── requirements.txt    # Dependências do projeto

└── README.md           # Documentação do repositório

👨‍💻 Autor
Desenvolvido por Elder Moura como parte do portfólio de projetos em Engenharia de Dados e Inteligência Artificial.

GitHub: @elder-moura

LinkedIn: Elder Moura
