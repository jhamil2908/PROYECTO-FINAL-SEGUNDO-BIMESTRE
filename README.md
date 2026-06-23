# 📚 Sistema de Gestión de Biblioteca — Django

Proyecto final desarrollado con Django (MVT) que implementa un sistema de gestión de biblioteca con autenticación y autorización por roles.

## Modelos
- **Autor**: nombre, nacionalidad
- **Libro**: título, slug (auto-generado con `slugify`), autor (FK), año, disponible
- **Préstamo**: libro (FK), nombre del usuario, fechas, estado

## Roles y Permisos
| Acción | Anónimo | Usuario registrado | Administrador (staff) |
|--------|---------|-------------------|----------------------|
| Ver listas | ✅ | ✅ | ✅ |
| Crear / Editar | ❌ | ✅ | ✅ |
| Eliminar | ❌ | ❌ | ✅ |

---

## Requisitos previos
- Python 3.10 o superior
- PostgreSQL instalado y corriendo
- Git (opcional)

---

## Instalación

### 1. Clonar o descargar el proyecto
```bash
git clone <url-del-repositorio>
cd "PROYECTO FINAL SEGUNDO BINESTRE"
```

### 2. Crear y activar el entorno virtual
```bash
# Crear entorno virtual
python -m venv venv

# Activar en Windows
venv\Scripts\activate

# Activar en Linux/Mac
# source venv/bin/activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Configurar el archivo .env
Crear el archivo `.env` en la **raíz del proyecto** (junto a `venv/` y `requirements.txt`) con el siguiente contenido:

```env
SECRET_KEY=django-insecure-biblioteca-proyecto-final-2025-clave-secreta
DEBUG=True
DB_NAME=PROYECTOFINAL
DB_USER=postgres
DB_PASSWORD=tu_contraseña
DB_HOST=localhost
DB_PORT=5432
```

> ⚠️ Reemplaza `tu_contraseña` con la contraseña de tu usuario PostgreSQL.

### 5. Crear la base de datos en PostgreSQL
Abre pgAdmin o psql y ejecuta:
```sql
CREATE DATABASE "PROYECTOFINAL";
```

### 6. Ejecutar migraciones
```bash
cd biblioteca_project
python manage.py migrate
```

### 7. Crear superusuario (Administrador)
```bash
python manage.py createsuperuser
```
Ingresa el nombre de usuario, correo y contraseña cuando lo pida.

### 8. Correr el servidor
```bash
python manage.py runserver
```

Abrir en el navegador: http://127.0.0.1:8000

---

## Crear usuario común (sin permisos de eliminación)
1. Ir a http://127.0.0.1:8000/admin/
2. Iniciar sesión con el superusuario
3. Ir a **Users** → **Add User**
4. Asignar usuario y contraseña
5. **NO marcar** `Staff status`
6. Guardar

---

## Tecnologías
- Python 3.x + Django 6.x
- PostgreSQL + psycopg2
- python-dotenv (manejo de variables de entorno)
- Bootstrap 5 (CDN)
- Bootstrap Icons (CDN)
