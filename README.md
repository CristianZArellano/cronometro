# Cronómetro con Flask

Este proyecto implementa un cronómetro simple utilizando Flask para el backend y HTML, CSS (Tailwind CSS) y JavaScript para el frontend.

## Características

*   **Iniciar, Pausar, Reanudar y Reiniciar:** Funcionalidad completa de cronómetro.
*   **Actualización en tiempo real:** El tiempo se actualiza cada segundo.
*   **Estado de botones dinámico:** Los botones se habilitan/deshabilitan según el estado actual del cronómetro para una mejor experiencia de usuario.

## Mejoras Realizadas

1.  **Backend (`main.py`):**
    *   El endpoint `/time` ahora devuelve el estado `running` del cronómetro, lo que permite al frontend saber si el cronómetro está activo o pausado.

2.  **Frontend (`templates/cronometro.html`):**
    *   La interfaz de usuario ahora actualiza el estado de los botones (habilitado/deshabilitado) dinámicamente según si el cronómetro está corriendo o no.
    *   Se realiza una actualización inmediata del tiempo y los estados de los botones después de cada acción (iniciar, pausar, reanudar, reiniciar) para una mejor retroalimentación visual.
    *   El cronómetro y los botones se inicializan correctamente al cargar la página.

## Configuración y Ejecución

Sigue estos pasos para configurar y ejecutar el proyecto localmente:

### 1. Clona el repositorio (si aplica)

```bash
git clone https://github.com/CristianZArellano/cronometro.git
cd uv_test
```

### 2. Instala las dependencias

Asegúrate de tener `uv` instalado. Luego, instala Flask:

```bash
uv pip install Flask
```

### 3. Ejecuta la aplicación Flask

```bash
python3 main.py
```

La aplicación se ejecutará en `http://127.0.0.1:5000`.

### 4. Abre el cronómetro en tu navegador

Abre tu navegador web y navega a `http://127.0.0.1:5000`.
