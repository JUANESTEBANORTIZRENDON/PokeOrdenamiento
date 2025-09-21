"""
Aplicación GUI para Pokemon Sorter usando Tkinter con diseño estilo Pokédx.
Características: esquema de colores rojo y blanco y carga optimizada de API.
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import json
import threading
from typing import Dict, Any, List, Optional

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

# Esquema de colores Pokédx
POKEDEX_RED = "#DC143C"
POKEDEX_DARK_RED = "#B22222"
POKEDEX_WHITE = "#FFFFFF"
POKEDEX_LIGHT_GRAY = "#F5F5F5"
POKEDEX_DARK_GRAY = "#2F2F2F"
POKEDEX_BLUE = "#4169E1"
POKEDEX_GREEN = "#32CD32"
POKEDEX_YELLOW = "#FFD700"


class PokemonSorterGUI:
    """Clase principal de aplicación GUI para Pokemon Sorter con diseño Pokédx."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("🔴 Pokédex Sorter")
        self.root.geometry("900x700")
        self.root.configure(bg=POKEDEX_RED)
        
        # Almacenamiento de datos
        self.pokemon_data: List[Dict[str, Any]] = []
        self.sorted_data: List[Dict[str, Any]] = []
        self.available_fields: List[str] = []
        self.is_loading = False
        
        # Configurar estilo
        self.setup_styles()
        
        # Crear elementos GUI
        self.create_widgets()
        
        # Configurar pesos de grid para redimensionamiento
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
    
    def setup_styles(self):
        """Configura estilos ttk para tema Pokédx."""
        style = ttk.Style()
        
        # Configurar estilo de marco principal
        style.configure('Pokedex.TFrame', 
                       background=POKEDEX_WHITE,
                       relief='raised',
                       borderwidth=3)
        
        # Configurar estilos de etiquetas
        style.configure('Title.TLabel',
                       background=POKEDEX_RED,
                       foreground=POKEDEX_WHITE,
                       font=('Arial', 16, 'bold'))
        
        style.configure('Pokedex.TLabel',
                       background=POKEDEX_WHITE,
                       foreground=POKEDEX_DARK_GRAY,
                       font=('Arial', 10, 'bold'))
        
        # Configurar estilos de botones
        style.configure('Load.TButton',
                       background=POKEDEX_GREEN,
                       foreground=POKEDEX_WHITE,
                       font=('Arial', 10, 'bold'),
                       padding=(10, 5))
        
        style.configure('Sort.TButton',
                       background=POKEDEX_BLUE,
                       foreground=POKEDEX_WHITE,
                       font=('Arial', 10, 'bold'),
                       padding=(10, 5))
        
        style.configure('Save.TButton',
                       background=POKEDEX_YELLOW,
                       foreground=POKEDEX_DARK_GRAY,
                       font=('Arial', 10, 'bold'),
                       padding=(10, 5))
        
        # Configurar estilos de entrada y combobox
        style.configure('Pokedex.TEntry',
                       fieldbackground=POKEDEX_LIGHT_GRAY,
                       borderwidth=2,
                       relief='solid')
        
        style.configure('Pokedex.TCombobox',
                       fieldbackground=POKEDEX_LIGHT_GRAY,
                       borderwidth=2,
                       relief='solid')
    
    def create_widgets(self):
        """Crea y organiza widgets GUI con estilo Pokédx."""
        # Title frame
        title_frame = tk.Frame(self.root, bg=POKEDEX_RED, height=60)
        title_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=10, pady=(10, 0))
        title_frame.columnconfigure(0, weight=1)
        title_frame.grid_propagate(False)
        
        title_label = tk.Label(title_frame, 
                              text="🔴 POKÉDEX SORTER 🔴",
                              bg=POKEDEX_RED,
                              fg=POKEDEX_WHITE,
                              font=('Arial', 18, 'bold'))
        title_label.grid(row=0, column=0, pady=15)
        
        # Marco contenedor principal
        main_container = ttk.Frame(self.root, style='Pokedex.TFrame')
        main_container.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=10, pady=10)
        main_container.columnconfigure(1, weight=1)
        main_container.rowconfigure(8, weight=1)
        
        # Marco de panel de control
        control_frame = tk.Frame(main_container, bg=POKEDEX_WHITE, relief='groove', bd=2)
        control_frame.grid(row=0, column=0, columnspan=3, sticky=(tk.W, tk.E), padx=10, pady=10)
        control_frame.columnconfigure(1, weight=1)
        
        # Entrada de límite con estilo Pokédx
        limit_label = tk.Label(control_frame, text="📊 Límite:", 
                              bg=POKEDEX_WHITE, fg=POKEDEX_DARK_GRAY, 
                              font=('Arial', 10, 'bold'))
        limit_label.grid(row=0, column=0, sticky=tk.W, padx=10, pady=10)
        
        self.limit_var = tk.StringVar(value="50")  # Reduced default for faster loading
        self.limit_entry = tk.Entry(control_frame, textvariable=self.limit_var, 
                                   width=10, bg=POKEDEX_LIGHT_GRAY, 
                                   font=('Arial', 10), relief='solid', bd=2)
        self.limit_entry.grid(row=0, column=1, sticky=tk.W, padx=(5, 10), pady=10)
        
        # Botón de carga con indicador de progreso
        self.load_button = tk.Button(control_frame, text="⚡ CARGAR POKÉMON", 
                                    command=self.load_pokemon_data,
                                    bg=POKEDEX_GREEN, fg=POKEDEX_WHITE,
                                    font=('Arial', 10, 'bold'),
                                    relief='raised', bd=3,
                                    activebackground=POKEDEX_DARK_RED,
                                    activeforeground=POKEDEX_WHITE)
        self.load_button.grid(row=0, column=2, padx=10, pady=10)
        
        # Barra de progreso
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(control_frame, 
                                          variable=self.progress_var,
                                          maximum=100,
                                          length=200)
        self.progress_bar.grid(row=0, column=3, padx=10, pady=10)
        self.progress_bar.grid_remove()        # Oculta inicialmente
        
        # Marco de controles de ordenamiento
        sort_frame = tk.Frame(main_container, bg=POKEDEX_WHITE, relief='groove', bd=2)
        sort_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), padx=10, pady=5)
        sort_frame.columnconfigure(1, weight=1)
        
        # Selección de Campo
        campo_label = tk.Label(sort_frame, text="🎯 Campo:", 
                              bg=POKEDEX_WHITE, fg=POKEDEX_DARK_GRAY,
                              font=('Arial', 10, 'bold'))
        campo_label.grid(row=0, column=0, sticky=tk.W, padx=10, pady=5)
        
        self.campo_var = tk.StringVar()
        self.campo_combo = ttk.Combobox(sort_frame, textvariable=self.campo_var, 
                                       state="readonly", style='Pokedex.TCombobox')
        self.campo_combo.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(5, 10), pady=5)
        
        # Selección de Algoritmo
        algoritmo_label = tk.Label(sort_frame, text="⚙️ Algoritmo:", 
                                  bg=POKEDEX_WHITE, fg=POKEDEX_DARK_GRAY,
                                  font=('Arial', 10, 'bold'))
        algoritmo_label.grid(row=1, column=0, sticky=tk.W, padx=10, pady=5)
        
        self.algoritmo_var = tk.StringVar()
        self.algoritmo_combo = ttk.Combobox(sort_frame, textvariable=self.algoritmo_var, 
                                          values=list(ALGORITHMS.keys()), 
                                          state="readonly", style='Pokedex.TCombobox')
        self.algoritmo_combo.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(5, 10), pady=5)
        
        # Vincular evento para mostrar/ocultar campo buckets
        self.algoritmo_combo.bind('<<ComboboxSelected>>', self.on_algorithm_changed)
        
        # Orden y Buckets en la misma fila
        orden_label = tk.Label(sort_frame, text="📈 Orden:", 
                              bg=POKEDEX_WHITE, fg=POKEDEX_DARK_GRAY,
                              font=('Arial', 10, 'bold'))
        orden_label.grid(row=2, column=0, sticky=tk.W, padx=10, pady=5)
        
        self.orden_var = tk.StringVar(value="asc")
        self.orden_combo = ttk.Combobox(sort_frame, textvariable=self.orden_var, 
                                       values=["asc", "desc"], state="readonly",
                                       style='Pokedex.TCombobox', width=8)
        self.orden_combo.grid(row=2, column=1, sticky=tk.W, padx=(5, 20), pady=5)
        
        # Entrada de buckets (inicialmente oculta)
        self.buckets_label = tk.Label(sort_frame, text="🪣 Buckets:", 
                                     bg=POKEDEX_WHITE, fg=POKEDEX_DARK_GRAY,
                                     font=('Arial', 10, 'bold'))
        
        self.buckets_var = tk.StringVar(value="10")
        self.buckets_entry = tk.Entry(sort_frame, textvariable=self.buckets_var, 
                                     width=8, bg=POKEDEX_LIGHT_GRAY,
                                     font=('Arial', 10), relief='solid', bd=2)
        
        # Inicialmente ocultar controles de buckets
        self.hide_buckets_controls()
        
        # Marco de botones de acción
        buttons_frame = tk.Frame(main_container, bg=POKEDEX_WHITE)
        buttons_frame.grid(row=2, column=0, columnspan=3, pady=15)
        
        self.sort_button = tk.Button(buttons_frame, text="🚀 ORDENAR", 
                                    command=self.sort_pokemon_data,
                                    bg=POKEDEX_BLUE, fg=POKEDEX_WHITE,
                                    font=('Arial', 12, 'bold'),
                                    relief='raised', bd=3,
                                    activebackground=POKEDEX_DARK_RED,
                                    activeforeground=POKEDEX_WHITE,
                                    width=16)
        self.sort_button.grid(row=0, column=0, padx=10)
        
        # Marco de estado
        status_frame = tk.Frame(main_container, bg=POKEDEX_RED, relief='groove', bd=2)
        status_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), padx=10, pady=5)
        status_frame.columnconfigure(0, weight=1)
        
        self.status_label = tk.Label(status_frame, 
                                    text="🔴 Listo para cargar Pokémon",
                                    bg=POKEDEX_RED, fg=POKEDEX_WHITE,
                                    font=('Arial', 10, 'bold'))
        self.status_label.grid(row=0, column=0, pady=5)
        
        # Área de registro con estilo Pokédx
        log_label = tk.Label(main_container, text="📋 REGISTRO DE ACTIVIDAD:", 
                            bg=POKEDEX_WHITE, fg=POKEDEX_DARK_GRAY,
                            font=('Arial', 12, 'bold'))
        log_label.grid(row=4, column=0, columnspan=3, sticky=tk.W, padx=10, pady=(10, 5))
        
        log_frame = tk.Frame(main_container, bg=POKEDEX_WHITE, relief='groove', bd=2)
        log_frame.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), padx=10, pady=5)
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=15, width=80,
                                                 bg=POKEDEX_LIGHT_GRAY,
                                                 fg=POKEDEX_DARK_GRAY,
                                                 font=('Consolas', 9),
                                                 relief='flat',
                                                 wrap=tk.WORD)
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5, pady=5)
        
        self.log("🔴 Pokédex Sorter iniciado. ¡Haz clic en 'CARGAR POKÉMON' para comenzar!")
        self.log("💡 Consejo: Usa límites pequeños (20-50) para cargas más rápidas")

    def _format_entry(self, p: dict, campo: str) -> str:
        """Return a nicely formatted line placing the selected field first,
        then name and id, followed by the remaining fields.
        """
        # Selected field first
        campo_val = p.get(campo, 'N/A')
        parts = [f"{campo}: {campo_val}"]

        # Prioritize name and id next
        parts.append(f"name: {p.get('name', 'Unknown')}")
        parts.append(f"id: {p.get('id', 'N/A')}")

        # Add the rest in a consistent order, skipping duplicates
        rest_fields_order = [
            'height', 'weight', 'base_experience', 'order', 'type_primary'
        ]
        for key in rest_fields_order:
            if key != campo:  # avoid repeating campo
                parts.append(f"{key}: {p.get(key)}")

        return ", ".join(parts)
    
    def on_algorithm_changed(self, event=None):
        """Handle algorithm selection change to show/hide buckets field."""
        selected_algorithm = self.algoritmo_var.get()
        
        if selected_algorithm == 'bucket':
            self.show_buckets_controls()
        else:
            self.hide_buckets_controls()
    
    def show_buckets_controls(self):
        """Show the buckets label and entry."""
        self.buckets_label.grid(row=2, column=2, sticky=tk.W, padx=10, pady=5)
        self.buckets_entry.grid(row=2, column=3, sticky=tk.W, padx=(5, 10), pady=5)
    
    def hide_buckets_controls(self):
        """Hide the buckets label and entry."""
        self.buckets_label.grid_remove()
        self.buckets_entry.grid_remove()
    
    def show_pokedex_error(self, title: str, message: str):
        """Show error dialog with Pokédx styling."""
        # Create custom dialog window
        dialog = tk.Toplevel(self.root)
        dialog.title("🔴 Pokédx Error")
        dialog.geometry("450x300")
        dialog.configure(bg=POKEDEX_RED)
        dialog.resizable(False, False)
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center the dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (450 // 2)
        y = (dialog.winfo_screenheight() // 2) - (300 // 2)
        dialog.geometry(f"450x300+{x}+{y}")
        
        # Title frame
        title_frame = tk.Frame(dialog, bg=POKEDEX_RED, height=60)
        title_frame.pack(fill=tk.X, padx=10, pady=(10, 0))
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(title_frame, text=title, 
                              bg=POKEDEX_RED, fg=POKEDEX_WHITE,
                              font=('Arial', 14, 'bold'))
        title_label.pack(expand=True)
        
        # Message frame
        msg_frame = tk.Frame(dialog, bg=POKEDEX_WHITE, relief='raised', bd=3)
        msg_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        msg_label = tk.Label(msg_frame, text=message,
                            bg=POKEDEX_WHITE, fg=POKEDEX_DARK_GRAY,
                            font=('Arial', 10), justify=tk.LEFT,
                            wraplength=400)
        msg_label.pack(expand=True, padx=20, pady=20)
        
        # Button frame
        btn_frame = tk.Frame(dialog, bg=POKEDEX_RED)
        btn_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        ok_button = tk.Button(btn_frame, text="🔴 ENTENDIDO",
                             command=dialog.destroy,
                             bg=POKEDEX_WHITE, fg=POKEDEX_DARK_GRAY,
                             font=('Arial', 10, 'bold'),
                             relief='raised', bd=2,
                             activebackground=POKEDEX_LIGHT_GRAY)
        ok_button.pack(pady=10)
        
        # Focus and bind Enter key
        ok_button.focus_set()
        dialog.bind('<Return>', lambda e: dialog.destroy())
        dialog.bind('<Escape>', lambda e: dialog.destroy())
    
    def show_pokedex_warning(self, title: str, message: str):
        """Show warning dialog with Pokédx styling."""
        # Create custom dialog window
        dialog = tk.Toplevel(self.root)
        dialog.title("🔴 Pokédx Advertencia")
        dialog.geometry("400x250")
        dialog.configure(bg=POKEDEX_YELLOW)
        dialog.resizable(False, False)
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center the dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (400 // 2)
        y = (dialog.winfo_screenheight() // 2) - (250 // 2)
        dialog.geometry(f"400x250+{x}+{y}")
        
        # Title frame
        title_frame = tk.Frame(dialog, bg=POKEDEX_YELLOW, height=50)
        title_frame.pack(fill=tk.X, padx=10, pady=(10, 0))
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(title_frame, text=title, 
                              bg=POKEDEX_YELLOW, fg=POKEDEX_DARK_GRAY,
                              font=('Arial', 12, 'bold'))
        title_label.pack(expand=True)
        
        # Message frame
        msg_frame = tk.Frame(dialog, bg=POKEDEX_WHITE, relief='raised', bd=3)
        msg_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        msg_label = tk.Label(msg_frame, text=message,
                            bg=POKEDEX_WHITE, fg=POKEDEX_DARK_GRAY,
                            font=('Arial', 10), justify=tk.LEFT,
                            wraplength=350)
        msg_label.pack(expand=True, padx=15, pady=15)
        
        # Button frame
        btn_frame = tk.Frame(dialog, bg=POKEDEX_YELLOW)
        btn_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        ok_button = tk.Button(btn_frame, text="🔴 OK",
                             command=dialog.destroy,
                             bg=POKEDEX_WHITE, fg=POKEDEX_DARK_GRAY,
                             font=('Arial', 10, 'bold'),
                             relief='raised', bd=2,
                             activebackground=POKEDEX_LIGHT_GRAY)
        ok_button.pack(pady=8)
        
        # Focus and bind keys
        ok_button.focus_set()
        dialog.bind('<Return>', lambda e: dialog.destroy())
        dialog.bind('<Escape>', lambda e: dialog.destroy())
    
    def log(self, message: str):
        """Add a message to the log area with timestamp."""
        import datetime
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        formatted_message = f"[{timestamp}] {message}\n"
        
        self.log_text.insert(tk.END, formatted_message)
        self.log_text.see(tk.END)
        self.root.update_idletasks()
    
    def update_status(self, message: str):
        """Update the status bar."""
        self.status_label.config(text=f"🔴 {message}")
        self.root.update_idletasks()
    
    def progress_callback(self, message: str):
        """Callback for progress updates from API loading."""
        self.log(message)
        self.update_status(message)
        
        # Update progress bar if it's a progress message
        if "Progreso:" in message and "/" in message:
            try:
                # Extract progress from message like "Progreso: 15/50 Pokemon cargados"
                progress_part = message.split("Progreso:")[1].strip()
                current, total = progress_part.split("/")[0], progress_part.split("/")[1].split()[0]
                percentage = (int(current) / int(total)) * 100
                self.progress_var.set(percentage)
            except:
                pass
    
    def validate_algorithm_constraints(self, field: str, algorithm: str) -> bool:
        """Validate algorithm constraints with user-friendly messages."""
        if not self.pokemon_data:
            return True
        
        key_func = lambda x: x.get(field, 0)
        
        try:
            if algorithm == 'counting':
                if not is_all_int_nonneg(self.pokemon_data, key_func):
                    self.show_pokedex_error("🔴 ERROR DE ALGORITMO", 
                                           f"⚠️ Counting Sort requiere enteros no negativos\n\n"
                                           f"🎯 Campo seleccionado: '{field}'\n"
                                           f"❌ Este campo contiene otros tipos de valores\n\n"
                                           f"💡 Campos compatibles:\n"
                                           f"   • id, height, weight, base_experience, order")
                    return False
            
            elif algorithm == 'radix':
                if not is_all_int(self.pokemon_data, key_func):
                    self.show_pokedex_error("🔴 ERROR DE ALGORITMO", 
                                           f"⚠️ Radix Sort requiere valores enteros\n\n"
                                           f"🎯 Campo seleccionado: '{field}'\n"
                                           f"❌ Este campo contiene valores no enteros\n\n"
                                           f"💡 Campos compatibles:\n"
                                           f"   • id, height, weight, base_experience, order")
                    return False
            
            elif algorithm == 'bucket':
                if not is_all_numeric(self.pokemon_data, key_func):
                    self.show_pokedex_error("🔴 ERROR DE ALGORITMO", 
                                           f"⚠️ Bucket Sort requiere valores numéricos\n\n"
                                           f"🎯 Campo seleccionado: '{field}'\n"
                                           f"❌ Este campo contiene valores no numéricos\n\n"
                                           f"💡 Campos compatibles:\n"
                                           f"   • id, height, weight, base_experience, order")
                    return False
            
            return True
            
        except Exception as e:
            self.show_pokedex_error("🔴 ERROR DE VALIDACIÓN", f"⚠️ Error interno validando algoritmo\n\n🔧 Detalles técnicos:\n{e}")
            return False
    
    def load_pokemon_data(self):
        """Load Pokemon data with improved UI feedback."""
        if self.is_loading:
            self.show_pokedex_warning("🔴 CARGA EN PROGRESO", "⏳ Ya hay una carga de Pokémon en progreso\n\n🕐 Por favor espera a que termine la carga actual")
            return
        
        try:
            limit = int(self.limit_var.get())
            if limit <= 0 or limit > 200:
                self.show_pokedex_error("🔴 LÍMITE INVÁLIDO", f"⚠️ Límite fuera de rango: {limit}\n\n📊 Rango permitido: 1 - 200 Pokémon\n\n💡 Recomendación: Usa 20-50 para cargas rápidas")
                return
        except ValueError:
            self.show_pokedex_error("🔴 LÍMITE INVÁLIDO", f"⚠️ Valor no numérico: '{self.limit_var.get()}'\n\n🔢 Ingresa un número entero\n\n💡 Ejemplo: 50")
            return
        
        # Update UI for loading state
        self.is_loading = True
        self.load_button.config(state="disabled", text="⏳ CARGANDO...")
        self.progress_bar.grid()
        self.progress_var.set(0)
        self.update_status("Iniciando carga de Pokémon...")
        
        # Clear previous data
        self.pokemon_data = []
        self.sorted_data = []
        self.campo_combo['values'] = []
        self.campo_combo.set('')
        
        def load_thread():
            try:
                # Use the optimized load_pokemon function with progress callback
                self.pokemon_data = load_pokemon(limit, progress_callback=self.progress_callback)
                
                # Update GUI in main thread
                self.root.after(0, self.on_data_loaded)
                
            except Exception as e:
                error_msg = f"Error cargando datos de Pokémon: {e}"
                self.root.after(0, lambda: self.on_load_error(error_msg))
        
        threading.Thread(target=load_thread, daemon=True).start()
    
    def on_data_loaded(self):
        """Handle successful data loading."""
        self.is_loading = False
        self.load_button.config(state="normal", text="⚡ CARGAR POKÉMON")
        self.progress_bar.grid_remove()
        
        if not self.pokemon_data:
            self.log("❌ No se pudieron cargar datos de Pokémon")
            self.update_status("Error: No hay datos")
            return
        
        # Detect available fields
        self.available_fields = detect_fields(self.pokemon_data)
        
        # Update campo combobox
        self.campo_combo['values'] = self.available_fields
        if self.available_fields:
            self.campo_combo.set(self.available_fields[0])
        
        success_msg = f"✅ ¡Éxito! Cargados {len(self.pokemon_data)} Pokémon"
        self.log(success_msg)
        self.log(f"📊 Campos disponibles: {', '.join(self.available_fields)}")
        self.update_status(f"Listos {len(self.pokemon_data)} Pokémon para ordenar")
        
        # Mostrar todos los datos cargados (sin ordenar)
        self.log("🔎 Lista cargada (sin ordenar):")
        for i, p in enumerate(self.pokemon_data, start=1):
            self.log(
                f"   {i}. id: {p.get('id')}, name: {p.get('name')}, height: {p.get('height')}, "
                f"weight: {p.get('weight')}, base_experience: {p.get('base_experience')}, "
                f"order: {p.get('order')}, type_primary: {p.get('type_primary')}"
            )
    
    def on_load_error(self, error_msg: str):
        """Handle data loading error."""
        self.is_loading = False
        self.load_button.config(state="normal", text="⚡ CARGAR POKÉMON")
        self.progress_bar.grid_remove()
        self.log(f"❌ {error_msg}")
        self.update_status("Error en la carga")
        self.show_pokedex_error("🔴 ERROR DE CONEXIÓN", f"⚠️ No se pudo conectar con la PokéAPI\n\n🌐 Posibles causas:\n• Sin conexión a internet\n• Servidor de PokeAPI no disponible\n• Timeout de conexión\n\n🔧 Detalles técnicos:\n{error_msg}")
    
    def sort_pokemon_data(self):
        """Sort Pokemon data with enhanced UI feedback."""
        if not self.pokemon_data:
            self.show_pokedex_warning("🔴 SIN DATOS", "⚠️ No hay Pokémon cargados\n\n📥 Primero debes cargar datos de la PokéAPI\n\n🚀 Haz clic en 'CARGAR POKÉMON'")
            return
        
        campo = self.campo_var.get()
        algoritmo = self.algoritmo_var.get()
        orden = self.orden_var.get()
        
        if not campo:
            self.show_pokedex_warning("🔴 CAMPO REQUERIDO", "⚠️ No has seleccionado un campo\n\n🎯 Selecciona el campo por el cual ordenar\n\n📊 Campos disponibles: name, id, weight, etc.")
            return
        
        if not algoritmo:
            self.show_pokedex_warning("🔴 ALGORITMO REQUERIDO", "⚠️ No has seleccionado un algoritmo\n\n⚙️ Elige un algoritmo de ordenamiento\n\n💡 Recomendados: merge, quick, heap")
            return
        
        # Validate algorithm constraints
        if not self.validate_algorithm_constraints(campo, algoritmo):
            return
        
        try:
            buckets_count = int(self.buckets_var.get()) if algoritmo == 'bucket' else 10
            if buckets_count <= 0:
                self.show_pokedex_error("🔴 BUCKETS INVÁLIDO", f"⚠️ Número de buckets inválido: {buckets_count}\n\n🪣 Debe ser un número positivo\n\n💡 Recomendado: 5-20 buckets")
                return
        except ValueError:
            self.show_pokedex_error("🔴 BUCKETS INVÁLIDO", f"⚠️ Valor no numérico: '{self.buckets_var.get()}'\n\n🔢 Ingresa un número entero positivo\n\n💡 Ejemplo: 10")
            return
        
        # Update UI for sorting
        self.sort_button.config(state="disabled", text="⏳ ORDENANDO...")
        self.update_status("Ejecutando algoritmo de ordenamiento...")
        
        def sort_thread():
            try:
                # Get the sorting algorithm
                sort_func = ALGORITHMS[algoritmo]
                key_func = lambda x: x.get(campo, 0)
                reverse = (orden == "desc")
                
                # Prepare algorithm arguments
                sort_kwargs = {}
                if algoritmo == 'bucket':
                    sort_kwargs['buckets_count'] = buckets_count
                
                # Sort the data
                self.sorted_data = sort_func(
                    self.pokemon_data,
                    key=key_func,
                    reverse=reverse,
                    **sort_kwargs
                )
                
                # Update GUI in main thread
                self.root.after(0, self.on_sort_completed, campo, algoritmo, orden)
                
            except Exception as e:
                error_msg = f"Error durante el ordenamiento: {e}"
                self.root.after(0, lambda: self.on_sort_error(error_msg))
        
        threading.Thread(target=sort_thread, daemon=True).start()
    
    def on_sort_completed(self, campo, algoritmo, orden):
        """Handle successful sorting completion."""
        self.sort_button.config(state="normal", text="🚀 ORDENAR")
        
        order_str = "descendente" if orden == "desc" else "ascendente"
        self.log(f"✅ ¡Ordenamiento completado exitosamente!")
        self.log(f"📊 Items: {len(self.sorted_data)}")
        self.log(f"🎯 Campo: {campo}")
        self.log(f"⚙️ Algoritmo: {algoritmo}")
        self.log(f"📈 Orden: {order_str}")
        
        # Mostrar todos los resultados ordenados (todos los elementos)
        self.log("🔍 Resultados ordenados (todos los elementos):")
        for i, p in enumerate(self.sorted_data, start=1):
            self.log(f"   {i}. {self._format_entry(p, campo)}")
        
        self.update_status(f"Ordenamiento completado - {len(self.sorted_data)} Pokémon")
    
    def on_sort_error(self, error_msg):
        """Handle sorting error."""
        self.sort_button.config(state="normal", text="🚀 ORDENAR")
        self.log(f"❌ {error_msg}")
        self.update_status("Error en el ordenamiento")
        self.show_pokedex_error("🔴 ERROR DE ORDENAMIENTO", f"⚠️ Fallo durante el ordenamiento\n\n🔧 Detalles técnicos:\n{error_msg}\n\n💡 Intenta con otro algoritmo o campo")
    
    # Nota: Se ha removido el botón y función de guardar para esta variante de la GUI.


def main():
    """Main function to run the Pokédex-style GUI application."""
    root = tk.Tk()
    app = PokemonSorterGUI(root)
    
    try:
        root.mainloop()
    except KeyboardInterrupt:
        print("Application closed by user")


if __name__ == '__main__':
    main()
