# SecuRAG

Asistente que responde preguntas de seguridad web a partir de la documentación pública de OWASP. Cita siempre sus fuentes y, si la respuesta no está en los documentos, lo dice en lugar de inventarla.

> 🚧 Proyecto en desarrollo.

## Cómo funciona

1. **Preparación:** descarga los documentos de OWASP, los divide en fragmentos y guarda cada uno con un embedding, una lista de números que representa su significado.
2. **Consulta:** busca los fragmentos más parecidos a la pregunta y se los pasa a un LLM, que responde a partir de ellos y cita las fuentes.

Está hecho sin LangChain ni LlamaIndex, para entender y controlar cada paso.

## Tecnologías

- **Lenguaje y API:** Python y FastAPI
- **Base de datos:** PostgreSQL con pgvector
- **Embeddings:** modelo multilingüe en local
- **LLM:** mediante API, fácil de cambiar
- **Entorno y tests:** Docker Compose, uv y pytest

## Puesta en marcha

Necesitas Docker y uv.

1. Copia `.env.example` como `.env` y cambia la contraseña.
2. Ejecuta:

```bash
uv sync
docker compose up -d
docker compose exec db psql -U securag -d securag -c "CREATE EXTENSION IF NOT EXISTS vector;"
uv run python -m securag.db
```

Debe mostrar la versión de pgvector.