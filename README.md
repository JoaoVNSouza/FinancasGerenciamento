# Finance — Gerenciamento Financeiro

Sistema web em **Django** para controle de finanças pessoais (ou de pequena empresa). Permite cadastrar **contas** em diferentes bancos, organizar gastos por **categorias**, lançar **entradas e saídas**, acompanhar o **extrato mensal** e **exportar relatórios em PDF**.

---

## 🪧 Funcionalidades

- **Painel principal (Home):** visão consolidada do saldo total das contas, total de entradas e total de saídas.
- **Contas bancárias:** cadastro de contas com apelido, banco (Nubank, Itaú, Bradesco, Caixa, Banco do Brasil ou outro), tipo (Pessoa Física / Pessoa Jurídica), saldo inicial e ícone.
- **Categorias de gastos:** criação de categorias com marcação de **gasto essencial** 
- **Lançamentos (Entradas e Saídas):** registro de movimentações vinculadas a uma conta e categoria, com data e descrição. O saldo da conta é atualizado automaticamente.
- **Extrato:** listagem dos lançamentos do mês com filtros por conta, categoria e período.
- **Exportação em PDF:** geração de extrato em PDF via WeasyPrint.
---

## 🧱 Estrutura do projeto

```
FinancasGerenciamento/
├── core/                # Configurações do Django (settings, urls, wsgi)
├── perfil/              # App de contas e categorias (Home, Gerenciar)
│   ├── models.py        # Categoria, Conta
│   ├── views.py         # home, gerenciar, deletar_conta, update_categoria
│   └── utils.py         # calcula_total (formatação pt-BR)
├── extrato/             # App de lançamentos e relatórios
│   ├── models.py        # Valores (entrada/saída)
│   └── views.py         # novo_valor, view_extrato, exportar_pdf
├── templates/           # Templates globais (base.html, 404.html)
├── static/              # CSS, JS, imagens e parciais
├── media/               # Uploads (ícones de contas)
├── manage.py
└── requirements.txt
```

### Rotas principais

| URL                                  | Descrição                                  |
| ------------------------------------ | ------------------------------------------ |
| `/perfil/home/`                      | Painel com saldo, entradas e saídas        |
| `/perfil/gerenciar/`                 | Cadastrar/listar contas e categorias       |
| `/perfil/deletar/<id>/`              | Excluir conta                              |
| `/perfil/update_categoria/<id>/`     | Alternar marcação de “essencial”           |
| `/extrato/novo_valor/`               | Lançar entrada ou saída                    |
| `/extrato/view_extrato/`             | Extrato do mês com filtros                 |
| `/extrato/exportar_pdf/`             | Baixar extrato em PDF                      |
| `/admin/`                            | Admin do Django                            |

---

## 🛠️ Stack

- **Python** 3.10+
- **Django** 5.2
- **PostgreSQL** (via `psycopg2`)
- **WeasyPrint** — geração de PDFs (requer GTK/Pango no Windows)
- **Pillow** — upload de imagens (ícones das contas)
- **Whitenoise**, **Waitress** e **Gunicorn** — servir estáticos e deploy
---


### 4. Migrar e subir o servidor

```powershell
python manage.py migrate
python manage.py createsuperuser   # opcional, para acessar /admin
python manage.py runserver
```

Acesse **http://127.0.0.1:8000/perfil/home/**.

---

## 📄 Exportação em PDF (WeasyPrint no Windows)

A rota `/extrato/exportar_pdf/` usa o **WeasyPrint**, que depende das bibliotecas nativas do **GTK3** (Pango, Cairo, GObject). No Windows, instale o **GTK3 Runtime** para que o PDF funcione:

- Baixe o instalador em: <https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer/releases>
- Após instalar, reinicie o terminal para o PATH ser atualizado.

Sem o GTK3 instalado, o restante do sistema funciona normalmente — apenas a rota de exportação retornará erro.

---

## ⚙️ Configurações relevantes

- `DEBUG = True` (ambiente de desenvolvimento — desligue em produção)
- `ALLOWED_HOSTS = ['*']` (ajuste em produção)
- Uploads ficam em `media/icones/`
- Estáticos servidos de `static/` (com Whitenoise pronto para produção)

---

## 📌 Observações

- Projeto pensado para **uso pessoal** ou de **pequenos negócios**, focado em simplicidade.
- A `SECRET_KEY` em `core/settings.py` é a gerada pelo `startproject` — **troque antes de subir para produção**.
- O `requirements.txt` lista pacotes sem versões fixas; recomenda-se gerar um `pip freeze > requirements.lock` para deploy reprodutível.
