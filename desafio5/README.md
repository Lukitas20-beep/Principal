## 🟢 Desafio 5 — JWT + Comunicação Segura entre Microsserviços
Objetivo:

Criar:

auth-service → gera tokens e expõe chave pública

data-service → valida tokens chamando auth-service

Rodar:
docker compose up -d --build


Gerar token:

curl -X POST http://localhost:3001/token -d "{\"username\":\"lucas\"}"


Validar:

curl http://localhost:3002/data -H "Authorization: Bearer TOKEN"