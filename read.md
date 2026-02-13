# ENTREGA CONVOCATORIA MAYO

## Datos
* Nombre: Gonzalo Pacheco Agredano
* Titulación: Grado en Ingeniería de Sistemas de Telecomunicación
* Cuenta en laboratorios: gonzalop
* Cuenta URJC: g.pacheco.2022@alumnos.urjc.es
* Vídeo básico (URL): https://youtu.be/ejemplo_video_basico
* Vídeo parte opcional (URL): https://youtu.be/ejemplo_video_opcional
* Despliegue (URL): https://nombreusuario.pythonanywhere.com/
* Contraseñas: xx34d23
* Cuenta Admin Site: gonza / gonza

## Resumen parte obligatoria
GameRank es una aplicación web desarrollada con Django que permite explorar videojuegos, valorarlos y comentarlos. Se cargan desde una fuente XML remota y se representan con campos como título, plataforma, género, imagen, etc. Los usuarios pueden iniciar sesión, seguir juegos, puntuar y comentar.

Cuenta con las siguientes funcionalidades:
- Página principal con listado ordenado por puntuación media
- Página de detalles de cada juego
- Página dinámica HTMX con recarga de comentarios
- Páginas de usuario (perfil, juegos votados, seguidos)
- Página de configuración personal
- Página de ayuda
- Autenticación y protección de vistas
- Exportación individual de juegos como JSON
- Acceso completo al Admin Site

## Lista partes opcionales
* Favicon del sitio: Añadido `favicon.ico` en `static/img` y referenciado en base.html
* Personalización de tipo y tamaño de letra en configuración de usuario
* Previsualización dinámica de comentarios usando HTMX
* Context processor personalizado para mostrar métricas en pie de página