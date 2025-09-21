# Pokemon Sorter - Instrucciones de Uso

## Requisitos Previos

1. **Python 3.7 o superior** instalado en tu sistema
2. **Conexión a Internet** para obtener datos de la PokeAPI

## Instalación

### Paso 1: Navegar al directorio del proyecto
```bash
cd C:\Users\ASUS\ordenamiento\pokemon_sorter
```

### Paso 2: Instalar dependencias
```bash
pip install -r requirements.txt
```

## 💻 Uso de la Aplicación CLI (Línea de Comandos)

### Sintaxis básica:
```bash
python app.py --api --campo CAMPO --algoritmo ALGORITMO [opciones]
```

### Argumentos obligatorios:
- `--api`: Obtener datos de Pokemon desde PokeAPI
- `--campo`: Campo por el cual ordenar (ej: name, weight, height)
- `--algoritmo`: Algoritmo de ordenamiento a usar

### Argumentos opcionales:
- `--limit NUMERO`: Cantidad de Pokemon a obtener (por defecto: 150)
- `--reverse`: Ordenar en orden descendente
- `--buckets-count NUMERO`: Número de buckets para bucket sort (por defecto: 10)
- `--salida ARCHIVO`: Guardar resultados en archivo JSON

### 📊 Campos disponibles:
- `id`: ID del Pokemon
- `name`: Nombre del Pokemon
- `height`: Altura del Pokemon
- `weight`: Peso del Pokemon
- `base_experience`: Experiencia base
- `order`: Orden del Pokemon
- `type_primary`: Tipo primario

### 🔧 Algoritmos disponibles:
- `bubble`: Ordenamiento burbuja
- `selection`: Ordenamiento por selección
- `insertion`: Ordenamiento por inserción
- `merge`: Ordenamiento por mezcla
- `quick`: Ordenamiento rápido
- `heap`: Ordenamiento por montículo
- `counting`: Ordenamiento por conteo (solo enteros no negativos)
- `radix`: Ordenamiento radix (solo enteros)
- `bucket`: Ordenamiento por buckets (solo valores numéricos)

## 📝 Ejemplos de Uso CLI

### Ejemplo 1: Ordenar por nombre usando merge sort
```bash
python app.py --api --limit 50 --campo name --algoritmo merge
```

### Ejemplo 3: Usar counting sort con IDs
```bash
python app.py --api --limit 30 --campo id --algoritmo counting
```

### Ejemplo 4: Bucket sort con 15 buckets
```bash
python app.py --api --campo height --algoritmo bucket --buckets-count 15
```

### Ejemplo 5: Ordenar por experiencia base
```bash
python app.py --api --campo base_experience --algoritmo heap --salida experiencia.json
```

## 🖥️ Uso de la Aplicación GUI (Interfaz Gráfica)

### Ejecutar la interfaz gráfica:

**GUI Original:**
```bash
python gui.py
```

**GUI Pokédex (Recomendada - Diseño mejorado):**
```bash
python gui_pokedex.py
```



## Restricciones de Algoritmos de ordenamiento

### Counting Sort:
- **Solo funciona con**: Enteros no negativos
- **Campos válidos**: id, height, weight, base_experience, order
- **Error si usas**: name, type_primary

### Radix Sort:
- **Solo funciona con**: Enteros (positivos y negativos)
- **Campos válidos**: id, height, weight, base_experience, order
- **Error si usas**: name, type_primary

### Bucket Sort:
- **Solo funciona con**: Valores numéricos (enteros y decimales)
- **Campos válidos**: id, height, weight, base_experience, order
- **Error si usas**: name, type_primary


¡Disfruta explorando el mundo de Pokemon y los algoritmos de ordenamiento! 🚀
