"""
La Pokédex Completa
-------------------
Programa de consola que consulta la PokéAPI (https://pokeapi.co),
muestra las estadísticas de un Pokémon y guarda cada consulta
en un archivo JSON individual dentro de la carpeta "pokedex".
"""

import json
import os
from datetime import datetime

import requests  # Librería externa para hacer peticiones HTTP

# ----------------------------- CONSTANTES ---------------------------------
URL_API = "https://pokeapi.co/api/v2/pokemon/"  # Endpoint base de la API
CARPETA_JSON = "pokedex"                        # Carpeta donde se guardan los JSON
CARPETA_IMAGENES = os.path.join(CARPETA_JSON, "imagenes")  # Imágenes descargadas
MAX_MOVIMIENTOS_EN_PANTALLA = 10                # Límite para no saturar la consola


def consultar_pokemon(nombre):
    """
    Hace la petición GET a la PokéAPI con el nombre (o número) del Pokémon.
    Devuelve el JSON como diccionario, o None si hubo un error
    (Pokémon no encontrado, sin internet, tiempo agotado, etc.).
    """
    url = URL_API + str(nombre).strip().lower()
    try:
        respuesta = requests.get(url, timeout=10)
    except requests.exceptions.RequestException as error:
        print(f"\n[!] Error de conexión: {error}")
        return None

    if respuesta.status_code == 404:
        print(f"\n[!] No se encontró ningún Pokémon llamado '{nombre}'.")
        return None
    if respuesta.status_code != 200:
        print(f"\n[!] La API respondió con el código {respuesta.status_code}.")
        return None

    return respuesta.json()


def extraer_datos(datos):
    """
    Recibe el JSON completo de la API y extrae solo lo que necesitamos:
    id, nombre, peso (kg), tamaño (m), movimientos, habilidades, tipos
    y el link de la imagen frontal (sprite).
    La API entrega el peso en hectogramos y la altura en decímetros,
    por eso se divide entre 10 para convertir a kg y metros.
    """
    return {
        "id": datos["id"],
        "nombre": datos["name"].capitalize(),
        "peso_kg": datos["weight"] / 10,
        "tamano_m": datos["height"] / 10,
        "movimientos": [m["move"]["name"] for m in datos["moves"]],
        "habilidades": [h["ability"]["name"] for h in datos["abilities"]],
        "tipos": [t["type"]["name"] for t in datos["types"]],
        "imagen_frontal": datos["sprites"]["front_default"],
    }


def mostrar_datos(pokemon):
    """
    Imprime en consola las estadísticas del Pokémon con formato legible.
    Solo muestra los primeros movimientos (el JSON guardado los contiene todos).
    """
    print("\n" + "=" * 50)
    print(f"  #{pokemon['id']} - {pokemon['nombre']}")
    print("=" * 50)
    print(f"Peso:         {pokemon['peso_kg']} kg")
    print(f"Tamaño:       {pokemon['tamano_m']} m")
    print(f"Tipos:        {', '.join(pokemon['tipos'])}")
    print(f"Habilidades:  {', '.join(pokemon['habilidades'])}")

    total = len(pokemon["movimientos"])
    primeros = pokemon["movimientos"][:MAX_MOVIMIENTOS_EN_PANTALLA]
    print(f"Movimientos ({total} en total, mostrando {len(primeros)}):")
    for movimiento in primeros:
        print(f"   - {movimiento}")

    print(f"Imagen:       {pokemon['imagen_frontal']}")
    print("=" * 50)


def guardar_json(pokemon):
    """
    Guarda los datos del Pokémon en un archivo .json NUEVO dentro de la
    carpeta "pokedex". El nombre incluye fecha y hora, así cada consulta
    genera un archivo distinto y nunca se sobrescribe uno anterior.
    Devuelve la ruta del archivo creado.
    """
    os.makedirs(CARPETA_JSON, exist_ok=True)  # Crea la carpeta si no existe
    marca_tiempo = datetime.now().strftime("%Y%m%d_%H%M%S")
    nombre_archivo = f"{pokemon['nombre'].lower()}_{marca_tiempo}.json"
    ruta = os.path.join(CARPETA_JSON, nombre_archivo)

    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(pokemon, archivo, indent=4, ensure_ascii=False)

    return ruta


def descargar_imagen(pokemon):
    """
    Descarga la imagen frontal (sprite) del Pokémon y la guarda
    en pokedex/imagenes/. Si el Pokémon no tiene sprite, avisa al usuario.
    """
    url = pokemon["imagen_frontal"]
    if not url:
        print("[!] Este Pokémon no tiene imagen frontal disponible.")
        return

    try:
        respuesta = requests.get(url, timeout=10)
        respuesta.raise_for_status()
    except requests.exceptions.RequestException as error:
        print(f"[!] No se pudo descargar la imagen: {error}")
        return

    os.makedirs(CARPETA_IMAGENES, exist_ok=True)
    ruta = os.path.join(CARPETA_IMAGENES, f"{pokemon['nombre'].lower()}.png")
    with open(ruta, "wb") as archivo:
        archivo.write(respuesta.content)
    print(f"Imagen descargada en: {ruta}")


def main():
    """
    Función principal: pide un nombre en bucle, consulta la API,
    muestra los datos, guarda el JSON y ofrece descargar la imagen.
    El usuario escribe 'salir' para terminar el programa.
    """
    print("*** LA POKÉDEX COMPLETA ***")
    while True:
        entrada = input("\nNombre o número del Pokémon (o 'salir'): ").strip()
        if entrada.lower() == "salir":
            print("¡Hasta pronto, entrenador!")
            break
        if not entrada:
            print("[!] Escribe un nombre o número.")
            continue

        datos = consultar_pokemon(entrada)
        if datos is None:
            continue  # Hubo error: volvemos a pedir otro Pokémon

        pokemon = extraer_datos(datos)
        mostrar_datos(pokemon)

        ruta = guardar_json(pokemon)
        print(f"Datos guardados en: {ruta}")

        if input("¿Descargar la imagen? (s/n): ").strip().lower() == "s":
            descargar_imagen(pokemon)


# Solo ejecuta main() si el archivo se corre directamente
if __name__ == "__main__":
    main()