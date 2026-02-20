# Sistema de Gestión de Personas

Aplicación Django para gestionar información de personas con datos demográficos, contacto y dirección. Incluye cálculo automático de edad.

## Características

- 🧑 Modelo `Persona` con 12 campos de información
- 🎂 Cálculo automático de edad basado en fecha de nacimiento
- 📋 Listado paginado de personas (10 por página)
- ➕ Formulario para agregar nuevas personas
- 👁️ Vista detallada de cada persona
- 🎨 Interfaz con Bootstrap 5
- 🐍 Usando Python 3 y Django 6.0.2

## Campos de Persona

- **Información Personal**: Nombre, Apellido, Email, Teléfono
- **Datos Demográficos**: Fecha de Nacimiento, Género, Nacionalidad
- **Dirección**: Calle, Ciudad, País
- **Información Adicional**: Estado Civil, Ocupación, Fecha de Creación

## Instalación

### Requisitos previos
- Python 3.10+
- pip

### Pasos

1. Clonar el repositorio:
```bash
git clone https://github.com/josueespana201218/personas.git
cd personas
```

2. Crear y activar el entorno virtual:
```bash
# En Windows
python -m venv env
env\Scripts\activate

# En macOS/Linux
python3 -m venv env
source env/bin/activate
```

3. Instalar dependencias:
```bash
pip install -r requirements.txt
```

4. Aplicar migraciones:
```bash
python manage.py migrate
```

5. Crear un superusuario (opcional):
```bash
python manage.py createsuperuser
```

6. Ejecutar el servidor:
```bash
python manage.py runserver
```

7. Acceder a la aplicación:
- Listado de personas: `http://localhost:8000/personas/`
- Admin: `http://localhost:8000/admin/`

## URLs disponibles

- `GET /personas/` - Listado de personas
- `POST /personas/crear/` - Crear nueva persona
- `GET /personas/<id>/` - Ver detalles de persona

## Estructura del proyecto

```
personal/
├── manage.py
├── requirements.txt
├── personal_project/          # Configuración de Django
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── core/                      # Aplicación principal
│   ├── models.py              # Modelo Persona
│   ├── views.py               # Vistas
│   ├── forms.py               # Formularios
│   ├── urls.py                # URLs
│   ├── admin.py               # Admin
│   ├── templates/             # Templates HTML
│   │   ├── persona_lista.html
│   │   ├── persona_forma.html
│   │   └── persona_detalle.html
│   ├── migrations/            # Migraciones de BD
│   └── management/commands/   # Comandos personalizados
```

## Autor
Josué España

## Licencia
MIT
