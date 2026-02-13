# Importación de módulos estándar de Python para rutas
import os
from pathlib import Path

# Definición del directorio base del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent

# --- Seguridad y modo debug ---
SECRET_KEY = 'django-insecure-clave_secreta_temporal'  # Clave secreta para encriptación, sesiones, etc. ¡Nunca usar esta en producción!
DEBUG = True  # Modo desarrollo activado. En producción debe ser False.
ALLOWED_HOSTS =['127.0.0.1', 'localhost', 'gonzaloo14.pythonanywhere.com']  # Lista de dominios permitidos para acceder a la app. Vacío = solo localhost.

# --- Aplicaciones instaladas ---
INSTALLED_APPS = [
    'django.contrib.admin',            # Interfaz de administración
    'django.contrib.auth',             # Sistema de autenticación
    'django.contrib.contenttypes',     # Tipos de contenido (para modelos)
    'django.contrib.sessions',         # Soporte para sesiones de usuario
    'django.contrib.messages',         # Sistema de mensajes
    'django.contrib.staticfiles',      # Gestión de archivos estáticos (CSS, JS, etc.)
    'games',                           # Tu aplicación principal: GameRank
]

# --- Middleware (procesadores intermedios entre petición y respuesta) ---
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',                    # Seguridad (por ejemplo, headers seguros)
    'django.contrib.sessions.middleware.SessionMiddleware',            # Soporte de sesiones
    'django.middleware.common.CommonMiddleware',                       # Soporte de cabeceras comunes
    'django.middleware.csrf.CsrfViewMiddleware',                       # Protección contra CSRF
    'django.contrib.auth.middleware.AuthenticationMiddleware',         # Gestiona la autenticación de usuarios
    'games.middleware.HtmxMiddleware',                                 # Middleware personalizado para detectar peticiones HTMX
    'django.contrib.messages.middleware.MessageMiddleware',            # Sistema de mensajes flash
    'django.middleware.clickjacking.XFrameOptionsMiddleware',          # Protección contra clickjacking
]

# --- Configuración de URLs raíz del proyecto ---
ROOT_URLCONF = 'gamerank.urls'

# --- Configuración de plantillas (HTML) ---
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',  # Motor de plantillas de Django
        'DIRS': [],                                                    # Aquí puedes definir carpetas adicionales con plantillas
        'APP_DIRS': True,                                              # Busca plantillas dentro de cada app (en /templates)
        'OPTIONS': {
            'context_processors': [                                    # Procesadores que añaden datos al contexto global
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'games.context_processors.footer_stats',               # Procesador personalizado para estadísticas del pie
            ],
        },
    },
]

# --- WSGI (interfaz de entrada para servidores web) ---
WSGI_APPLICATION = 'gamerank.wsgi.application'

# --- Base de datos (SQLite en desarrollo) ---
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',              # Motor de base de datos
        'NAME': BASE_DIR / 'db.sqlite3',                     # Ruta al archivo de base de datos
    }
}

# --- Validadores de contraseña ---
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',  # Evita contraseñas similares al usuario
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',            # Exige longitud mínima
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',           # Evita contraseñas comunes
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',          # Evita contraseñas solo numéricas
    },
]

# --- Internacionalización y localización (idioma, zona horaria, traducciones) ---
from django.utils.translation import gettext_lazy as _

LANGUAGE_CODE = 'en-us'                          # Idioma por defecto: español de España
TIME_ZONE = 'Europe/Madrid'                      # Zona horaria: España peninsular

LANGUAGES = [
    ('es', _('Español')),                        # Idioma español disponible
    ('en', _('Inglés')),                         # Idioma inglés disponible
]

LOCALE_PATHS = [
    BASE_DIR / 'locale',                         # Carpeta donde se almacenarán las traducciones (`.po`, `.mo`)
]

# --- Archivos estáticos (CSS, JS, imágenes) ---
STATIC_URL = '/static/'                          # Ruta pública para acceder a estáticos
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'static'),
]         # Carpeta de estáticos personalizada
STATIC_ROOT = BASE_DIR / "staticfiles"  # Para producción

# --- Autenticación de usuarios (URLs de login/logout) ---
LOGIN_URL = '/login/'                            # Redirección a esta URL si intenta acceder sin login
LOGIN_REDIRECT_URL = '/'                         # Redirección después de login correcto
LOGOUT_REDIRECT_URL = '/'                        # Redirección después de logout

# --- Claves válidas para importar juegos (API interna) ---
ALLOWED_IMPORT_KEYS = ['xx34d23']                # Claves para proteger importaciones de datos

# --- Tipo de campo ID por defecto en modelos ---
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'  # Usar campos ID grandes por defecto