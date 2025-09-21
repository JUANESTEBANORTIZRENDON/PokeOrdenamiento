"""
Paquete de utilidades centrales para Pokemon Sorter.
Contiene cliente API y funciones auxiliares.
"""

from .api_client import fetch_pokemon_list, fetch_pokemon_detail, load_pokemon
from .helpers import detect_fields, to_comparable, is_all_int_nonneg, is_all_int, is_all_numeric

__all__ = [
    'fetch_pokemon_list',
    'fetch_pokemon_detail', 
    'load_pokemon',
    'detect_fields',
    'to_comparable',
    'is_all_int_nonneg',
    'is_all_int',
    'is_all_numeric'
]
