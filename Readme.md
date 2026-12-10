# 🔴 La Pokédex Completa

Programa en Python que consulta la [PokéAPI](https://pokeapi.co/), muestra las estadísticas de un Pokémon en consola y guarda cada consulta en un archivo JSON individual.

## ✨ Características

- Muestra **peso, tamaño, movimientos, habilidades y tipos**.
- Muestra el **link de la imagen frontal (sprite)** y permite descargarla.
- Cada consulta crea un **nuevo archivo `.json`** en la carpeta `pokedex/`.
- Manejo de errores: Pokémon inexistente, falta de internet y tiempo agotado.

## 📦 Requisitos

- Python 3.8 o superior
- Librería `requests`

## ⚙️ Instalación

```bash
git clone https://github.com/luceroalvez-boop/reto_pokeapi.git
cd reto_pokeapi
pip install -r requirements.txt
```

## ▶️ Uso

```bash
python reto_final_pokedex.py
```

Escribe el nombre (`pikachu`) o el número (`25`) de un Pokémon. Escribe `salir` para terminar.

## 🖼️ Ejemplo de búsqueda exitosa

![Búsqueda exitosa](capturas/busqueda_exitosa.png)

![Archivos JSON generados](capturas/json_generado.png)

## 📁 Estructura del proyecto

```
reto_pokeapi/
├── reto_final_pokedex.py   # Código principal (comentado)
├── requirements.txt        # Dependencias
├── README.md
├── capturas/               # Capturas de pantalla (evidencia)
└── pokedex/                # JSON generados por cada consulta
```

## 🧠 Lo que aprendí sobre APIs

- Una API REST se consulta con peticiones HTTP (`GET`) y devuelve datos en formato JSON.
- Hay que revisar el **código de estado** (200 = éxito, 404 = no encontrado).
- Los datos vienen anidados: hay que navegar diccionarios y listas para llegar a lo útil.
- Las unidades de la API no son las habituales (peso en hectogramos, altura en decímetros) y se deben convertir.
- Es importante usar `timeout` y `try/except` para que el programa no se caiga sin internet.

## 👤 Autor

Lucerito