# Agenda

Agenda de contatos desenvolvida em Django como projeto do curso de Desenvolvimento Web. O app `contact` concentra o cadastro de contatos, com um model `Contact` já implementado.

## Tecnologias

- Python 3
- Django
- SQLite (banco padrão do Django)

## Estrutura

```
agenda-django/
├── contact/          # app principal: model Contact
├── project/          # configurações do projeto (settings, urls)
├── base_templates/   # templates base
├── base_static/      # arquivos estáticos base
├── static/           # arquivos estáticos
├── media/            # arquivos enviados pelos usuários
├── utils/            # utilitários
├── comandos/         # comandos auxiliares
├── manage.py
├── .env-example      # modelo das variáveis de ambiente
└── README.md
```

## Como rodar

1. Clone o repositório e entre na pasta:

   ```bash
   git clone https://github.com/vicfondello/agenda-django.git
   cd agenda-django
   ```

2. Crie e ative um ambiente virtual:

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Linux/macOS
   .venv\Scripts\activate         # Windows
   ```

3. Instale as dependências:

   ```bash
   pip install django
   ```

4. Copie o arquivo de variáveis de ambiente e preencha os valores:

   ```bash
   cp .env-example .env
   ```

   O arquivo `.env` não vai para o Git, por isso cada pessoa precisa criar o seu.

5. Aplique as migrações e rode o servidor:

   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

6. Acesse em `http://127.0.0.1:8000/`.

## Configurações

- `LANGUAGE_CODE` e `TIME_ZONE` ajustados em `settings.py`.

## Autor

Victor Fondello. Projeto de estudo.
