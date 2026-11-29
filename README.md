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

## 2. Alcance geográfico y datos seleccionados

- **Ciudad:** Chicago, Estados Unidos.
- **Fuente:** [Inside Airbnb – Get the Data](https://insideairbnb.com/get-the-data/).
- **Conjunto de datos:** `listings.csv.gz` (datos detallados de anuncios).
- **Fecha de corte de los datos:** 19 de septiembre de 2026.
- **Archivo original de Uniandes:** `data/raw/listings_Chicago.csv.gz`.
- **Archivo original recibido de TEC:** `data/raw/listings_TEC.csv`.
- **Base procesada de Uniandes:** `data/processed/listings_clean.csv`.
- **Base procesada de TEC:** `data/processed/chicago_listings_clean_TEC.csv`.
- **Registros identificados en la auditoría inicial de Uniandes:** 8.695 anuncios y 90 variables.
- **Registros con precio válido después de la preparación de Uniandes:** 7.452.
- **Registros excluidos del conjunto de análisis de precio por ausencia de precio válido:** 1.243.

Las bases de Uniandes y TEC se conservan diferenciadas debido a que sus procesos de preparación y criterios de tratamiento pueden variar. Para los análisis y modelos se debe identificar claramente cuál es la fuente de datos utilizada.

La ciudad seleccionada para el desarrollo del proyecto es Chicago. La auditoría inicial y el proceso de selección y preparación de los datos se documentan en los notebooks correspondientes.

## 3. Roles y coordinación del equipo

Todos los integrantes participan en el análisis de negocio y en las decisiones generales del proyecto.

La distribución operativa acordada para los integrantes de Universidad de los Andes es:

| Integrante | Responsabilidades principales |
|---|---|
| Edwin Calderón | Coordinación de integración; infraestructura; Docker y AWS; despliegue y mantenimiento; documentación técnica y entrega final. |
| Cristian Rodríguez | Desarrollo de modelos predictivos de regresión y clasificación; preparación e integración de modelos; desarrollo de los tableros y componentes del producto analítico. |

El equipo del Tecnológico de Monterrey participa en las actividades acordadas de ingeniería de datos, análisis exploratorio y desarrollo de modelos, y ha proporcionado notebooks y bases de datos que sirven como referencia y punto de partida para el trabajo conjunto.

La integración final de los componentes se coordina entre los integrantes de Uniandes, procurando evitar duplicidad de esfuerzos y mantener la trazabilidad de los desarrollos.

Roles contemplados en la guía: Ingeniería de datos, Análisis de datos, Ciencia de datos – regresión, Ciencia de datos – clasificación, Análisis de negocio, Tablero de datos y API, y Despliegue y mantenimiento.

## 4. Estructura del repositorio

La estructura del proyecto se organiza por etapas y responsabilidades:

```text
airbnb_global_classroom_2026/
│
├── 00_gestion_proyecto/
│   └── documentos/
│
├── 01_ingenieria_datos/
│   ├── documentos/
│   └── notebooks/
│
├── 02_analisis_exploratorio/
│   ├── documentos/
│   └── notebooks/
│
├── 03_modelos_predictivos/
│   ├── 01_regresion/
│   │   └── notebooks/
│   ├── 02_clasificacion/
│   │   ├── notebooks/
│   │   └── resultados/
│   ├── documentos/
│   └── modelos_serializados/
│
├── 04_producto_analitico/
│   ├── assets/
│   ├── components/
│   ├── documentos/
│   ├── notebooks/
│   ├── services/
│   └── app.py
│
├── 05_despliegue/
│   ├── aws/
│   ├── documentos/
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── README.md
│
├── 06_evaluacion/
│   ├── documentos/
│   └── notebooks/
│
├── 07_presentacion/
│   └── recursos/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── evidencias/
│   ├── aws/
│   ├── dashboard/
│   ├── docker/
│   └── github/
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

### Descripción de las carpetas principales

- `00_gestion_proyecto/`: Project Charter, responsabilidades, cronograma y acuerdos.
- `01_ingenieria_datos/`: notebooks e informes de auditoría, limpieza y transformación.
- `02_analisis_exploratorio/`: análisis estadístico, notebooks e informe de resultados.
- `03_modelos_predictivos/`: desarrollos de regresión y clasificación, resultados y almacenamiento de modelos serializados.
- `04_producto_analitico/`: aplicación Dash, componentes visuales, servicios, recursos y documentación del tablero.
- `05_despliegue/`: Docker, AWS, configuración e instrucciones de despliegue.
- `06_evaluacion/`: evaluación de resultados, respuestas a preguntas de negocio y lecciones aprendidas.
- `07_presentacion/`: presentación final y recursos complementarios.
- `data/`: archivos originales y bases procesadas.
- `evidencias/`: soportes de GitHub, dashboard, Docker y AWS.

Las carpetas `assets`, `components` y `services` se mantienen para organizar el desarrollo modular de la aplicación Dash. La carpeta `modelos_serializados` se reserva para los archivos de modelos entrenados que se utilizarán durante la integración.

## 5. Datos y criterios de manejo

La fuente principal de datos es Inside Airbnb. Para el proyecto se seleccionó la publicación correspondiente a Chicago con fecha de corte del 19 de septiembre de 2026.

Criterios de manejo de datos:

1. Conservar los archivos originales en `data/raw/` y trabajar sobre copias o archivos derivados.
2. Mantener diferenciadas las bases recibidas de TEC y las procesadas por Uniandes, documentando sus respectivos criterios de preparación.
3. Los archivos de datos seleccionados se encuentran versionados en GitHub de acuerdo con las reglas definidas en `.gitignore`.
4. Evitar subir archivos originales pesados, credenciales o información sensible al repositorio.
5. Documentar criterios de datos faltantes, formatos, variables, codificación y tratamiento de valores atípicos.
6. No concluir que un dato es incorrecto ni eliminar observaciones sin justificar la decisión y conservar evidencia.
7. Verificar la consistencia de las variables antes de utilizarlas en los modelos.
8. Interpretar `estimated_occupancy_l365d` como una estimación y no como ocupación real observada.
9. Diferenciar los datos observados de aquellos que fueron imputados durante el proceso de preparación.

## 6. Entorno de trabajo y dependencias

El proyecto utiliza Python y sus principales librerías para análisis de datos, modelamiento y desarrollo de aplicaciones.

Las dependencias principales se encuentran en `requirements.txt`.

Se recomienda utilizar un entorno virtual independiente para evitar conflictos entre librerías y facilitar la reproducibilidad del proyecto.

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

La carpeta `.venv` no debe subirse a Git.

La configuración de variables de entorno se documenta en `.env.example`. Cada integrante puede crear su archivo `.env` local cuando sea necesario. Los secretos, credenciales y tokens no deben publicarse en GitHub.

Las dependencias adicionales de experimentación o entrenamiento se incorporarán cuando el equipo confirme su necesidad y compatibilidad.

## 7. Aplicación analítica y despliegue

La aplicación principal del producto analítico se encuentra en:

`04_producto_analitico/app.py`

El dashboard se desarrolla utilizando Dash y Plotly. Su objetivo es integrar visualizaciones interactivas y los modelos predictivos para responder las preguntas de negocio definidas.

La estructura de la aplicación contempla:

- `app.py`: punto de entrada de la aplicación.
- `components/`: componentes visuales reutilizables.
- `services/`: lógica de procesamiento, carga e integración de modelos.
- `assets/`: estilos, imágenes y recursos visuales.
- `documentos/`: documentación del diseño y funcionamiento.
- `notebooks/`: pruebas y validaciones de integración.

Los modelos entrenados se almacenarán en `03_modelos_predictivos/modelos_serializados/`, una vez que se confirme su formato y mecanismo de carga.

### Ejecución local

Desde la raíz del repositorio, con el entorno virtual activo:

```bash
pip install -r requirements.txt
python 04_producto_analitico/app.py
```

La dirección local prevista para acceder a la aplicación es:

`http://127.0.0.1:8050`

La configuración definitiva del puerto y las rutas de los modelos deberá coincidir con la implementación final del dashboard.

### Docker y AWS

El proyecto contempla el uso de Docker para empaquetar la aplicación y facilitar su ejecución en AWS.

El archivo principal de construcción del contenedor se encuentra en:

`05_despliegue/Dockerfile`

Comandos previstos para construir y ejecutar la imagen desde la raíz:

```bash
docker build -f 05_despliegue/Dockerfile -t airbnb-gc-2026 .

docker run --rm -p 8050:8050 airbnb-gc-2026
```

Antes del despliegue definitivo se debe:

1. Integrar y validar los modelos serializados.
2. Confirmar las dependencias de ejecución.
3. Verificar rutas y configuración de la aplicación.
4. Configurar las variables de entorno necesarias.
5. Construir y probar la imagen Docker.
6. Desplegar el contenedor en AWS.
7. Documentar el procedimiento y conservar las evidencias correspondientes.

No incluir claves, contraseñas, tokens ni archivos `.pem` en GitHub.

## 8. Git y trazabilidad individual

El proyecto utiliza Git y GitHub para el control de versiones y la coordinación entre instituciones.

Se recomienda:

- Crear ramas por tarea o integrante cuando corresponda.
- Utilizar Pull Requests para revisar e integrar cambios.
- Realizar commits pequeños y descriptivos.
- No compartir credenciales.
- Guardar capturas y soportes en `evidencias/`.
- Mantener trazabilidad de los aportes individuales.
- Cada integrante debe poder explicar sus entregables y decisiones.
- Evitar commits hechos por una sola persona en nombre de todos.

Ejemplos de mensajes:

- `data: agrega auditoría inicial de listings`
- `eda: documenta distribución de precios`
- `model: incorpora modelo de regresión`
- `dashboard: integra visualizaciones interactivas`
- `deploy: configura contenedor Docker`
- `docs: actualiza documentación del proyecto`

## 9. Notebooks y documentación incluidos

Los notebooks contienen el desarrollo de las diferentes etapas, los resultados obtenidos y las decisiones metodológicas.

### Ingeniería de datos

- `01_ingenieria_datos/notebooks/02_limpieza_transformacion.ipynb`: auditoría inicial, limpieza, transformación, codificación y análisis de valores atípicos para Chicago.
- `01_ingenieria_datos/notebooks/TEC_01_limpieza_eda.ipynb`: notebook recibido del equipo TEC, correspondiente a su proceso de preparación y análisis inicial.

### Análisis exploratorio

- `02_analisis_exploratorio/notebooks/01_analisis_exploratorio.ipynb`: análisis exploratorio de los datos procesados por Uniandes.
- `02_analisis_exploratorio/documentos/informe_EDA.docx`: informe de resultados del análisis exploratorio.

### Modelos predictivos

- `03_modelos_predictivos/01_regresion/notebooks/TEC_02_modelos_regresion.ipynb`: desarrollo de modelos de regresión recibido del equipo TEC.
- `03_modelos_predictivos/01_regresion/notebooks/01_modelo_regresion.ipynb`: espacio de desarrollo del modelo de regresión de Uniandes.
- `03_modelos_predictivos/02_clasificacion/notebooks/01_definicion_variable_objetivo.ipynb`: definición operacional de la variable objetivo de clasificación.
- `03_modelos_predictivos/02_clasificacion/notebooks/02_modelo_clasificacion.ipynb`: desarrollo del modelo de clasificación.

Los resultados, informes y modelos definitivos se incorporarán conforme avance el proceso de entrenamiento, validación e integración.

Cada notebook debe incorporar el código ejecutado, los resultados, su interpretación y las decisiones justificadas. Los resultados deben corresponder a las salidas reales obtenidas durante el desarrollo.

## 10. Estado de avance del proyecto

### Actividades completadas

- [x] Ciudad seleccionada: Chicago, Estados Unidos.
- [x] Usuario objetivo: anfitriones independientes de Airbnb.
- [x] Preguntas de negocio definidas.
- [x] Project Charter y responsabilidades documentados.
- [x] Auditoría inicial de los datos realizada.
- [x] Limpieza y transformación de datos de Uniandes completadas.
- [x] Tratamiento de datos faltantes y formatos documentado.
- [x] Variables categóricas codificadas.
- [x] Análisis de valores atípicos documentado; se conservaron los registros evaluados, sin eliminación automática.
- [x] Informe de ingeniería de datos actualizado para Chicago.
- [x] Notebook e informe de ingeniería de datos publicados en GitHub.
- [x] Análisis exploratorio de Uniandes realizado.
- [x] Informe de análisis exploratorio elaborado.
- [x] Entregables de ingeniería, análisis exploratorio y regresión recibidos del equipo TEC.
- [x] Estructura del repositorio organizada y documentación del proyecto actualizada.

### Actividades en desarrollo o pendientes

- [ ] Finalizar entrenamiento y validación de los modelos de regresión y clasificación.
- [ ] Completar el análisis de resultados y diagnósticos estadísticos de los modelos.
- [ ] Serializar los modelos entrenados y validar su carga.
- [ ] Completar el desarrollo de los tableros interactivos.
- [ ] Integrar los modelos predictivos con la aplicación Dash.
- [ ] Validar el funcionamiento integral del producto analítico.
- [ ] Construir y probar la imagen Docker definitiva.
- [ ] Desplegar la aplicación en AWS.
- [ ] Completar documentación de despliegue y mantenimiento.
- [ ] Finalizar evaluación de resultados y respuestas a las preguntas de negocio.
- [ ] Organizar evidencias y preparar la presentación final.

---

**Nota:** Este README es un documento de referencia del proyecto y debe actualizarse conforme se completen las etapas, se integren los desarrollos y se validen los resultados finales.