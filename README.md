# Banking API - Sistema Bancário com FastAPI

API REST para gerenciamento de transações bancárias com autenticação JWT.

## 🚀 Funcionalidades

- **Autenticação JWT**: Login seguro com token de acesso
- **Transações Bancárias**: Depósitos e saques
- **Extrato**: Visualização completa do histórico de transações
- **Validações**: Verificação de saldo para saques
- **Banco de Dados**: SQLite com usuário padrão pré-configurado

## 📋 Pré-requisitos

- Python 3.8 ou superior
- Poetry (gerenciador de dependências)

## 🔧 Instalação

1. **Clone o repositório** (ou navegue até a pasta do projeto)

2. **Instale as dependências com Poetry**:
```bash
poetry install
```

## ▶️ Executando a Aplicação

Execute o servidor FastAPI com Poetry:

```bash
poetry run uvicorn src.main:app --reload
```

Ou ative o ambiente virtual do Poetry:
```bash
poetry shell
uvicorn src.main:app --reload
```

A API estará disponível em: `http://localhost:8000`

## 📚 Documentação da API

Acesse a documentação interativa (Swagger UI):
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔑 Credenciais Padrão

O sistema vem com um usuário pré-configurado:
- **Username**: `admin`
- **Password**: `admin123`
- **Saldo Inicial**: R$ 1.000,00

## 📖 Endpoints

### 1. Login
```http
POST /login
Content-Type: application/json

{
  "username": "admin",
  "password": "admin123"
}
```

**Resposta**:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 2. Criar Transação (Protegida)
```http
POST /transactions
Authorization: Bearer <seu_token_jwt>
Content-Type: application/json

{
  "type": "deposit",
  "amount": 500.00
}
```

**Tipos de transação**:
- `deposit`: Depósito (adiciona dinheiro)
- `withdraw`: Saque (remove dinheiro, requer saldo)

**Resposta**:
```json
{
  "message": "Transaction deposit completed successfully",
  "new_balance": 1500.00,
  "transaction": {
    "id": 1,
    "user_id": 1,
    "type": "deposit",
    "amount": 500.00,
    "timestamp": "2025-11-10T12:30:00"
  }
}
```

### 3. Consultar Extrato (Protegida)
```http
GET /transactions
Authorization: Bearer <seu_token_jwt>
```

**Resposta**:
```json
[
  {
    "id": 2,
    "user_id": 1,
    "type": "withdraw",
    "amount": 200.00,
    "timestamp": "2025-11-10T13:00:00"
  },
  {
    "id": 1,
    "user_id": 1,
    "type": "deposit",
    "amount": 500.00,
    "timestamp": "2025-11-10T12:30:00"
  }
]
```

### 4. Consultar Saldo (Protegida)
```http
GET /balance
Authorization: Bearer <seu_token_jwt>
```

**Resposta**:
```json
{
  "username": "admin",
  "balance": 1300.00
}
```

## 🧪 Testando a API

### Usando cURL

1. **Fazer Login**:
```bash
curl -X POST "http://localhost:8000/login" -H "Content-Type: application/json" -d "{\"username\":\"admin\",\"password\":\"admin123\"}"
```

2. **Fazer um Depósito**:
```bash
curl -X POST "http://localhost:8000/transactions" -H "Authorization: Bearer SEU_TOKEN_AQUI" -H "Content-Type: application/json" -d "{\"type\":\"deposit\",\"amount\":500}"
```

3. **Fazer um Saque**:
```bash
curl -X POST "http://localhost:8000/transactions" -H "Authorization: Bearer SEU_TOKEN_AQUI" -H "Content-Type: application/json" -d "{\"type\":\"withdraw\",\"amount\":200}"
```

4. **Ver Extrato**:
```bash
curl -X GET "http://localhost:8000/transactions" -H "Authorization: Bearer SEU_TOKEN_AQUI"
```

### Usando a Interface Swagger

1. Acesse http://localhost:8000/docs
2. Clique em **POST /login**
3. Clique em "Try it out"
4. Use as credenciais padrão e execute
5. Copie o `access_token` da resposta
6. Clique no botão "Authorize" no topo da página
7. Cole o token e clique em "Authorize"
8. Agora você pode testar os outros endpoints!

## 🗂️ Estrutura do Projeto

```
PythonDioDesafioBancarioAsync/
├── src/
│   ├── __init__.py
│   ├── main.py          # Aplicação principal e rotas
│   ├── models.py        # Modelos do banco de dados
│   ├── schemas.py       # Schemas Pydantic para validação
│   ├── database.py      # Configuração do banco de dados
│   └── auth.py          # Autenticação JWT
├── requirements.txt     # Dependências do projeto
├── pyproject.toml       # Configuração do projeto
├── README.md            # Documentação
├── run.ps1             # Script PowerShell para executar
└── banking.db          # Banco de dados SQLite (criado automaticamente)
```

## 🔒 Segurança

- Senhas são armazenadas com hash bcrypt
- Tokens JWT com expiração de 30 minutos
- Validação de entrada com Pydantic
- Rotas protegidas por autenticação

## 🛠️ Tecnologias Utilizadas

- **FastAPI**: Framework web moderno e rápido
- **SQLAlchemy**: ORM para banco de dados
- **SQLite**: Banco de dados leve
- **JWT (python-jose)**: Autenticação com tokens
- **Passlib**: Hash de senhas
- **Pydantic**: Validação de dados
- **Uvicorn**: Servidor ASGI

## 📝 Notas

- O banco de dados `banking.db` é criado automaticamente na primeira execução
- O usuário padrão é criado automaticamente se não existir
- Os tokens JWT expiram após 30 minutos
- Todas as transações são registradas no banco de dados

## 🤝 Contribuindo

Sinta-se à vontade para contribuir com melhorias!

## 📄 Licença

Este projeto foi desenvolvido para fins educacionais.
