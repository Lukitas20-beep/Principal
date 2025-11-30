## ✅ Desafio 1 — Comunicação Client → Server
Objetivo:

Criar dois containers:

Server (Flask) → expõe API

Client (Python) → chama o server pela rede Docker

Rodar:
docker network create rede-desafio1
docker build -t desafio1-server ./desafio1/server
docker build -t desafio1-client ./desafio1/client

docker run -d --name server --network rede-desafio1 -p 8080:8080 desafio1-server
docker run -d --name client --network rede-desafio1 desafio1-client

docker logs -f client