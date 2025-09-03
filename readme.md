Preguntas y respuestas

1. ¿Qué diferencia hay entre un parámetro de ruta y uno de consulta?

Parámetro de ruta: forma parte de la URL fija → /cliente/{nombre}.
Ejemplo: /cliente/Ana.

Parámetro de consulta: se envía después de ? en la URL → /producto?nombre=Zapatos&precio=120.

2. ¿Qué sucede si no envío un parámetro requerido?

FastAPI devuelve un error automático 422 Unprocessable Entity, indicando que falta un parámetro obligatorio.

3. ¿Qué error obtengo si accedo a una ruta no definida?

Devuelve un error 404 Not Found, porque la ruta no existe.

4. ¿Cómo sabías qué tipo de datos usar en los parámetros (str, int, etc.)?

Lo definimos en la función con anotaciones de tipo en Python:

nombre: str → texto.

precio: float → números con decimales.

porcentaje: float → números con decimales.

FastAPI usa esas anotaciones para validar los datos y generar la documentación automáticamente en Swagger.