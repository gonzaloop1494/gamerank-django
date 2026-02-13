# Este middleware añade una propiedad `htmx` al objeto `request`
# que indica si la petición proviene de una llamada HTMX (AJAX frontend).

class HtmxMiddleware:
    def __init__(self, get_response):
        # Guarda la función que manejará la petición
        self.get_response = get_response

    def __call__(self, request):
        # HTMX envía una cabecera especial "HX-Request: true" en sus peticiones
        # Aquí comprobamos si está presente y es "true"
        request.htmx = request.headers.get("HX-Request") == "true"

        # Continuamos el procesamiento normal
        response = self.get_response(request)
        return response