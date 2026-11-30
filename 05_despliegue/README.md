# Despliegue del tablero (Docker + AWS EC2)

El contenedor incluye la aplicación Dash (`04_producto_analitico/`), los modelos serializados
(`03_modelos_predictivos/modelos_serializados/`), la definición de la variable objetivo y
`data/processed/listings_clean.csv`.

## Local

Desde la raíz del repositorio:

```bash
docker build -f 05_despliegue/Dockerfile -t airbnb-gc-2026 .
docker run -d --name airbnb-gc-2026 -p 8050:8050 airbnb-gc-2026
```

Abrir `http://localhost:8050`. Con Docker Compose: `docker compose -f 05_despliegue/docker-compose.yml up --build -d`.

## AWS EC2

1. Instancia Ubuntu **t3.small o superior** (TensorFlow necesita ~1 GB de RAM; t2/t3.micro se queda sin memoria), disco de 16 GB.
2. Grupo de seguridad: abrir el puerto **8050** (TCP) además de SSH (22).
3. En la instancia:

```bash
sudo apt-get update && sudo apt-get install -y docker.io git
sudo usermod -aG docker ubuntu && newgrp docker
git clone https://github.com/caldeeh/airbnb-global-classroom-2026.git
cd airbnb-global-classroom-2026
docker build -f 05_despliegue/Dockerfile -t airbnb-gc-2026 .
docker run -d --restart unless-stopped --name airbnb-gc-2026 -p 8050:8050 airbnb-gc-2026
```

4. Abrir `http://<IP-pública-EC2>:8050` y guardar capturas en `evidencias/aws/` y `evidencias/docker/`.

## Mantenimiento

- Ver registros: `docker logs -f airbnb-gc-2026`
- Actualizar a la última versión: `git pull && docker build -f 05_despliegue/Dockerfile -t airbnb-gc-2026 . && docker rm -f airbnb-gc-2026 && docker run -d --restart unless-stopped --name airbnb-gc-2026 -p 8050:8050 airbnb-gc-2026`
- No guardar credenciales ni llaves `.pem` en el repositorio.
