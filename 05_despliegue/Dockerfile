FROM python:3.11-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
COPY 04_producto_analitico /app/04_producto_analitico
EXPOSE 8050
CMD ["python", "04_producto_analitico/app.py"]
