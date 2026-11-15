# Despliegue inicial

Desde la raíz del repositorio:

```bash
docker build -f 05_despliegue/Dockerfile -t airbnb-gc-2026 .
docker run --rm -p 8050:8050 airbnb-gc-2026
```

Con Docker Compose:

```bash
docker compose -f 05_despliegue/docker-compose.yml up --build
```

Abrir `http://localhost:8050`. Este es únicamente un esqueleto de Dash; antes de AWS se deben integrar modelos serializados, datos/recursos requeridos, configuración y pruebas. No guardar credenciales en el repositorio.
