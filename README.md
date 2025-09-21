# 🔴 Pokemon Sorter - Proyecto Educativo de Algoritmos

Un proyecto Python completo que obtiene datos de Pokémon desde la PokeAPI y proporciona interfaces CLI y GUI para ordenar los datos usando 9 algoritmos de ordenamiento clásicos.

## 📚 Documentación Completa

- **📋 [INSTRUCCIONES.md](INSTRUCCIONES.md)** - Guía de uso paso a paso en español
- **📚 [DOCUMENTACION.md](DOCUMENTACION.md)** - Documentación completa del proyecto  
- **🔧 [DOCUMENTACION_TECNICA.md](DOCUMENTACION_TECNICA.md)** - Análisis técnico detallado del código
- **📖 [README.md](README.md)** - Este archivo (resumen general)

## Features

- **Data Source**: Fetches data from PokeAPI (no API key required)
- **9 Sorting Algorithms**: bubble, selection, insertion, merge, quick, heap, counting, radix, bucket
- **Dual Interface**: Command-line interface (CLI) and graphical user interface (GUI)
- **Data Validation**: Automatic constraint validation for specialized algorithms
- **Export Functionality**: Save sorted results to JSON files

## Project Structure

```
pokemon_sorter/
├── app.py                 # CLI application
├── gui.py                 # GUI application
├── requirements.txt       # Dependencies
├── README.md             # This file
├── algorithms/           # Sorting algorithms
│   ├── __init__.py
│   ├── bubble.py
│   ├── selection.py
│   ├── insertion.py
│   ├── merge.py
│   ├── quick.py
│   ├── heap.py
│   ├── counting.py
│   ├── radix.py
│   └── bucket.py
└── core/                 # Core utilities
    ├── __init__.py
    ├── api_client.py     # PokeAPI client
    └── helpers.py        # Helper functions
```

## Installation

1. Clone or download the project
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Command Line Interface (CLI)

```bash
python app.py --api --limit 120 --campo weight --algoritmo quick --salida out.json
```

**Arguments:**
- `--api`: Fetch Pokemon data from PokeAPI (required)
- `--limit`: Number of Pokemon to fetch (default: 150)
- `--campo`: Field to sort by (required)
- `--algoritmo`: Sorting algorithm to use (required)
- `--reverse`: Sort in descending order (optional)
- `--buckets-count`: Number of buckets for bucket sort (default: 10)
- `--salida`: Output file path to save results as JSON (optional)

**Available Fields:**
- `id` (int): Pokemon ID
- `name` (str): Pokemon name
- `height` (int): Pokemon height
- `weight` (int): Pokemon weight
- `base_experience` (int): Base experience points
- `order` (int): Pokemon order
- `type_primary` (str): Primary type name

**Available Algorithms:**
- `bubble`: Bubble sort
- `selection`: Selection sort
- `insertion`: Insertion sort
- `merge`: Merge sort
- `quick`: Quick sort
- `heap`: Heap sort
- `counting`: Counting sort (non-negative integers only)
- `radix`: Radix sort (integers only)
- `bucket`: Bucket sort (numeric values only)

### Graphical User Interface (GUI)

```bash
python gui.py
```

The GUI provides:
1. **Limit Entry**: Set number of Pokemon to fetch
2. **Load Button**: "Cargar de PokeAPI" to fetch data
3. **Campo Combobox**: Select field to sort by (auto-populated after load)
4. **Algoritmo Combobox**: Choose sorting algorithm
5. **Orden Combobox**: Select ascending (asc) or descending (desc) order
6. **Buckets Entry**: Number of buckets for bucket sort
7. **Sort Button**: "Ordenar" to perform sorting
8. **Save Button**: "Guardar..." to export results
9. **Log Area**: Shows messages, errors, and sorting results

## Algorithm Constraints

- **Counting Sort**: Only works with non-negative integers
- **Radix Sort**: Only works with integers (positive and negative)
- **Bucket Sort**: Only works with numeric values (integers and floats)
- **Other algorithms**: Work with any comparable data types

The application automatically validates these constraints and shows appropriate error messages.

## Examples

### CLI Examples

```bash
# Sort 100 Pokemon by name using merge sort
python app.py --api --limit 100 --campo name --algoritmo merge

# Sort Pokemon by weight in descending order using quick sort
python app.py --api --campo weight --algoritmo quick --reverse --salida sorted_weight.json

# Sort Pokemon by ID using counting sort (works because IDs are non-negative integers)
python app.py --api --limit 50 --campo id --algoritmo counting

# Sort Pokemon by height using bucket sort with 15 buckets
python app.py --api --campo height --algoritmo bucket --buckets-count 15
```

### GUI Usage

1. Run `python gui.py`
2. Set limit to 100
3. Click "Cargar de PokeAPI"
4. Wait for data to load (progress shown in log)
5. Select "name" from Campo dropdown
6. Select "merge" from Algoritmo dropdown
7. Keep "asc" for ascending order
8. Click "Ordenar"
9. View results in log area
10. Click "Guardar..." to save results

## Error Handling

The application includes comprehensive error handling:
- Network errors when fetching from PokeAPI
- Invalid input validation
- Algorithm constraint violations
- File I/O errors
- User-friendly error messages in both CLI and GUI

## Performance Notes

- **Rate Limiting**: Small delays between API requests to avoid overwhelming PokeAPI
- **Memory Usage**: All data is kept in memory; suitable for datasets up to ~1000 Pokemon
- **Algorithm Complexity**: 
  - O(n²): bubble, selection, insertion
  - O(n log n): merge, quick, heap
  - O(n + k): counting, radix, bucket (under optimal conditions)

## Dependencies

- `requests==2.31.0`: For HTTP requests to PokeAPI
- `tkinter`: GUI framework (included with Python on Windows)

## License

This project is for educational purposes demonstrating sorting algorithms and API integration.
