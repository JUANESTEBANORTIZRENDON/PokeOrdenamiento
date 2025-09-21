#  Documentación Técnica - Pokemon Sorter

##  Análisis Detallado del Código

###  Arquitectura del Sistema

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Interfaces    │    │   Algoritmos    │    │      Core       │
│                 │    │                 │    │                 │
│  • app.py       │◄──►│  • bubble.py    │◄──►│  • api_client   │
│  • gui.py       │    │  • merge.py     │    │  • helpers.py   │
│  • gui_pokedex  │    │  • quick.py     │    │                 │
└─────────────────┘    │  • ... (9 más)  │    └─────────────────┘
                       └─────────────────┘
```

##  Análisis por Módulos

### 1. 📡 core/api_client.py

#### Función: `fetch_pokemon_list()`
```python
def fetch_pokemon_list(limit: int = 200, offset: int = 0) -> List[Dict[str, Any]]:
```
**Propósito**: Obtiene lista básica de Pokémon desde PokeAPI
**Parámetros**:
- `limit`: Número máximo de Pokémon (máx 200 por API)
- `offset`: Desplazamiento para paginación
**Retorna**: Lista con `name` y `url` de cada Pokémon
**Manejo de errores**: `requests.RequestException` con mensaje descriptivo

#### Función: `fetch_pokemon_detail()`
```python
def fetch_pokemon_detail(url: str) -> Dict[str, Any]:
```
**Propósito**: Obtiene detalles completos de un Pokémon específico
**Normalización de datos**:
```python
normalized = {
    'id': data.get('id', 0),
    'name': data.get('name', ''),
    'height': data.get('height', 0),
    'weight': data.get('weight', 0),
    'base_experience': data.get('base_experience', 0),
    'order': data.get('order', 0),
    'type_primary': ''  # Extraído de types[0] si existe
}
```

#### Función: `load_pokemon()` - Versión Optimizada
```python
def load_pokemon(limit: int = 150, progress_callback=None) -> List[Dict[str, Any]]:
```
**Optimizaciones implementadas**:
1. **Concurrencia**: `ThreadPoolExecutor` con máximo 10 workers
2. **Rate limiting**: 20ms entre envíos de requests
3. **Resilencia**: Continúa aunque algunos requests fallen
4. **Progress tracking**: Callbacks para actualizar UI
5. **Thread safety**: `threading.Lock()` para variables compartidas

**Flujo de ejecución**:
```python
# 1. Obtener lista básica
pokemon_list = fetch_pokemon_list(limit, 0)

# 2. Configurar concurrencia
max_workers = min(10, len(pokemon_list))
with ThreadPoolExecutor(max_workers=max_workers) as executor:
    # 3. Enviar requests concurrentes
    futures = {executor.submit(fetch_single_pokemon, p): p for p in pokemon_list}
    
    # 4. Esperar completación
    concurrent.futures.wait(futures)
```

### 2. 🛠️ core/helpers.py

#### Función: `detect_fields()`
```python
def detect_fields(items: List[Dict]) -> List[str]:
```
**Algoritmo**:
1. Itera sobre todos los items
2. Extrae todas las claves únicas
3. Retorna lista ordenada alfabéticamente
**Uso**: Poblar dinámicamente comboboxes en GUI

#### Función: `to_comparable()`
```python
def to_comparable(value) -> Union[int, float, str]:
```
**Lógica de conversión**:
```python
if value is None: return ""
if isinstance(value, (int, float)): return value
if isinstance(value, str): return value.lower()
return str(value).lower()
```
**Propósito**: Normalizar valores para comparación consistente

#### Funciones de Validación
```python
def is_all_int_nonneg(items, key=lambda x: x) -> bool:
def is_all_int(items, key=lambda x: x) -> bool:
def is_all_numeric(items, key=lambda x: x) -> bool:
```
**Patrón común**:
1. Verificar lista no vacía
2. Aplicar función `key` a cada item
3. Validar tipo de dato resultante
4. Manejar excepciones (`TypeError`, `KeyError`, `AttributeError`)

### 3. ⚙️ Algoritmos de Ordenamiento

#### Signatura Estándar
```python
def algorithm_sort(items, key=lambda x: x, reverse=False, **kwargs):
    """
    Args:
        items: Lista de elementos a ordenar
        key: Función para extraer valor de comparación
        reverse: True para orden descendente
        **kwargs: Parámetros específicos del algoritmo
    
    Returns:
        Nueva lista ordenada (no modifica original)
    """
```

#### Ejemplo: Merge Sort
```python
def merge_sort(items, key=lambda x: x, reverse=False, **kwargs):
    if not items:
        return []
    
    result = items.copy()  # No modificar original
    
    def merge(left, right):
        # Combinar dos listas ordenadas
        merged = []
        i = j = 0
        
        while i < len(left) and j < len(right):
            left_key = to_comparable(key(left[i]))
            right_key = to_comparable(key(right[j]))
            
            should_take_left = left_key <= right_key if not reverse else left_key >= right_key
            
            if should_take_left:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged
    
    def merge_sort_recursive(arr):
        if len(arr) <= 1:
            return arr
        
        mid = len(arr) // 2
        left = merge_sort_recursive(arr[:mid])
        right = merge_sort_recursive(arr[mid:])
        
        return merge(left, right)
    
    return merge_sort_recursive(result)
```

#### Algoritmos con Restricciones

**Counting Sort**:
```python
# Validación inicial
if not is_all_int_nonneg(items, key):
    raise ValueError("Counting sort only works with non-negative integers")

# Algoritmo
values = [key(item) for item in items]
max_val = max(values)
min_val = min(values)
range_size = max_val - min_val + 1
count = [0] * range_size

# Contar ocurrencias
for item in items:
    val = key(item)
    count[val - min_val] += 1
```

### 4. 📱 Aplicación CLI (app.py)

#### Configuración de Argumentos
```python
parser = argparse.ArgumentParser(
    description='Pokemon Sorter - Sort Pokemon data using various algorithms',
    formatter_class=argparse.RawDescriptionHelpFormatter,
    epilog="""Examples: ..."""
)

parser.add_argument('--api', action='store_true', help='Fetch Pokemon data from PokeAPI')
parser.add_argument('--limit', type=int, default=150, help='Number of Pokemon to fetch')
parser.add_argument('--campo', type=str, required=True, help='Field to sort by')
parser.add_argument('--algoritmo', type=str, required=True, choices=list(ALGORITHMS.keys()))
parser.add_argument('--reverse', action='store_true', help='Sort in descending order')
parser.add_argument('--buckets-count', type=int, default=10, help='Number of buckets for bucket sort')
parser.add_argument('--salida', type=str, help='Output file path to save results as JSON')
```

#### Flujo de Ejecución
```python
def main():
    # 1. Parsear argumentos
    args = parser.parse_args()
    
    # 2. Cargar datos
    pokemon_data = load_pokemon(args.limit)
    
    # 3. Validar campo
    available_fields = detect_fields(pokemon_data)
    if args.campo not in available_fields:
        print(f"Error: Field '{args.campo}' not found")
        sys.exit(1)
    
    # 4. Validar restricciones de algoritmo
    validate_algorithm_constraints(pokemon_data, args.campo, args.algoritmo)
    
    # 5. Ejecutar ordenamiento
    sort_func = ALGORITHMS[args.algoritmo]
    sorted_data = sort_func(pokemon_data, key=lambda x: x.get(args.campo, 0), 
                           reverse=args.reverse, buckets_count=args.buckets_count)
    
    # 6. Mostrar resultados y guardar si se especifica
    print_results(sorted_data, args)
    if args.salida:
        save_to_json(sorted_data, args.salida)
```

### 5. 🎨 GUI Pokédex (gui_pokedex.py)

#### Arquitectura de la Clase
```python
class PokemonSorterGUI:
    def __init__(self, root):
        # Configuración inicial
        self.root = root
        self.pokemon_data: List[Dict[str, Any]] = []
        self.sorted_data: List[Dict[str, Any]] = []
        self.available_fields: List[str] = []
        self.is_loading = False
        
        # Configurar estilos y crear widgets
        self.setup_styles()
        self.create_widgets()
```

#### Sistema de Estilos Pokédex
```python
def setup_styles(self):
    style = ttk.Style()
    
    # Colores temáticos
    style.configure('Pokedex.TFrame', 
                   background=POKEDEX_WHITE,
                   relief='raised', borderwidth=3)
    
    style.configure('Load.TButton',
                   background=POKEDEX_GREEN,
                   foreground=POKEDEX_WHITE,
                   font=('Arial', 10, 'bold'))
```

#### Manejo Dinámico de Controles
```python
def on_algorithm_changed(self, event=None):
    """Mostrar/ocultar campo buckets según algoritmo seleccionado"""
    selected_algorithm = self.algoritmo_var.get()
    
    if selected_algorithm == 'bucket':
        self.show_buckets_controls()
    else:
        self.hide_buckets_controls()

def show_buckets_controls(self):
    """Mostrar controles de buckets"""
    self.buckets_label.grid(row=2, column=2, sticky=tk.W, padx=10, pady=5)
    self.buckets_entry.grid(row=2, column=3, sticky=tk.W, padx=(5, 10), pady=5)

def hide_buckets_controls(self):
    """Ocultar controles de buckets"""
    self.buckets_label.grid_remove()
    self.buckets_entry.grid_remove()
```

#### Threading para Carga Asíncrona
```python
def load_pokemon_data(self):
    # Configurar UI para estado de carga
    self.is_loading = True
    self.load_button.config(state="disabled", text="⏳ CARGANDO...")
    self.progress_bar.grid()
    
    def load_thread():
        try:
            # Carga con callback de progreso
            self.pokemon_data = load_pokemon(limit, progress_callback=self.progress_callback)
            
            # Actualizar UI en hilo principal
            self.root.after(0, self.on_data_loaded)
        except Exception as e:
            self.root.after(0, lambda: self.on_load_error(str(e)))
    
    threading.Thread(target=load_thread, daemon=True).start()
```

#### Formateo de Salida Optimizado
```python
def _format_entry(self, p: dict, campo: str) -> str:
    """Formatear entrada priorizando campo seleccionado"""
    # Campo seleccionado primero
    campo_val = p.get(campo, 'N/A')
    parts = [f"{campo}: {campo_val}"]
    
    # Priorizar name e id
    parts.append(f"name: {p.get('name', 'Unknown')}")
    parts.append(f"id: {p.get('id', 'N/A')}")
    
    # Agregar resto de campos
    rest_fields = ['height', 'weight', 'base_experience', 'order', 'type_primary']
    for key in rest_fields:
        if key != campo:  # Evitar duplicados
            parts.append(f"{key}: {p.get(key)}")
    
    return ", ".join(parts)
```

## 🔍 Patrones de Diseño Utilizados

### 1. **Strategy Pattern** - Algoritmos de Ordenamiento
```python
ALGORITHMS = {
    'bubble': bubble_sort,
    'merge': merge_sort,
    'quick': quick_sort,
    # ... más algoritmos
}

# Uso
sort_func = ALGORITHMS[selected_algorithm]
result = sort_func(data, key=key_func, reverse=reverse)
```

### 2. **Observer Pattern** - Callbacks de Progreso
```python
def load_pokemon(limit, progress_callback=None):
    # Notificar progreso
    if progress_callback:
        progress_callback(f"Cargando {completed}/{total} Pokemon...")
```

### 3. **Template Method** - Estructura de Algoritmos
```python
def algorithm_template(items, key, reverse, **kwargs):
    # 1. Validar entrada
    if not items:
        return []
    
    # 2. Crear copia
    result = items.copy()
    
    # 3. Algoritmo específico (implementado por subclases)
    # ...
    
    # 4. Retornar resultado
    return result
```

### 4. **Factory Pattern** - Creación de Interfaces
```python
def create_gui(style='default'):
    if style == 'pokedex':
        return PokemonSorterGUI(root)  # GUI Pokédex
    else:
        return StandardGUI(root)       # GUI estándar
```

## 📊 Análisis de Complejidad

### Complejidad Temporal por Algoritmo

| Algoritmo | Mejor Caso | Caso Promedio | Peor Caso | Estable |
|-----------|------------|---------------|-----------|---------|
| Bubble | O(n) | O(n²) | O(n²) | ✅ |
| Selection | O(n²) | O(n²) | O(n²) | ❌ |
| Insertion | O(n) | O(n²) | O(n²) | ✅ |
| Merge | O(n log n) | O(n log n) | O(n log n) | ✅ |
| Quick | O(n log n) | O(n log n) | O(n²) | ❌ |
| Heap | O(n log n) | O(n log n) | O(n log n) | ❌ |
| Counting | O(n + k) | O(n + k) | O(n + k) | ✅ |
| Radix | O(d(n + k)) | O(d(n + k)) | O(d(n + k)) | ✅ |
| Bucket | O(n + k) | O(n + k) | O(n²) | ✅ |

### Complejidad Espacial

| Algoritmo | Espacio Auxiliar | In-Place |
|-----------|------------------|----------|
| Bubble | O(1) | ✅ |
| Selection | O(1) | ✅ |
| Insertion | O(1) | ✅ |
| Merge | O(n) | ❌ |
| Quick | O(log n) | ✅ |
| Heap | O(1) | ✅ |
| Counting | O(k) | ❌ |
| Radix | O(n + k) | ❌ |
| Bucket | O(n + k) | ❌ |

## 🧪 Estrategias de Testing

### 1. **Unit Testing** - Funciones Individuales
```python
def test_bubble_sort():
    data = [{'val': 3}, {'val': 1}, {'val': 2}]
    result = bubble_sort(data, key=lambda x: x['val'])
    expected = [{'val': 1}, {'val': 2}, {'val': 3}]
    assert result == expected
```

### 2. **Integration Testing** - Flujo Completo
```python
def test_cli_integration():
    cmd = "python app.py --api --limit 5 --campo name --algoritmo merge"
    result = subprocess.run(cmd, capture_output=True, text=True)
    assert result.returncode == 0
    assert "Ordenamiento completado" in result.stdout
```

### 3. **Performance Testing** - Benchmarks
```python
def test_algorithm_performance():
    data = generate_test_data(1000)
    
    start_time = time.time()
    bubble_sort(data, key=lambda x: x['value'])
    bubble_time = time.time() - start_time
    
    start_time = time.time()
    merge_sort(data, key=lambda x: x['value'])
    merge_time = time.time() - start_time
    
    assert merge_time < bubble_time  # Merge debe ser más rápido
```

## 🔧 Configuración y Deployment

### Dependencias Mínimas
```txt
requests==2.31.0  # Para HTTP requests a PokeAPI
# tkinter viene incluido con Python en Windows
```

### Variables de Entorno (Opcionales)
```bash
POKEMON_API_BASE_URL=https://pokeapi.co/api/v2
POKEMON_DEFAULT_LIMIT=150
POKEMON_MAX_CONCURRENT=10
```

### Configuración de Desarrollo
```python
# config.py
DEBUG = True
API_TIMEOUT = 10
MAX_RETRIES = 3
LOG_LEVEL = 'INFO'
```

Esta documentación técnica proporciona una visión profunda de la implementación, patrones utilizados y consideraciones de rendimiento del proyecto Pokemon Sorter. 🚀
