# Cinepolis Natal API

API REST para o sistema de bilheteria do cinema Cinepolis Natal.

## Stack

- Python 3.13
- Django 6
- Django REST Framework
- JWT com SimpleJWT
- Documentacao OpenAPI/Swagger com drf-spectacular
- Banco relacional com suporte a PostgreSQL via `DATABASE_URL`
- Gerenciamento de dependencias com `requirements.txt`

## Casos de uso implementados

1. Registro e login com JWT.
2. Listagem de filmes disponiveis (publico).
3. Listagem de sessoes por filme (publico).
4. Mapa de assentos por sessao com status `disponivel`, `reservado`, `comprado`.
5. Reserva temporaria de assento por 10 minutos (lock em banco para estagiario).
6. Checkout sem pagamento com geracao de ingresso unico.
7. Portal "Meus Ingressos" com filtro `proximos`, `historico` e `todos`.

## Setup rapido

1. Crie e ative um ambiente virtual.
2. Instale dependencias:

```bash
pip install -r requirements.txt
```

3. Configure as variaveis de ambiente (copie de `.env.example`).
4. Rode migracoes:

```bash
python manage.py migrate
```

5. Execute a API:

```bash
python manage.py runserver
```

## Banco de dados

A aplicacao usa `DATABASE_URL` e aceita PostgreSQL.

Exemplo:

```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/b2bit
```

Se `DATABASE_URL` nao estiver definida, a aplicacao usa por padrao `postgresql://postgres:postgres@localhost:5432/b2bit`.

## Endpoints

Base URL: `/api/`

- `POST /api/autenticacao/cadastro/`
- `POST /api/autenticacao/login/`
- `POST /api/autenticacao/atualizar-token/`
- `GET /api/filmes/`
- `GET /api/filmes/{movie_id}/sessoes/`
- `GET /api/sessoes/{session_id}/assentos/`
- `POST /api/sessoes/{session_id}/reservar/`
- `POST /api/sessoes/{session_id}/checkout/`
- `GET /api/ingressos/meus/?status=proximos|historico|todos`

## Documentacao da API

- Swagger UI (visual): `/api/docs/` ou `/swagger/`
- ReDoc (visual): `/redoc/`
- Schema OpenAPI bruto (YAML/JSON): `/api/schema/`


## Fluxo recomendado de uso

1. Registrar usuario.
2. Fazer login e copiar o `access` token JWT.
3. Enviar header `Authorization: Bearer <token>` nas rotas protegidas.
4. Ver filmes e sessoes.
5. Reservar assento.
6. Fazer checkout.
7. Consultar meus ingressos.
