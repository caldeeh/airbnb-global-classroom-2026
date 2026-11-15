# Reto Global Classroom -- Analítica de Airbnb 2026

Plantilla inicial de trabajo para el equipo de 5 integrantes (3
estudiantes del Tecnológico de Monterrey y 2 de la Universidad de los
Andes).

> **Estado:** estructura de arranque. La ciudad, el usuario final, las
> preguntas de negocio definitivas, los roles individuales y las
> decisiones metodológicas deben acordarse y documentarse por el equipo.
> No se incluyen datos reales ni resultados inventados.

## 1. Objetivo del reto

Construir en cinco semanas un prototipo analítico basado en anuncios
públicos de Airbnb de una ciudad seleccionada. El producto debe ayudar a
estimar el precio por noche, identificar factores asociados al valor de
la renta y clasificar propiedades como recomendables o no recomendables
según un criterio explícito del equipo.

El producto final esperado es un tablero en Dash, con tres
visualizaciones relevantes y uso interactivo de modelos predictivos
serializados, desplegado en AWS mediante contenedores Docker.

## 2. Fechas indicadas en la guía

  -----------------------------------------------------------------------
  Entrega                             Fecha indicada
  ----------------------------------- -----------------------------------
  Etapa 2 -- extracción, limpieza y   23 de noviembre de 2026
  transformación                      

  Etapas 1, 3, 4, 5, 6, 7 y 8 --      30 de noviembre de 2026
  entregables                         

  Presentación final (máximo 10       3 de diciembre de 2026
  minutos)                            
  -----------------------------------------------------------------------

Verifiquen las fechas y cualquier actualización directamente con los
profesores. La guía también contempla una actividad rompehielo y
reflexión final.

## 3. Roles y coordinación

Todos los integrantes participan en **Análisis de negocio**. Además,
cada persona selecciona dos roles adicionales. La guía establece que los
roles de cada estudiante de Uniandes, distintos de Análisis de negocio,
deben ser diferentes de los que seleccionó en el Proyecto 1.

Roles contemplados en la guía: - Ingeniería de datos (Tec y Andes) -
Análisis de datos (Tec y Andes) - Ciencia de datos -- regresión (Tec) -
Ciencia de datos -- clasificación (Tec y Andes) - Análisis de negocio
(Tec y Andes) - Tablero de datos y API (Andes) - Despliegue y
mantenimiento (Andes)

**No se asignan personas en esta plantilla.** Completen
`00_gestion_proyecto/roles_responsabilidades.docx` después de revisar
los roles previos de cada integrante y acordar la distribución con el
equipo.

## 4. Estructura de carpetas

-   `00_gestion_proyecto/`: charter, roles, cronograma y acuerdos.
-   `01_ingenieria_datos/`: descarga, auditoría, limpieza y
    transformación.
-   `02_analisis_exploratorio/`: análisis estadístico, visualizaciones e
    informe.
-   `03_modelos_predictivos/`: regresión, clasificación, resultados y
    modelos serializados.
-   `04_producto_analitico/`: aplicación Dash, componentes, recursos y
    diseño.
-   `05_despliegue/`: Docker, AWS, instrucciones y evidencias.
-   `06_evaluacion/`: respuestas a preguntas de negocio y lecciones
    aprendidas.
-   `07_presentacion/`: diapositivas y recursos.
-   `data/`: datos locales separados por etapa.
-   `src/`: funciones Python reutilizables.
-   `tests/`: pruebas.
-   `evidencias/`: soportes de GitHub, tablero, Docker y AWS.

## 5. Datos de Inside Airbnb

La guía solicita descargar `listings.csv.gz` de Inside Airbnb para la
ciudad seleccionada.

1.  Comparen las ciudades candidatas antes de decidir: Bogotá, Medellín
    y Ciudad de México son solo alternativas iniciales, no una decisión
    del equipo.
2.  Registren fecha de descarga, ciudad, URL de origen y versión del
    archivo.
3.  Conserven el archivo original en `data/raw/`; trabajen sobre copias.
4.  No suban bases de datos completas ni archivos sensibles al
    repositorio. Revisen tamaño y condiciones de uso antes de compartir.
5.  Documenten criterios de datos faltantes, formatos, variables,
    codificación y tratamiento de valores atípicos.
6.  No concluyan que un dato es incorrecto sin justificarlo y dejar
    evidencia.

## 6. Entorno de trabajo

Se recomienda crear un entorno virtual por fuera del repositorio y
usarlo desde Jupyter/VS Code. Con Python 3.11 o 3.12 como opción
conservadora para compatibilidad de librerías; el equipo debe acordar
una sola versión.

``` bash
python -m venv .venv
source .venv/bin/activate        # macOS / Linux
# .venv\\Scripts\\activate     # Windows

python -m pip install --upgrade pip
pip install -r requirements.txt
python -m ipykernel install --user --name airbnb-gc-2026 --display-name "Python (Airbnb GC 2026)"
```

La carpeta `.venv` no debe subirse a Git. En macOS/Linux,
`source .venv/bin/activate` activa el entorno creado dentro del
proyecto; si el equipo usa un entorno externo, ajusten el comando a su
ruta.

## 7. Aplicación y Docker (esqueleto inicial)

La aplicación de ejemplo se encuentra en `04_producto_analitico/app.py`.
Todavía no incorpora datos reales ni modelos entrenados.

Desde la raíz del repositorio:

``` bash
pip install -r requirements.txt
python 04_producto_analitico/app.py
```

Abrir `http://127.0.0.1:8050`.

Para construir y ejecutar el contenedor desde la raíz:

``` bash
docker build -f 05_despliegue/Dockerfile -t airbnb-gc-2026 .
docker run --rm -p 8050:8050 airbnb-gc-2026
```

La imagen es un punto de partida. Antes del despliegue real, integren
los modelos serializados, validen rutas y dependencias, definan
configuración segura y documenten el procedimiento AWS. No incluyan
claves, contraseñas, tokens ni archivos `.pem` en GitHub.

## 8. Git y trazabilidad individual

La guía exige un repositorio con carpeta por etapa y un historial de
commits que refleje la contribución individual. Se recomienda: - Crear
ramas por tarea o integrante y usar Pull Requests. - Hacer commits
pequeños y descriptivos. - No compartir credenciales. - Guardar capturas
y soportes en `evidencias/`. - Cada integrante debe poder explicar sus
entregables y decisiones. - Evitar commits hechos por una sola persona
en nombre de todos.

Ejemplos de mensajes: - `data: agrega auditoría inicial de listings` -
`eda: documenta distribución de precios` -
`model: incorpora baseline de clasificación` -
`deploy: agrega Dockerfile inicial`

## 9. Notebooks incluidos

Los notebooks son guías con secciones y tareas pendientes; no contienen
análisis ejecutados ni resultados. Completen cada sección con código,
salidas, interpretación y decisiones justificadas.

## 10. Antes de empezar

-   [ ] Confirmar ciudad y usuario final.
-   [ ] Acordar preguntas de negocio y definición operacional de
    "recomendable".
-   [ ] Revisar roles previos de los estudiantes de Uniandes y acordar
    responsabilidades.
-   [ ] Crear repositorio privado/público según acuerdo del equipo y
    subir esta estructura.
-   [ ] Descargar y auditar `listings.csv.gz`.
-   [ ] Definir responsables, revisiones internas y evidencias.
