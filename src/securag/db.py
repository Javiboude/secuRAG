import os

import psycopg
from dotenv import load_dotenv

load_dotenv()


def conectar():
    return psycopg.connect(
        host="127.0.0.1",
        port=5432,
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        dbname=os.environ["POSTGRES_DB"],
    )


if __name__ == "__main__":
    with conectar() as conexion:
        fila = conexion.execute(
            "SELECT extversion FROM pg_extension WHERE extname = 'vector'"
        ).fetchone()
        print("Versión de pgvector:", fila[0])