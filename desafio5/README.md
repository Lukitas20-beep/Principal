📌 Desafio 5 — Microsserviços com Autenticação JWT (Docker + Python)

Este projeto implementa dois microsserviços simples usando Flask, JWT e Docker Compose:

auth-service → responsável por gerar tokens JWT válidos

data-service → fornece dados protegidos e exige um token JWT válido

A comunicação entre os serviços ocorre via HTTP.

📁 Estrutura do Projeto
desafio5/
│
├── auth-service/
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── data-service/
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── docker-compose.yml
└── README.md   <-- (este arquivo)

🚀 Como rodar o projeto

Certifique-se de ter instalado:

Docker

Docker Compose

PowerShell (Windows)

Depois, no diretório raiz:

docker compose up --build -d


Isso irá:

✔ Construir as imagens
✔ Criar a rede
✔ Subir os containers
✔ Expor as portas:

3001 → auth-service

3002 → data-service

🔑 1. Gerar um Token JWT (auth-service)
▶️ PowerShell (RECOMENDADO no Windows)
Invoke-WebRequest `
  -Uri "http://localhost:3001/token" `
  -Method POST `
  -Headers @{ "Content-Type" = "application/json" } `
  -Body '{"username":"lucas"}'


Você receberá algo assim:

{"token":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."}


Copie apenas o valor do token.

▶️ Com curl.exe (Windows)
curl.exe -X POST 'http://localhost:3001/token' -H "Content-Type: application/json" -d "{\"username\":\"lucas\"}"

📥 2. Acessar o Serviço Protegido (data-service)

Agora utilize o token gerado acima:

▶️ PowerShell:
Invoke-WebRequest `
  -Uri "http://localhost:3002/data" `
  -Headers @{ "Authorization" = "Bearer SEU_TOKEN_AQUI" }

▶️ curl.exe (Windows):
curl.exe 'http://localhost:3002/data' -H "Authorization: Bearer SEU_TOKEN_AQUI"

✔️ Resposta esperada

Se o token for válido:

{"message": "Acesso permitido com JWT válido!"}


Se o token estiver errado/ausente:

{"error":"Token inválido","details":"Not enough segments"}

🛑 Parar os serviços
docker compose down

🧪 Testando tudo automaticamente (Opcional)

Crie o arquivo test.ps1:

$token = (Invoke-WebRequest `
    -Uri "http://localhost:3001/token" `
    -Method POST `
    -Headers @{ "Content-Type" = "application/json" } `
    -Body '{"username":"lucas"}').Content | ConvertFrom-Json

"Token gerado: $($token.token)"

Invoke-WebRequest `
  -Uri "http://localhost:3002/data" `
  -Headers @{ "Authorization" = "Bearer $($token.token)" }


Execute:

./test.ps1

🧱 Tecnologias Utilizadas

Python 3.11

Flask

PyJWT

Docker & Docker Compose

Microsserviços

PowerShell (para testar no Windows)

📚 Objetivo do Desafio

Este desafio demonstra:

Arquitetura de microsserviços simples

Autenticação via JWT

Criação de containers isolados

Comunicação entre serviços

Boas práticas usando Docker Compose
