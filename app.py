"""
Aplicación CLI para Pokemon Sorter.
Proporciona interfaz de línea de comandos para obtener y ordenar datos de Pokémon.
"""

import argparse
import json
import sys
from typing import Dict, Any, List

from core import load_pokemon, detect_fields, is_all_int_nonneg, is_all_int, is_all_numeric
from algorithms import (
    bubble_sort, selection_sort, insertion_sort, merge_sort, quick_sort,
    heap_sort, counting_sort, radix_sort, bucket_sort
)


# Mapeo de algoritmos
ALGORITHMS = {
    'bubble': bubble_sort,
    'selection': selection_sort,
    'insertion': insertion_sort,
    'merge': merge_sort,
    'quick': quick_sort,
    'heap': heap_sort,
    'counting': counting_sort,
    'radix': radix_sort,
    'bucket': bucket_sort
}


def validate_algorithm_constraints(pokemon_data: List[Dict[str, Any]], field: str, algorithm: str):
    """
    Valida que el algoritmo seleccionado pueda funcionar con los datos del campo dado.
    
    Args:
        pokemon_data: Lista de diccionarios de Pokémon
        field: Nombre del campo por el cual ordenar
        algorithm: Nombre del algoritmo a usar
        
    Raises:
        ValueError: Si no se cumplen las restricciones del algoritmo
    """    
    if not pokemon_data:
        return True
    
    # Create key function for the field
    key_func = lambda x: x.get(field, 0)
    
    if algorithm == 'counting':
        if not is_all_int_nonneg(pokemon_data, key_func):
            raise ValueError(f"Counting sort requiere enteros no negativos. El campo '{field}' contiene otros valores.")
    
    elif algorithm == 'radix':
        if not is_all_int(pokemon_data, key_func):
            raise ValueError(f"Radix sort requiere enteros. El campo '{field}' contiene valores no enteros.")
    
    elif algorithm == 'bucket':
        if not is_all_numeric(pokemon_data, key_func):
            raise ValueError(f"Bucket sort requiere valores numéricos. El campo '{field}' contiene valores no numéricos.")
    
    return True


def print_results(sorted_data: List[Dict[str, Any]], args):
    """
    Imprime resultados del ordenamiento en consola.
    
    Args:
        sorted_data: Lista ordenada de Pokémon
        args: Argumentos de línea de comandos
    """
    print(f"\n=== RESULTADOS DEL ORDENAMIENTO ===")
    for i, pokemon in enumerate(sorted_data[:5]):
        value = pokemon.get(args.campo, 'N/A')
        print(f"  {i+1}. {pokemon.get('name', 'Unknown')} - {args.campo}: {value}")
    
    if len(sorted_data) > 5:
        print(f"  ... and {len(sorted_data) - 5} more")


def main():
    """Main CLI application function."""
    parser = argparse.ArgumentParser(
        description='Pokemon Sorter - Sort Pokemon data using various algorithms',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python app.py --api --limit 120 --campo weight --algoritmo quick --salida out.json
  python app.py --api --campo name --algoritmo merge --reverse
  python app.py --api --limit 50 --campo id --algoritmo counting
        """
    )
    
    parser.add_argument('--api', action='store_true',
                       help='Fetch Pokemon data from PokeAPI')
    parser.add_argument('--limit', type=int, default=150,
                       help='Number of Pokemon to fetch (default: 150)')
    parser.add_argument('--campo', type=str, required=True,
                       help='Field to sort by (e.g., name, weight, height)')
    parser.add_argument('--algoritmo', type=str, required=True,
                       choices=list(ALGORITHMS.keys()),
                       help='Sorting algorithm to use')
    parser.add_argument('--reverse', action='store_true',
                       help='Sort in descending order')
    parser.add_argument('--buckets-count', type=int, default=10,
                       help='Number of buckets for bucket sort (default: 10)')
    parser.add_argument('--salida', type=str,
                       help='Output file path to save sorted results as JSON')
    
    args = parser.parse_args()
    
    try:
        # Load Pokemon data
        if args.api:
            print("Fetching Pokemon data from PokeAPI...")
            pokemon_data = load_pokemon(args.limit)
        else:
            print("Error: --api flag is required to fetch data")
            sys.exit(1)
        
        if not pokemon_data:
            print("Error: No Pokemon data loaded")
            sys.exit(1)
        
        # Detect available fields
        available_fields = detect_fields(pokemon_data)
        print(f"Available fields: {', '.join(available_fields)}")
        
        # Validate field
        if args.campo not in available_fields:
            print(f"Error: Field '{args.campo}' not found in Pokemon data")
            print(f"Available fields: {', '.join(available_fields)}")
            sys.exit(1)
        
        # Validate algorithm constraints
        try:
            validate_algorithm_constraints(pokemon_data, args.campo, args.algoritmo)
        except ValueError as e:
            print(f"Error: {e}")
            sys.exit(1)
        
        # Get the sorting algorithm
        sort_func = ALGORITHMS[args.algoritmo]
        
        # Create key function
        key_func = lambda x: x.get(args.campo, 0)
        
        # Prepare algorithm arguments
        sort_kwargs = {}
        if args.algoritmo == 'bucket':
            sort_kwargs['buckets_count'] = args.buckets_count
        
        # Sort the data
        print(f"Sorting {len(pokemon_data)} Pokemon by '{args.campo}' using {args.algoritmo} sort...")
        
        try:
            sorted_data = sort_func(
                pokemon_data,
                key=key_func,
                reverse=args.reverse,
                **sort_kwargs
            )
        except Exception as e:
            print(f"Error during sorting: {e}")
            sys.exit(1)
        
        # Print summary
        order_str = "descendente" if args.reverse else "ascendente"
        print(f"\nSorting completed successfully!")
        print(f"Elementos: {len(sorted_data)}")
        print(f"Campo: {args.campo}")
        print(f"Algoritmo: {args.algoritmo}")
        print(f"Orden: {order_str}")
        
        print_results(sorted_data, args)
        
        # Save to file if requested
        if args.salida:
            try:
                with open(args.salida, 'w', encoding='utf-8') as f:
                    json.dump(sorted_data, f, indent=2, ensure_ascii=False)
                print(f"Resultados guardados en {args.salida}")
            except Exception as e:
                print(f"Error al guardar archivo: {e}")
                sys.exit(1)
        
        print("\nDone!")
        
    except KeyboardInterrupt:
        print("\nOperation cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
