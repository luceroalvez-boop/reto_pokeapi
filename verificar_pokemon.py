import requests
def verificar_pokemon():
    nombre_ingresado = input("Ingresa el nombre del Pokemon: ").strip().lower()
    
    if not nombre_ingresado:
        print("Debes ingresar un nombre valido.")
        return
    
    url = f"https://pokeapi.co/api/v2/pokemon/{nombre_ingresado}"
    
    try:
        respuesta = requests.get(url, timeout=5)
        
        if respuesta.status_code == 200:
            print("Pokemon encontrado")
        elif respuesta.status_code == 404:
            print("Pokemon no encontrado")
        else:
            print(f"Codigo de estado recibido: {respuesta.status_code}")
            
    except requests.exceptions.Timeout:
        print("Error: se agoto el tiempo de espera (timeout) al conectar con la PokeAPI.")
    except requests.exceptions.RequestException as e:
        print(f"Error al realizar la peticion: {e}")
        
if __name__ == "__main__":
    verificar_pokemon()