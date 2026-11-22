# Reto Global Classroom – Analítica de Airbnb 2026

## 1. Descripción del proyecto

Desarrollar, entre el **7 de noviembre y el 3 de diciembre de 2026**, un producto analítico basado en datos públicos de Airbnb en **Chicago, Estados Unidos**, orientado a apoyar a anfitriones independientes en la toma de decisiones sobre precios y posicionamiento competitivo de sus alojamientos.

El producto integrará análisis exploratorio de datos, modelos predictivos de regresión y clasificación, un tablero interactivo desarrollado en Dash y un prototipo desplegado en AWS mediante contenedores Docker.

### Usuario objetivo

Anfitriones independientes de Airbnb que administran habitaciones o alojamientos y buscan establecer precios de referencia y comprender cómo las características de sus propiedades se relacionan con el mercado.

### Preguntas de negocio

1. **Precio de referencia:** ¿Cuál sería el precio de referencia por noche para un alojamiento en Airbnb, considerando su ubicación, tipo de propiedad, capacidad y demás características relevantes?
2. **Factores asociados al precio:** ¿Cuáles son las características de los alojamientos y del mercado que presentan mayor relación con el precio por noche de las propiedades publicadas en Airbnb?
3. **Clasificación de alojamientos:** ¿Qué características permiten clasificar un alojamiento como recomendado o no recomendado desde la perspectiva de un anfitrión que busca posicionar competitivamente su propiedad en Airbnb?

La definición operacional de las categorías “recomendado” y “no recomendado” deberá ser establecida y justificada por el equipo con base en las variables disponibles.

### Alcance geográfico y datos seleccionados

- **Ciudad:** Chicago, Estados Unidos.
- **Fuente:** [Inside Airbnb – Get the Data](https://insideairbnb.com/get-the-data/).
- **Conjunto de datos:** `listings.csv.gz` (datos detallados de anuncios).
- **Fecha de corte de los datos (Inside Airbnb):** 19 de septiembre de 2026 (`scrape_id` 20260919134040).
- **Archivo local:** `data/raw/listings_Chicago.csv.gz`.
- **Registros identificados en la auditoría inicial:** 8.695 anuncios y 90 variables.
- **Registros con precio válido después de la preparación:** 7.452.
- **Registros excluidos del conjunto de análisis de precio por ausencia de precio válido:** 1.243.

La ciudad seleccionada para el desarrollo del proyecto es Chicago. La auditoría inicial y el proceso de selección y preparación de los datos se documentan en el notebook `01_ingenieria_datos/notebooks/02_limpieza_transformacion.ipynb`.

## 2. Fechas de entrega

| Entregable | Fecha indicada en la guía |
|---|---|
| Etapa 2 – extracción, limpieza y transformación | 23 de noviembre de 2026 |
| Etapas 1, 3, 4, 5, 6, 7 y entregables asociados | 30 de noviembre de 2026 |
| Presentación final (máximo 10 minutos) | 3 de diciembre de 2026 |

Las fechas corresponden a la guía del proyecto; cualquier actualización debe confirmarse con los profesores. El plan de trabajo, cronograma y responsabilidades del equipo se encuentra en el Project Charter (`00_gestion_proyecto/documentos/project_charter.pdf`).

## 3. Roles y coordinación

Todos los integrantes participan en **Análisis de negocio**. La distribución operativa acordada para los dos integrantes de Universidad de los Andes es:

| Integrante | Roles adicionales acordados |
|---|---|
| Edwin | Ingeniería de datos; Ciencia de datos – clasificación; Despliegue y mantenimiento |
| Camilo | Análisis de datos; Tablero de datos y API |

Los tres integrantes del Tecnológico de Monterrey participan en los roles asignados por el equipo, incluyendo el desarrollo de regresión y las demás responsabilidades acordadas. La distribución completa se documenta en el Project Charter (`00_gestion_proyecto/documentos/project_charter.pdf`).

Roles contemplados en la guía: Ingeniería de datos, Análisis de datos, Ciencia de datos – regresión, Ciencia de datos – clasificación, Análisis de negocio, Tablero de datos y API, y Despliegue y mantenimiento.

## 4. Estructura de carpetas

- `00_gestion_proyecto/`: Project Charter, roles, cronograma y acuerdos.
- `01_ingenieria_datos/`: descarga, auditoría, limpieza y transformación.
- `02_analisis_exploratorio/`: análisis estadístico, visualizaciones e informe.
- `03_modelos_predictivos/`: regresión, clasificación, resultados y modelos serializados.
- `04_producto_analitico/`: aplicación Dash, componentes, recursos y diseño.
- `05_despliegue/`: Docker, AWS, instrucciones y evidencias.
- `06_evaluacion/`: respuestas a preguntas de negocio y lecciones aprendidas.
- `07_presentacion/`: diapositivas y recursos.
- `data/`: datos locales separados por etapa.
- `src/`: funciones Python reutilizables.
- `tests/`: pruebas.
- `evidencias/`: soportes de GitHub, tablero, Docker y AWS.

## 5. Datos de Inside Airbnb

La guía solicita utilizar el archivo `listings.csv.gz` de Inside Airbnb. Para este proyecto se seleccionó Chicago y se descargó la publicación de Inside Airbnb con fecha de corte del 19 de septiembre de 2026.

Criterios de manejo de datos:

1. Conservar el archivo original en `data/raw/` y trabajar sobre copias o archivos derivados.
2. No subir bases de datos completas ni archivos sensibles al repositorio. La carpeta `data/` está excluida del control de versiones mediante `.gitignore`.
3. Documentar criterios de datos faltantes, formatos, variables, codificación y tratamiento de valores atípicos.
4. No concluir que un dato es incorrecto ni eliminar observaciones sin justificar la decisión y conservar evidencia.
5. Verificar la consistencia de las variables antes de utilizarlas en los modelos.
6. Interpretar `estimated_occupancy_l365d` como una estimación y no como ocupación real observada.

## 6. Entorno de trabajo

Se recomienda crear un entorno virtual por fuera del repositorio y utilizarlo desde Jupyter o VS Code. La versión de Python y las dependencias deben ser compatibles con los archivos de `requirements.txt` y acordarse entre los integrantes cuando sea necesario reproducir el entorno.

Ejemplo para crear y activar un entorno virtual en macOS/Linux:

```bash
python -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
python -m ipykernel install --user --name airbnb-gc-2026 --display-name "Python (Airbnb GC 2026)"
```

En Windows, la activación se realiza con:

```bash
.venv\Scripts\activate
```

La carpeta `.venv` no debe subirse a Git. Si un integrante utiliza un entorno externo, debe ajustar el procedimiento a su configuración local.

## 7. Aplicación y Docker (esqueleto inicial)

La aplicación de ejemplo se encuentra en `04_producto_analitico/app.py`. Es un punto de partida y todavía debe integrarse con los datos y modelos entrenados.

Desde la raíz del repositorio:

```bash
pip install -r requirements.txt
python 04_producto_analitico/app.py
```

Abrir `http://127.0.0.1:8050`.

Para construir y ejecutar el contenedor desde la raíz:

```bash
docker build -f 05_despliegue/Dockerfile -t airbnb-gc-2026 .
docker run --rm -p 8050:8050 airbnb-gc-2026
```

Antes del despliegue real, integrar los modelos serializados, validar rutas y dependencias, definir una configuración segura y documentar el procedimiento en AWS. No incluir claves, contraseñas, tokens ni archivos `.pem` en GitHub.

## 8. Git y trazabilidad individual

La guía exige un repositorio con una carpeta por etapa y un historial de commits que refleje la contribución individual. Se recomienda:

- Crear ramas por tarea o integrante y utilizar Pull Requests cuando corresponda.
- Hacer commits pequeños y descriptivos.
- No compartir credenciales.
- Guardar capturas y soportes en `evidencias/`.
- Cada integrante debe poder explicar sus entregables y decisiones.
- Evitar commits hechos por una sola persona en nombre de todos.

Ejemplos de mensajes:

- `data: agrega auditoría inicial de listings`
- `eda: documenta distribución de precios`
- `model: incorpora baseline de clasificación`
- `deploy: agrega Dockerfile inicial`

## 9. Notebooks incluidos

Los notebooks contienen secciones de trabajo y tareas por completar. Cada etapa debe incorporar el código ejecutado, resultados, interpretación y decisiones justificadas. Los resultados deben corresponder a las salidas reales obtenidas durante el desarrollo.

En ingeniería de datos, el notebook principal es:

- `01_ingenieria_datos/notebooks/02_limpieza_transformacion.ipynb`: auditoría inicial del archivo original (sección 1.1), limpieza, transformación, codificación y análisis de valores atípicos para Chicago.

## 10. Estado de definiciones y avance del proyecto

- [x] Ciudad seleccionada: Chicago, Estados Unidos.
- [x] Usuario objetivo: anfitriones independientes de Airbnb.
- [x] Preguntas de negocio definidas.
- [x] Roles y responsabilidades operativas acordados y documentados.
- [x] Auditoría inicial de los datos realizada.
- [x] Limpieza y transformación de datos completadas.
- [x] Tratamiento de datos faltantes y formatos documentado.
- [x] Variables categóricas codificadas.
- [x] Análisis de valores atípicos documentado; se conservaron los registros evaluados, sin eliminación automática.
- [x] Informe de ingeniería de datos actualizado para Chicago.
- [x] Notebook e informe de la Etapa 2 publicados en GitHub.
- [ ] Completar análisis exploratorio y modelos predictivos.
- [ ] Integrar el tablero y desplegar el prototipo.
- [ ] Completar evaluación, evidencias y presentación final.
