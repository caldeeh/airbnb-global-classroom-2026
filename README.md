# Reto Global Classroom – Analítica de Airbnb 2026

## 1. Descripción del proyecto

Desarrollar, entre el **7 de noviembre y el 3 de diciembre de 2026**, un producto analítico basado en datos públicos de Airbnb en **Ciudad de México, México**, orientado a apoyar a anfitriones independientes en la toma de decisiones sobre precios y posicionamiento competitivo de sus alojamientos.

El producto integrará análisis exploratorio de datos, modelos predictivos de regresión y clasificación, un tablero interactivo desarrollado en Dash y un prototipo desplegado en AWS mediante contenedores Docker.

### Usuario objetivo

Anfitriones independientes de Airbnb que administran habitaciones o alojamientos y buscan establecer precios de referencia y comprender cómo las características de sus propiedades se relacionan con el mercado.

### Preguntas de negocio

1. **Precio de referencia:** ¿Cuál sería el precio de referencia por noche para un alojamiento en Airbnb, considerando su ubicación, tipo de propiedad, capacidad y demás características relevantes?
2. **Factores asociados al precio:** ¿Cuáles son las características de los alojamientos y del mercado que presentan mayor relación con el precio por noche de las propiedades publicadas en Airbnb?
3. **Clasificación de alojamientos:** ¿Qué características permiten clasificar un alojamiento como recomendado o no recomendado desde la perspectiva de un anfitrión que busca posicionar competitivamente su propiedad en Airbnb?

La definición operacional de las categorías “recomendado” y “no recomendado” deberá ser establecida y justificada por el equipo con base en las variables disponibles.

### Alcance geográfico y datos seleccionados

- **Ciudad:** Ciudad de México, México.
- **Fuente:** [Inside Airbnb – Get the Data](https://insideairbnb.com/get-the-data/).
- **Conjunto de datos:** `listings.csv.gz` (datos detallados de anuncios).
- **Fecha de descarga:** 23 de septiembre de 2026.
- **Archivo local:** `data/raw/listings_Mexico.csv.gz`.
- **Registros identificados en la auditoría inicial:** 30.468 anuncios y 90 variables.
- **Registros con precio disponible:** 28.358 (93,08%).

La ciudad se seleccionó después de comparar preliminarmente los conjuntos de datos de Bogotá y Ciudad de México. Ciudad de México ofrece un mayor volumen de anuncios, más diversidad de tipos de propiedad y mejor disponibilidad de calificaciones de huéspedes. Aunque Bogotá presentó una menor proporción de precios faltantes, la cantidad de registros con precio disponible en Ciudad de México se consideró suficiente para continuar. La comparación y su justificación están documentadas en el punto 7 del notebook `01_auditoria_inicial.ipynb`.

## 2. Fechas de entrega

| Entregable | Fecha indicada en la guía |
|---|---|
| Etapa 2 – extracción, limpieza y transformación | 23 de noviembre de 2026 |
| Etapas 1, 3, 4, 5, 6, 7 y entregables asociados | 30 de noviembre de 2026 |
| Presentación final (máximo 10 minutos) | 3 de diciembre de 2026 |

Las fechas corresponden a la guía del proyecto; cualquier actualización debe confirmarse con los profesores. El plan interno del equipo se encuentra en `00_gestion_proyecto/cronograma_y_roles.xlsx`.

## 3. Roles y coordinación

Todos los integrantes participan en **Análisis de negocio**. La distribución operativa acordada para los dos integrantes de Universidad de los Andes es:

| Integrante | Roles adicionales acordados |
|---|---|
| Edwin | Ingeniería de datos; Ciencia de datos – clasificación; Despliegue y mantenimiento |
| Camilo | Análisis de datos; Tablero de datos y API |

Los tres integrantes del Tecnológico de Monterrey participan en los roles asignados por el equipo, incluyendo el desarrollo de regresión y las demás responsabilidades acordadas. La distribución completa se documenta en `00_gestion_proyecto/roles_responsabilidades.docx` y `00_gestion_proyecto/cronograma_y_roles.xlsx`.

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

La guía solicita utilizar el archivo `listings.csv.gz` de Inside Airbnb. Para este proyecto se seleccionó Ciudad de México y se descargó el archivo correspondiente al 23 de septiembre de 2026.

Criterios de manejo de datos:

1. Conservar el archivo original en `data/raw/` y trabajar sobre copias o archivos derivados.
2. No subir bases de datos completas ni archivos sensibles al repositorio. La carpeta `data/` está excluida del control de versiones mediante `.gitignore`.
3. Documentar criterios de datos faltantes, formatos, variables, codificación y tratamiento de valores atípicos.
4. No concluir que un dato es incorrecto ni eliminar observaciones sin justificar la decisión y conservar evidencia.
5. Verificar la consistencia de las variables antes de utilizarlas en los modelos.

## 6. Entorno de trabajo

Se recomienda crear un entorno virtual por fuera del repositorio y utilizarlo desde Jupyter o VS Code. Para compatibilidad de librerías, la plantilla propone Python 3.11 o 3.12; el equipo debe acordar una única versión.

```bash
python -m venv .venv
source .venv/bin/activate        # macOS / Linux
# .venv\\Scripts\\activate     # Windows

python -m pip install --upgrade pip
pip install -r requirements.txt
python -m ipykernel install --user --name airbnb-gc-2026 --display-name "Python (Airbnb GC 2026)"
```

La carpeta `.venv` no debe subirse a Git. En macOS/Linux, `source .venv/bin/activate` activa el entorno creado dentro del proyecto; si el equipo utiliza un entorno externo, debe ajustar el comando a su ruta.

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

## 10. Estado de definiciones del proyecto

- [x] Ciudad seleccionada: Ciudad de México.
- [x] Usuario objetivo: anfitriones independientes de Airbnb.
- [x] Preguntas de negocio definidas.
- [x] Alcance geográfico incorporado al Project Charter.
- [x] Comparación y justificación de la ciudad documentadas en el notebook de auditoría.
- [x] Roles y responsabilidades operativas acordados y documentados.
- [ ] Completar limpieza y transformación de datos.
- [ ] Completar análisis exploratorio y modelos predictivos.
- [ ] Integrar el tablero y desplegar el prototipo.
- [ ] Completar evaluación, evidencias y presentación final.
