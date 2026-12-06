# EvoluiCode

Plataforma educacional para aprendizagem dos fundamentos de Python. O estudante escolhe um assunto, resolve exercícios, executa seu código, confere os testes e explica com suas palavras o raciocínio utilizado.

## Tecnologias

- **Frontend:** HTML5, CSS3 e JavaScript.
- **Execução dos exercícios:** Skulpt no navegador.
- **Backend:** Python + FastAPI.
- **Tutora Kaia:** endpoints preparados para futura integração com IA.

## Estrutura

```text
EvoluiCode/
├── frontend/
│   └── index.html
├── backend/
│   ├── .env.example
│   ├── requirements.txt
│   └── app/
│       ├── __init__.py
│       ├── main.py
│       ├── schemas.py
│       ├── api/
│       │   ├── __init__.py
│       │   └── routes.py
│       └── services/
│           ├── __init__.py
│           └── ai_service.py
└── README.md
```

## Como executar

Requisitos: Python 3.10 ou superior.

1. Abra um terminal na pasta `EvoluiCode`.
2. Crie e ative um ambiente virtual:

### Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows

```powershell
python -m venv .venv
.venv\Scripts\activate
```

3. Instale as dependências:

```bash
pip install -r backend/requirements.txt
```

4. Inicie o servidor:

```bash
uvicorn app.main:app --app-dir backend --reload
```

5. Acesse:

- Aplicação: http://127.0.0.1:8000
- Documentação da API: http://127.0.0.1:8000/docs
- Verificação do backend: http://127.0.0.1:8000/api/health

## O que já funciona no frontend

- Navegação e filtros de exercícios por assunto e dificuldade.
- Editor de código Python no navegador.
- Execução de código e comparação com casos de teste.
- Exibição de erros e resultados.
- Dicas locais para os exercícios.
- Explicações locais dos conceitos.
- Avaliação orientativa da explicação escrita pelo estudante.
- Tema visual e interface responsiva.

A execução é feita no navegador por meio do Skulpt. Portanto, neste estágio o backend não executa código Python enviado pelo estudante.

## API preparada para a IA

### `POST /api/tutor/chat`

Recebe a mensagem do estudante, o exercício atual, o código e o resultado dos testes.

Exemplo de corpo:

```json
{
  "message": "Não entendi por que meu for não funciona.",
  "exercise": {
    "id": 1001,
    "title": "Dobro de um número",
    "topic": "var",
    "statement": "Leia um inteiro e imprima o dobro.",
    "difficulty": "Fácil"
  },
  "code": "numero = int(input())\nprint(numero * 2)",
  "last_result": "Todos os testes passaram",
  "conversation": []
}
```

### `POST /api/tutor/feedback`

Receberá o código, o resultado da execução e a explicação do estudante para produzir feedback personalizado.

**Importante:** as rotas estão criadas, mas retornam HTTP 501 até que a integração com um provedor de IA seja implementada em `backend/app/services/ai_service.py`.

## Próxima etapa: integrar a Kaia

A integração deverá permitir:

1. Responder dúvidas em linguagem adequada a iniciantes.
2. Explicar conceitos de Python com exemplos.
3. Oferecer dicas progressivas sem entregar a resposta de imediato.
4. Analisar o código e as mensagens de erro.
5. Comparar a solução com o enunciado e os testes.
6. Avaliar a explicação do estudante e apontar o que precisa ser melhor explicado.
7. Manter o contexto da conversa e do exercício atual.

A chave do provedor de IA deve ficar exclusivamente no backend, em variável de ambiente.
