#  Configuración del Pokemon Sorter

# URLs de la API
POKEAPI_BASE_URL = "https://pokeapi.co/api/v2"
POKEAPI_POKEMON_ENDPOINT = f"{POKEAPI_BASE_URL}/pokemon"

# Para probar errores de conexión, cambia a una URL inválida:
#POKEAPI_BASE_URL = "https://api-inexistente.com/v2"
#POKEAPI_POKEMON_ENDPOINT = f"{POKEAPI_BASE_URL}/pokemon"

# Configuración de timeouts y límites
REQUEST_TIMEOUT = 10  # segundos
MAX_CONCURRENT_REQUESTS = 10
REQUEST_DELAY = 0.02  # 20ms entre requests

# Límites de datos
DEFAULT_LIMIT = 50
MAX_LIMIT = 200
MIN_LIMIT = 1

#Configuración de GUI
DEFAULT_BUCKETS = 10
MIN_BUCKETS = 1
MAX_BUCKETS = 100
