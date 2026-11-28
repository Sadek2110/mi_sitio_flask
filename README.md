# Mi sitio web con Flask (Proyecto paralelo U4)

Proyecto paralelo de la Unidad 4 (*Funciones*) del módulo **Estructuras de control en Python** (Curso de Especialización en Python — CPIFP Alan Turing).

## Rutas implementadas

- `/` — Inicio con listado dinámico de cursos mediante bucle Jinja (`{% for %}`)
- `/about/` — Acerca de
- `/contacto/` — Nueva página con enlace en el menú de navegación
- `/hola/<nombre>/` — Ruta dinámica con variable en plantilla (`{{ nombre }}`)
- Error `404` personalizado

## Ejecución en local

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
flask run --debug
```

## Despliegue en Render

- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn app:app`
