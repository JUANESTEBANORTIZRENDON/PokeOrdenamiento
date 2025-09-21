#  Documentación Completa - Pokemon Sorter

##  Descripción General

Pokemon Sorter es un proyecto educativo que demuestra la implementación de 9 algoritmos de ordenamiento clásicos aplicados a datos de Pokémon obtenidos de la PokeAPI. El proyecto incluye interfaces CLI y GUI para facilitar el aprendizaje y comparación de algoritmos.

##  Estructura del Proyecto

```
pokemon_sorter/
├── 📱 app.py                    # Aplicación CLI
├── 🖥️ gui.py                   # GUI original con Tkinter
├── 🎨 gui_pokedex.py           # GUI estilo Pokédex (mejorada)
├── 📖 README.md                # Documentación básica
├── 📋 INSTRUCCIONES.md         # Guía de uso en español
├── 📚 DOCUMENTACION.md         # Esta documentación
├── 📦 requirements.txt         # Dependencias del proyecto
├── 🧪 test_basic.py           # Pruebas básicas
├── 🧪 demo_test.py            # Demo completo
├── 🧪 acceptance_test.py      # Pruebas de criterios
├── ⚡ test_fast_loading.py    # Pruebas de carga optimizada
├── algorithms/                 # Módulo de algoritmos
│   ├── __init__.py
│   ├── bubble.py              # Ordenamiento burbuja
│   ├── selection.py           # Ordenamiento por selección
│   ├── insertion.py           # Ordenamiento por inserción
│   ├── merge.py               # Ordenamiento por mezcla
│   ├── quick.py               # Ordenamiento rápido
│   ├── heap.py                # Ordenamiento por montículo
│   ├── counting.py            # Ordenamiento por conteo
│   ├── radix.py               # Ordenamiento radix
│   └── bucket.py              # Ordenamiento por buckets
└── core/                      # Módulo central
    ├── __init__.py
    ├── api_client.py          # Cliente para PokeAPI
    └── helpers.py             # Funciones auxiliares
```

## 🔧 Componentes Principales

### 1. 📱 Aplicación CLI (app.py)

**Propósito**: Interfaz de línea de comandos para uso programático y scripts.

**Características**:
- Argumentos con `argparse`
- Validación de restricciones de algoritmos
- Exportación a JSON
- Manejo de errores robusto

**Uso**:
```bash
python app.py --api --limit 50 --campo weight --algoritmo quick --salida resultado.json
```

### 2. 🖥️ GUI Original (gui.py)

**Propósito**: Interfaz gráfica básica con Tkinter.

**Características**:
- Controles para todos los parámetros
- Carga en hilos separados
- Área de log con scroll
- Botón de guardado

### 3. 🎨 GUI Pokédex (gui_pokedex.py)

**Propósito**: Interfaz mejorada con diseño estilo Pokédex.

**Mejoras**:
- Colores rojos y blancos temáticos
- Carga 5-10x más rápida (concurrente)
- Barra de progreso visual
- Campo buckets dinámico
- Sin botón guardar (solo visualización)
- Formato de salida optimizado

## ⚙️ Algoritmos de Ordenamiento

### 📊 Clasificación por Complejidad

#### **O(n²) - Algoritmos Cuadráticos**
1. **Bubble Sort** (`bubble.py`)
   - Intercambia elementos adyacentes
   - Optimización: para si no hay intercambios
   - Mejor para: Datasets muy pequeños

2. **Selection Sort** (`selection.py`)
   - Encuentra el mínimo y lo coloca al inicio
   - Siempre hace n² comparaciones
   - Mejor para: Entender el concepto básico

3. **Insertion Sort** (`insertion.py`)
   - Inserta cada elemento en su posición correcta
   - Eficiente para listas casi ordenadas
   - Mejor para: Listas pequeñas o parcialmente ordenadas

#### **O(n log n) - Algoritmos Eficientes**
4. **Merge Sort** (`merge.py`)
   - Divide y vencerás, siempre O(n log n)
   - Estable (mantiene orden relativo)
   - Mejor para: Cuando necesitas estabilidad

5. **Quick Sort** (`quick.py`)
   - Partición con pivot, promedio O(n log n)
   - In-place, pero no estable
   - Mejor para: Uso general, datasets grandes

6. **Heap Sort** (`heap.py`)
   - Usa estructura de heap (montículo)
   - Garantiza O(n log n), in-place
   - Mejor para: Cuando el espacio es limitado

#### **O(n + k) - Algoritmos Lineales**
7. **Counting Sort** (`counting.py`)
   - **Restricción**: Solo enteros no negativos
   - Cuenta ocurrencias de cada valor
   - Mejor para: Enteros en rango pequeño

8. **Radix Sort** (`radix.py`)
   - **Restricción**: Solo enteros
   - Ordena dígito por dígito
   - Mejor para: Enteros de múltiples dígitos

9. **Bucket Sort** (`bucket.py`)
   - **Restricción**: Solo valores numéricos
   - Distribuye en buckets, ordena cada uno
   - Mejor para: Datos uniformemente distribuidos

## 🌐 Módulo Core

### 📡 API Client (api_client.py)

**Funciones principales**:

```python
def fetch_pokemon_list(limit, offset)
# Obtiene lista básica de Pokémon

def fetch_pokemon_detail(url)
# Obtiene detalles completos de un Pokémon

def load_pokemon(limit, progress_callback=None)
# Carga completa con optimización concurrente
```

**Optimizaciones**:
- Requests concurrentes (hasta 10 simultáneos)
- Rate limiting respetuoso (20ms entre envíos)
- Manejo de errores resiliente
- Callbacks de progreso para GUI

**Normalización de datos**:
```python
{
    'id': int,                    # ID único del Pokémon
    'name': str,                  # Nombre del Pokémon
    'height': int,                # Altura en decímetros
    'weight': int,                # Peso en hectogramos
    'base_experience': int,       # Experiencia base
    'order': int,                 # Orden en la Pokédex
    'type_primary': str          # Tipo primario
}
```

### 🛠️ Helpers (helpers.py)

**Funciones de utilidad**:

```python
def detect_fields(items)
# Detecta campos disponibles en los datos

def to_comparable(value)
# Convierte valores a formato comparable

def is_all_int_nonneg(items, key)
# Valida enteros no negativos (counting sort)

def is_all_int(items, key)
# Valida enteros (radix sort)

def is_all_numeric(items, key)
# Valida valores numéricos (bucket sort)
```

## 🔍 Validación de Restricciones

### Sistema de Validación Automática

El proyecto incluye validación automática de restricciones de algoritmos:

```python
# Ejemplo de validación
if algorithm == 'counting':
    if not is_all_int_nonneg(data, key_func):
        raise ValueError("Counting sort requiere enteros no negativos")
```

### Campos y Compatibilidad

| Campo | Tipo | Counting | Radix | Bucket | Otros |
|-------|------|----------|-------|--------|-------|
| id | int+ | ✅ | ✅ | ✅ | ✅ |
| name | str | ❌ | ❌ | ❌ | ✅ |
| height | int+ | ✅ | ✅ | ✅ | ✅ |
| weight | int+ | ✅ | ✅ | ✅ | ✅ |
| base_experience | int+ | ✅ | ✅ | ✅ | ✅ |
| order | int+ | ✅ | ✅ | ✅ | ✅ |
| type_primary | str | ❌ | ❌ | ❌ | ✅ |

## 🧪 Sistema de Pruebas

### 1. test_basic.py
- Pruebas de importación
- Validación de algoritmos básicos
- Verificación de funciones auxiliares

### 2. demo_test.py
- Demo completo con datos de muestra
- Prueba todos los algoritmos
- Validación de restricciones
- Exportación JSON

### 3. acceptance_test.py
- Verifica criterios de aceptación específicos
- Pruebas de comandos CLI reales
- Validación de campos y algoritmos

### 4. test_fast_loading.py
- Pruebas de rendimiento de carga
- Comparación de velocidades
- Validación de carga concurrente

## 📈 Rendimiento y Optimizaciones

### Carga de API Optimizada
- **Antes**: Secuencial, ~150 segundos para 150 Pokémon
- **Después**: Concurrente, ~20-30 segundos para 150 Pokémon
- **Mejora**: 5-7x más rápido

### Algoritmos por Rendimiento
```
Datasets pequeños (< 50):
  - insertion, bubble, selection: Aceptables
  - merge, quick, heap: Overkill pero rápidos

Datasets medianos (50-200):
  - merge, quick, heap: Recomendados
  - counting, radix, bucket: Muy rápidos (si aplican)

Datasets grandes (> 200):
  - quick, merge: Mejores opciones generales
  - heap: Si memoria es limitada
  - counting/radix/bucket: Óptimos para casos específicos
```

## 🎨 Diseño de Interfaces

### GUI Pokédex - Características Visuales

**Paleta de colores**:
```python
POKEDEX_RED = "#DC143C"        # Rojo principal
POKEDEX_WHITE = "#FFFFFF"      # Fondo blanco
POKEDEX_LIGHT_GRAY = "#F5F5F5" # Campos de entrada
POKEDEX_DARK_GRAY = "#2F2F2F"  # Texto
POKEDEX_BLUE = "#4169E1"       # Botón ordenar
POKEDEX_GREEN = "#32CD32"      # Botón cargar
```

**Elementos dinámicos**:
- Campo buckets aparece/desaparece según algoritmo
- Barra de progreso durante carga
- Status bar con estado actual
- Log con timestamps y emojis

## 🚀 Guía de Uso Rápido

### Para Desarrolladores
```bash
# Clonar y configurar
cd pokemon_sorter
pip install -r requirements.txt

# Pruebas rápidas
python test_basic.py
python demo_test.py

# Uso CLI
python app.py --api --campo name --algoritmo merge

# Uso GUI
python gui_pokedex.py
```

### Para Estudiantes
1. **Empezar con GUI**: `python gui_pokedex.py`
2. **Probar algoritmos simples**: bubble, selection, insertion
3. **Comparar con eficientes**: merge, quick, heap
4. **Experimentar con especializados**: counting, radix, bucket
5. **Analizar resultados**: Observar diferencias en velocidad y comportamiento

## 🔧 Extensibilidad

### Agregar Nuevos Algoritmos
1. Crear archivo en `algorithms/`
2. Implementar función con signatura estándar:
   ```python
   def nuevo_sort(items, key=lambda x: x, reverse=False, **kwargs):
       # Implementación
       return sorted_items
   ```
3. Agregar a `algorithms/__init__.py`
4. Actualizar `ALGORITHMS` en aplicaciones

### Agregar Nuevos Campos
1. Modificar normalización en `api_client.py`
2. Actualizar validaciones si es necesario
3. Los campos aparecerán automáticamente en las interfaces

## 📝 Notas de Implementación

### Decisiones de Diseño
- **Inmutabilidad**: Los algoritmos no modifican la lista original
- **Flexibilidad**: Función `key` permite ordenar por cualquier campo
- **Robustez**: Validación exhaustiva de entrada y restricciones
- **Usabilidad**: Interfaces intuitivas con retroalimentación clara

### Limitaciones Conocidas
- Límite de 200 Pokémon por restricciones de PokeAPI
- Algoritmos lineales requieren tipos de datos específicos
- GUI puede ser lenta con datasets muy grandes (> 500 elementos en log)

## 🎓 Valor Educativo

Este proyecto es ideal para:
- **Aprender algoritmos de ordenamiento**
- **Comparar complejidades temporales**
- **Entender restricciones de algoritmos**
- **Practicar programación con APIs**
- **Desarrollar interfaces de usuario**
- **Implementar pruebas y validación**

¡Explora, experimenta y aprende! 🚀
