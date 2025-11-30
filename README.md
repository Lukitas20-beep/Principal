📘 Repositório de Desafios — Arquitetura de Software

Este repositório reúne todos os desafios desenvolvidos durante os estudos de Arquitetura de Software, incluindo padrões, microsserviços, containers, autenticação e práticas essenciais para desenvolvimento backend moderno.

Cada desafio está em sua própria pasta, com README individual explicando implementação, arquitetura e como executar.

📁 Estrutura Geral do Repositório
arq_principal/
│
├── desafio1/
│   └── README.md
│
├── desafio2/
│   └── README.md
│
├── desafio3/
│   └── README.md
│
├── desafio4/
│   └── README.md
│
├── desafio5/
│   └── README.md
│
└── README.md   <-- (este arquivo)

🧩 Resumo dos Desafios
✅ Desafio 1 — Agrupamento de Serviços

Organização conceitual de módulos, responsabilidades e camadas dentro de um sistema.
Exercício focado em separação de responsabilidades e design modular.

✅ Desafio 2 — Organização Humana vs. Técnica

Mapeamento de equipes e responsabilidades dentro de uma arquitetura de software.
Foca em:

Times multifuncionais

Comunicação

Divisão por domínios

Relação entre pessoas e estrutura técnica

✅ Desafio 3 — Preparação para Microsserviços

Transformação de um sistema monolítico em um modelo que facilite:

Deployment independente

Isolamento de domínio

Fronteiras bem definidas

Escalabilidade futura

✅ Desafio 4 — Dois Serviços Isolados com Docker

Primeiro contato real com microsserviços usando:

Docker

Dockerfiles individuais

docker-compose

Comunicação entre serviços

Inclui dois serviços simples em Python.

✅ Desafio 5 — Microsserviços com Autenticação JWT

Evolução do desafio 4, adicionando:

Autenticação JWT

Serviço auth-service (gera tokens)

Serviço data-service (valida tokens)

Comunicação HTTP interna

Testes com PowerShell / curl

É um sistema funcional completo com dois serviços independentes, containerizados e protegidos.

🚀 Como rodar todos os desafios

Cada desafio possui seu próprio README, mas aqui vai um guia geral:

▶️ Entrar no diretório do desafio desejado:
cd desafio5

▶️ Subir os serviços (quando houver Docker):
docker compose up --build -d


Para parar:

docker compose down

📚 Tecnologias utilizadas ao longo dos desafios

Python

Flask

PyJWT

Docker

Docker Compose

Arquitetura de microsserviços

Boas práticas de design

Padrões de responsabilidade

Scripts Bash / PowerShell

🏆 Objetivo Geral do Repositório

Este repositório documenta a evolução dos conceitos essenciais de arquitetura:

Modulação

Separação de responsabilidades

Fronteiras de contexto

Deploy independente

Comunicação entre serviços

Autenticação e segurança

Containerização e ambiente isolado

O conjunto dos desafios mostra a progressão natural de um sistema monolítico → modular → distribuído → autenticado e escalável.
