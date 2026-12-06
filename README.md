# &lt;/&gt; EvoluiCode

Plataforma web para iniciantes praticarem Python, com testes automáticos e o apoio da **Kaia**, uma tutora com Inteligência Artificial.

🔗 **Acesse:** https://evoluicode.onrender.com/

## Sobre o Projeto

Aprender a programar vai além de chegar à resposta certa: é preciso entender o próprio raciocínio. No EvoluiCode, o estudante escreve o código, testa, recebe orientação e explica com as próprias palavras o que fez.

A Kaia não entrega a solução pronta. Ela dá dicas graduais e faz perguntas que ajudam o estudante a pensar.

## Como Funciona?

1. **Escolha um exercício:** pode filtrar por tema e dificuldade.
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

