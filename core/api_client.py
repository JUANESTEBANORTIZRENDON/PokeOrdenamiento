"""
Cliente API para obtener datos de Pokémon desde PokeAPI.
Maneja limitación de velocidad y normalización de datos.
"""

import requests
import time
from typing import List, Dict, Any
import sys
import os

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import POKEAPI_POKEMON_ENDPOINT, REQUEST_TIMEOUT, MAX_CONCURRENT_REQUESTS, REQUEST_DELAY


def fetch_pokemon_list(limit: int = 200, offset: int = 0) -> List[Dict[str, Any]]:
    """
    Obtiene una lista de Pokémon desde la PokeAPI.
    
    Args:
        limit: Número de Pokémon a obtener (máx 200)
        offset: Desplazamiento inicial para paginación
        
    Returns:
        Lista de Pokémon con campos 'name' y 'url'
        
    Raises:
        requests.RequestException: Si la petición API falla
    """
    url = f"{POKEAPI_POKEMON_ENDPOINT}?limit={limit}&offset={offset}"
    
    try:
        response = requests.get(url, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        data = response.json()
        return data.get('results', [])
    except requests.RequestException as e:
        raise requests.RequestException(f"Error al obtener lista de Pokémon: {e}")


def fetch_pokemon_detail(url: str) -> Dict[str, Any]:
    """
    Obtiene información detallada de un Pokémon específico.
    
    Args:
        url: URL desde donde obtener los detalles del Pokémon
        
    Returns:
        Diccionario con datos normalizados del Pokémon
        
    Raises:
        requests.RequestException: Si la petición API falla
    """
    try:
        response = requests.get(url, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        data = response.json()
        
        # Normalizar los datos según los requerimientos
        normalized = {
            'id': data.get('id', 0),
            'name': data.get('name', ''),
            'height': data.get('height', 0),
            'weight': data.get('weight', 0),
            'base_experience': data.get('base_experience', 0),
            'order': data.get('order', 0),
            'type_primary': ''
        }
        
        # Extraer tipo primario (primer tipo si está disponible)
        types = data.get('types', [])
        if types:
            # Los tipos están ordenados por slot, obtener el primero
            first_type = min(types, key=lambda t: t.get('slot', 999))
            type_info = first_type.get('type', {})
            normalized['type_primary'] = type_info.get('name', '')
        
        return normalized
        
    except requests.RequestException as e:
        raise requests.RequestException(f"Error al obtener detalles del Pokémon desde {url}: {e}")


def load_pokemon(limit: int = 150, progress_callback=None) -> List[Dict[str, Any]]:
    """
    Carga datos de Pokémon con detalles desde PokeAPI.
    Optimizado para carga más rápida con peticiones concurrentes y mejor manejo de errores.
    
    Args:
        limit: Número de Pokémon a cargar
        progress_callback: Función callback opcional para actualizaciones de progreso
        
    Returns:
        Lista de diccionarios de Pokémon normalizados
        
    Raises:
        requests.RequestException: Si las peticiones API fallan
    """
    import concurrent.futures
    import threading
    
    if progress_callback:
        progress_callback(f"Obteniendo lista de {limit} Pokemon...")
    else:
        print(f"Obteniendo lista de {limit} Pokémon...")
    
    # Obtener la lista de Pokémon
    pokemon_list = fetch_pokemon_list(limit=limit, offset=0)
    
    if not pokemon_list:
        raise ValueError("No se recibieron datos de Pokémon desde la API")
    
    # Limitar a la cantidad solicitada
    pokemon_list = pokemon_list[:limit]
    
    if progress_callback:
        progress_callback(f"Cargando detalles de {len(pokemon_list)} Pokemon...")
    else:
        print(f"Obteniendo detalles de {len(pokemon_list)} Pokémon...")
    
    detailed_pokemon = []
    total = len(pokemon_list)
    completed = 0
    lock = threading.Lock()
    
    def fetch_single_pokemon(pokemon_info):
        """Obtiene los detalles de un solo Pokémon con manejo de errores."""
        nonlocal completed
        try:
            detail = fetch_pokemon_detail(pokemon_info['url'])
            
            with lock:
                detailed_pokemon.append(detail)
                completed += 1
                
                # Actualización de progreso
                if progress_callback:
                    progress_callback(f"Progreso: {completed}/{total} Pokemon cargados")
                elif completed % 5 == 0 or completed == total:
                    print(f"Progreso: {completed}/{total} Pokémon cargados")
                    
            return detail
        except requests.RequestException as e:
            with lock:
                completed += 1
                if progress_callback:
                    progress_callback(f"Advertencia: Error cargando {pokemon_info.get('name', 'unknown')}")
                else:
                    print(f"Advertencia: Error al cargar detalles de {pokemon_info.get('name', 'desconocido')}: {e}")
            return None
    
    # Usar ThreadPoolExecutor para peticiones concurrentes (pero limitar para no sobrecargar la API)
    max_workers = min(MAX_CONCURRENT_REQUESTS, len(pokemon_list))
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Enviar todas las peticiones
        future_to_pokemon = {
            executor.submit(fetch_single_pokemon, pokemon): pokemon 
            for pokemon in pokemon_list
        }
        
        # Agregar pequeño retraso entre envíos para ser respetuoso con la API
        for i, future in enumerate(future_to_pokemon):
            if i > 0:
                time.sleep(REQUEST_DELAY)
        
        # Esperar a que todas se completen
        concurrent.futures.wait(future_to_pokemon)
    
    # Filtrar resultados None (peticiones fallidas)
    detailed_pokemon = [p for p in detailed_pokemon if p is not None]
    
    success_msg = f"Cargados exitosamente {len(detailed_pokemon)} Pokemon con detalles"
    if progress_callback:
        progress_callback(success_msg)
    else:
        print(success_msg)
        
    return detailed_pokemon
