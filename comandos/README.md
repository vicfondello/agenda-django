# Iniciar o projeto Django

```bash
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install django
django-admin startproject project .
python manage.py startapp nameapp
```

# Configurar o Git

```bash
git config --global user.name "Seu nome"
git config --global user.email "seu_email@gmail.com"
git config --global init.defaultBranch main
```

# Configurar o .gitignore

Crie o `.gitignore` na raiz do projeto antes do primeiro `git add`.

# Subir o projeto

```bash
git init
git add .
git commit -m "Mensagem"
git remote add origin URL_DO_GIT
git push -u origin main
```

# Migrando a base de dados do Django

```bash
python manage.py makemigrations
python manage.py migrate
```

# Criando e modificando a senha de um super usuário Django

```bash
python manage.py createsuperuser
python manage.py changepassword USERNAME
```
