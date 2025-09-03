from fastapi import FastAPI

# Crear la aplicación FastAPI
app = FastAPI()

@app.get("/")

def inicio():
    return{"mensaje":"Bienvenido a la API de la tienda"}

# Ruta 2: /cliente/{nombre}

@app.get("/cliente/{nombre}")

def saludar_cliente(nombre:str):
    return {"mensaje": f"Hola {nombre}, gracias por visitarnos."}

# Ruta 3: /producto

@app.get("/producto")

def ver_producto(nombre:str,precio:float):

    return("mensaje:" f"Producto: {nombre}, Precio: ${precio}")

# Ruta 4: /descuento

@app.get("/descuento")

def descuento_produto(porcentaje:float,precio:float):
    descuento = precio * (porcentaje / 100)
    total = precio - descuento
    return("mensaje: " f"Precio normal: {precio}, Precio con descuento: ${total}")

