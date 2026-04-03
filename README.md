# 🏠 Home-About Project

Un proyecto web simple construido con **Django** que presenta dos páginas principales: `Home` y `About`, implementadas con vistas basadas en clases y plantilla base.

---

## 📋 Descripción general

- Django app mínima para páginas estáticas con estructura clara y buenas prácticas.
- Rutas definidas en `pages/urls.py`:
  - `/` → `HomePageView` → `templates/home.html`
  - `/about/` → `AboutPageView` → `templates/about.html`
- Plantillas heredan de `templates/_base.html` con bloque `content`.

---

## 🔨 Cambios e implementaciones realizadas

1. Vistas basadas en clase usando `django.views.generic.TemplateView`:
   - `pages/views.py`:
     - `HomePageView`: `template_name = "home.html"`
     - `AboutPageView`: `template_name = "about.html"`

2. Configuración de URL principal:
   - `base_project/urls.py`:
     - `path("", include("pages.urls"))`
   - `pages/urls.py`:
     - `path("", HomePageView.as_view(), name="home")`
     - `path("about/", AboutPageView.as_view(), name="about")`

3. Plantillas HTML:
   - `templates/_base.html` (layout común, estilos y encabezado/enlaces de navegación)
   - `templates/home.html` (contenido de bienvenida):
     - Texto: "Este es el home de mi sitio web..."
   - `templates/about.html` (contenido about):
     - Texto: "Este es el about de mi sitio web..."

4. Base de datos local con SQLite inscrita en `db.sqlite3`.

5. Reglas de despliegue local estándar de Django.

---

## 🚀 Instalación y ejecución (actualizado)

### Prerrequisitos

- Python 3.8+
- pip
- Virtualenv recomendado

### Pasos rápidos

```bash
git clone <url-del-repositorio>
cd home-about
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### Endpoints disponibles

- `http://127.0.0.1:8000/` → Home
- `http://127.0.0.1:8000/about/` → About
- `http://127.0.0.1:8000/admin/` → Panel admin (requiere superusuario)

---

## 📁 Estructura del proyecto

```
home-about/
├── db.sqlite3
├── manage.py
├── requirements.txt
├── base_project/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── pages/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   ├── views.py
│   └── migrations/
│       └── __init__.py
└── templates/
    ├── _base.html
    ├── home.html
    └── about.html
```

---

## 🛠️ Tecnologías y dependencias

- Django (versión en `requirements.txt`)
- Python
- SQLite

---

## 🧩 Personalización rápida

- Cambiar contenido de la página:
  - `templates/home.html`
  - `templates/about.html`
- Modificar layout global:
  - `templates/_base.html`
- Añadir nueva ruta:
  - `pages/views.py` (nueva clase `TemplateView`)
  - `pages/urls.py` (nuevo `path`)

---

## 🧪 Comandos útiles

- `python manage.py runserver`
- `python manage.py makemigrations`
- `python manage.py migrate`
- `python manage.py createsuperuser`
- `python manage.py test`

---

## 📌 Notas finales

Este README está ahora sincronizado con la implementación actual del proyecto y describe con detalle la arquitectura, rutas, vistas y contenido de las páginas. Continúa la siguiente iteración con más páginas, navegación, estilos y/o funcionalidad dinámica según tus necesidades.