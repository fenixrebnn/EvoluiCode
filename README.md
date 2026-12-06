# &lt;/&gt; EvoluiCode

Plataforma web para iniciantes praticarem Python, com testes automáticos e o apoio da **Kaia**, uma tutora com Inteligência Artificial.

🔗 **Acesse:** [COLE AQUI O LINK DO RENDER]

## Sobre o Projeto

Aprender a programar vai além de chegar à resposta certa: é preciso entender o próprio raciocínio. No EvoluiCode, o estudante escreve o código, testa, recebe orientação e explica com as próprias palavras o que fez.

A Kaia não entrega a solução pronta. Ela dá dicas graduais e faz perguntas que ajudam o estudante a pensar.

## Como Funciona?

1. **Escolha um exercício:** filtre por tema e dificuldade.
2. **Escreva e execute:** o código Python roda no próprio navegador e passa por testes automáticos.
3. **Receba orientação:** quando um teste falha, a Kaia comenta o que pode estar errado e sugere o próximo passo.
4. **Explique seu código:** a plataforma pontua automaticamente a explicação e a Kaia faz um comentário personalizado.

## Principais Funcionalidades

* 📚 **200 exercícios:** nos níveis fácil, médio e difícil.
* ✅ **Testes automáticos:** comparação entre o resultado esperado e o obtido.
* 💬 **Chat com a Kaia:** dúvidas sobre conceitos e sobre o exercício aberto.
* 💡 **Dicas graduais:** até três por exercício.
* 📝 **Avaliação da explicação:** pontuação automática e comentário por IA.
* 💾 **Salvamento no navegador:** código, explicação, resultados e feedbacks são recuperados ao reabrir o exercício.
* 🎨 **Tema claro e escuro.**

### Temas

Variáveis, tipos e operadores · Estrutura sequencial · Estrutura de controle · Estrutura de repetição · Strings · Listas e tuplas · Dicionários · Funções · Recursividade

## Tecnologias

* **Frontend:** HTML, CSS e JavaScript
* **Execução de Python no navegador:** Skulpt
* **Backend:** Python com FastAPI
* **Inteligência Artificial:** Google Gemini
* **Hospedagem:** Render

## Como Executar Localmente

### Pré-requisitos

* Python 3.10 ou superior
* Git
* Uma chave de API do Google Gemini, criada no [Google AI Studio](https://aistudio.google.com/)

### Passo a passo (Linux)

1. Clone o repositório:

```bash
git clone https://github.com/fenixrebnn/EvoluiCode.git
cd EvoluiCode
```

2. Crie e ative o ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Instale as dependências:

```bash
pip install -r backend/requirements.txt
```

4. Crie o arquivo `backend/.env` com a sua chave:

```env
GEMINI_API_KEY=sua_chave_aqui
```

5. Inicie o servidor:

```bash
uvicorn app.main:app --app-dir backend --reload
```

6. Abra `http://127.0.0.1:8000` no navegador.

> Nunca envie o arquivo `backend/.env` para o GitHub.

## Estrutura do Projeto

```text
EvoluiCode/
├── frontend/
│   └── index.html
└── backend/
    ├── requirements.txt
    ├── .env.example
    └── app/
        ├── main.py
        ├── schemas.py
        ├── api/routes.py
        └── services/ai_service.py
```

## Observações

* O progresso fica salvo apenas no navegador utilizado.
* É necessária conexão com a internet para executar o código e conversar com a Kaia.
* A hospedagem gratuita pode levar cerca de um minuto para responder no primeiro acesso.

## Equipe

Trabalho acadêmico da Universidade de Brasília (UnB).

* [NOMES DA EQUIPE]
