# Tablero Dash – Reto Global Classroom Airbnb 2026 (Chicago)
# Construir desde la raíz del repositorio:
#   docker build -f 05_despliegue/Dockerfile -t airbnb-gc-2026 .
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    TF_CPP_MIN_LOG_LEVEL=2

# Usuario sin privilegios que ejecuta el tablero
RUN adduser --disabled-password --gecos '' dash-user

WORKDIR /app

# 1. Dependencias
COPY 05_despliegue/requirements-tablero.txt /app/requirements-tablero.txt
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r /app/requirements-tablero.txt

# 2. Aplicación, modelos serializados y datos del tablero
COPY 04_producto_analitico/app.py /app/04_producto_analitico/app.py
COPY 04_producto_analitico/assets /app/04_producto_analitico/assets
COPY 03_modelos_predictivos/modelos_serializados /app/03_modelos_predictivos/modelos_serializados
COPY 03_modelos_predictivos/02_clasificacion/resultados/definicion_variable_objetivo.json /app/03_modelos_predictivos/02_clasificacion/resultados/definicion_variable_objetivo.json
COPY data/processed/listings_clean.csv /app/data/processed/listings_clean.csv

RUN chown -R dash-user:dash-user /app
USER dash-user

EXPOSE 8050

# 3. Servidor de producción (1 worker: la red neuronal se carga una sola vez en memoria)
CMD ["gunicorn", "--chdir", "04_producto_analitico", "app:server", "--bind", "0.0.0.0:8050", "--workers", "1", "--threads", "4", "--timeout", "120"]
