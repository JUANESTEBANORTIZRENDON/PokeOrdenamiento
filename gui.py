"""
GUI application for Pokemon Sorter using Tkinter.
Provides a graphical interface to fetch and sort Pokemon data.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import json
import threading
from typing import Dict, Any, List, Optional

from core import load_pokemon, detect_fields, is_all_int_nonneg, is_all_int, is_all_numeric
from algorithms import (
    bubble_sort, selection_sort, insertion_sort, merge_sort, quick_sort,
    heap_sort, counting_sort, radix_sort, bucket_sort
)


# Algorithm mapping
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


class PokemonSorterGUI:
    """Main GUI application class for Pokemon Sorter."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Pokemon Sorter")
        self.root.geometry("800x600")
        
        # Data storage
        self.pokemon_data: List[Dict[str, Any]] = []
        self.sorted_data: List[Dict[str, Any]] = []
        self.available_fields: List[str] = []
        
        # Create GUI elements
        self.create_widgets()
        
        # Configure grid weights for resizing
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(6, weight=1)  # Log area row
    
    def create_widgets(self):
        """Create and arrange GUI widgets."""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        main_frame.columnconfigure(1, weight=1)
        
        # Limit input
        ttk.Label(main_frame, text="Limit:").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.limit_var = tk.StringVar(value="150")
        self.limit_entry = ttk.Entry(main_frame, textvariable=self.limit_var, width=10)
        self.limit_entry.grid(row=0, column=1, sticky=tk.W, padx=(5, 0), pady=2)
        
        # Load button
        self.load_button = ttk.Button(main_frame, text="Cargar de PokeAPI", command=self.load_pokemon_data)
        self.load_button.grid(row=0, column=2, padx=(10, 0), pady=2)
        
        # Campo (Field) selection
        ttk.Label(main_frame, text="Campo:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.campo_var = tk.StringVar()
        self.campo_combo = ttk.Combobox(main_frame, textvariable=self.campo_var, state="readonly")
        self.campo_combo.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(5, 0), pady=2)
        
        # Algoritmo (Algorithm) selection
        ttk.Label(main_frame, text="Algoritmo:").grid(row=2, column=0, sticky=tk.W, pady=2)
        self.algoritmo_var = tk.StringVar()
        self.algoritmo_combo = ttk.Combobox(main_frame, textvariable=self.algoritmo_var, 
                                          values=list(ALGORITHMS.keys()), state="readonly")
        self.algoritmo_combo.grid(row=2, column=1, sticky=(tk.W, tk.E), padx=(5, 0), pady=2)
        
        # Orden (Order) selection
        ttk.Label(main_frame, text="Orden:").grid(row=3, column=0, sticky=tk.W, pady=2)
        self.orden_var = tk.StringVar(value="asc")
        self.orden_combo = ttk.Combobox(main_frame, textvariable=self.orden_var, 
                                       values=["asc", "desc"], state="readonly")
        self.orden_combo.grid(row=3, column=1, sticky=(tk.W, tk.E), padx=(5, 0), pady=2)
        
        # Buckets input (for bucket sort)
        ttk.Label(main_frame, text="Buckets:").grid(row=4, column=0, sticky=tk.W, pady=2)
        self.buckets_var = tk.StringVar(value="10")
        self.buckets_entry = ttk.Entry(main_frame, textvariable=self.buckets_var, width=10)
        self.buckets_entry.grid(row=4, column=1, sticky=tk.W, padx=(5, 0), pady=2)
        
        # Action buttons frame
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.grid(row=5, column=0, columnspan=3, pady=10)
        
        self.sort_button = ttk.Button(buttons_frame, text="Ordenar", command=self.sort_pokemon_data)
        self.sort_button.grid(row=0, column=0, padx=5)
        
        self.save_button = ttk.Button(buttons_frame, text="Guardar...", command=self.save_data)
        self.save_button.grid(row=0, column=1, padx=5)
        self.save_button.config(state="disabled")
        
        # Log area
        ttk.Label(main_frame, text="Log:").grid(row=6, column=0, sticky=(tk.W, tk.N), pady=(10, 2))
        
        log_frame = ttk.Frame(main_frame)
        log_frame.grid(row=7, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=2)
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=15, width=80)
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure main_frame grid weights
        main_frame.rowconfigure(7, weight=1)
        
        self.log("Pokemon Sorter GUI iniciado. Haga clic en 'Cargar de PokeAPI' para comenzar.")
    
    def log(self, message: str):
        """Add a message to the log area."""
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()
    
    def validate_algorithm_constraints(self, field: str, algorithm: str) -> bool:
        """
        Validate that the chosen algorithm can work with the selected field's data type.
        
        Args:
            field: Field name to sort by
            algorithm: Algorithm name
            
        Returns:
            bool: True if valid, False otherwise
        """
        if not self.pokemon_data:
            return True
        
        # Create key function for the field
        key_func = lambda x: x.get(field, 0)
        
        try:
            if algorithm == 'counting':
                if not is_all_int_nonneg(self.pokemon_data, key_func):
                    raise ValueError(f"Counting sort requires non-negative integers, but field '{field}' contains other values")
            
            elif algorithm == 'radix':
                if not is_all_int(self.pokemon_data, key_func):
                    raise ValueError(f"Radix sort requires integers, but field '{field}' contains non-integer values")
            
            elif algorithm == 'bucket':
                if not is_all_numeric(self.pokemon_data, key_func):
                    raise ValueError(f"Bucket sort requires numeric values, but field '{field}' contains non-numeric values")
            
            return True
            
        except ValueError as e:
            messagebox.showerror("Algorithm Constraint Error", str(e))
            return False
    
    def load_pokemon_data(self):
        """Load Pokemon data from PokeAPI in a separate thread."""
        try:
            limit = int(self.limit_var.get())
            if limit <= 0:
                messagebox.showerror("Error", "Limit must be a positive number")
                return
        except ValueError:
            messagebox.showerror("Error", "Limit must be a valid number")
            return
        
        # Disable load button during loading
        self.load_button.config(state="disabled")
        self.log(f"Cargando {limit} Pokemon de PokeAPI...")
        
        # Run in separate thread to avoid blocking GUI
        def load_thread():
            try:
                # Use optimized load_pokemon with progress callback
                def progress_update(msg):
                    self.root.after(0, lambda: self.log(msg))
                
                self.pokemon_data = load_pokemon(limit, progress_callback=progress_update)
                
                # Update GUI in main thread
                self.root.after(0, self.on_data_loaded)
                
            except Exception as e:
                error_msg = f"Error loading Pokemon data: {e}"
                self.root.after(0, lambda: self.on_load_error(error_msg))
        
        threading.Thread(target=load_thread, daemon=True).start()
    
    def on_data_loaded(self):
        """Handle successful data loading."""
        self.load_button.config(state="normal")
        
        if not self.pokemon_data:
            self.log("Error: No se pudieron cargar datos de Pokemon")
            return
        
        # Detect available fields
        self.available_fields = detect_fields(self.pokemon_data)
        
        # Update campo combobox
        self.campo_combo['values'] = self.available_fields
        if self.available_fields:
            self.campo_combo.set(self.available_fields[0])
        
        self.log(f"Cargados {len(self.pokemon_data)} Pokemon exitosamente")
        self.log(f"Campos disponibles: {', '.join(self.available_fields)}")
    
    def on_load_error(self, error_msg: str):
        """Handle data loading error."""
        self.load_button.config(state="normal")
        self.log(error_msg)
        messagebox.showerror("Error", error_msg)
    
    def sort_pokemon_data(self):
        """Sort the loaded Pokemon data."""
        if not self.pokemon_data:
            messagebox.showwarning("Warning", "No hay datos de Pokemon cargados. Primero cargue los datos.")
            return
        
        campo = self.campo_var.get()
        algoritmo = self.algoritmo_var.get()
        orden = self.orden_var.get()
        
        if not campo:
            messagebox.showwarning("Warning", "Seleccione un campo para ordenar")
            return
        
        if not algoritmo:
            messagebox.showwarning("Warning", "Seleccione un algoritmo de ordenamiento")
            return
        
        # Validate algorithm constraints
        if not self.validate_algorithm_constraints(campo, algoritmo):
            return
        
        try:
            buckets_count = int(self.buckets_var.get()) if algoritmo == 'bucket' else 10
            if buckets_count <= 0:
                messagebox.showerror("Error", "Number of buckets must be positive")
                return
        except ValueError:
            messagebox.showerror("Error", "Buckets must be a valid number")
            return
        
        # Get the sorting algorithm
        sort_func = ALGORITHMS[algoritmo]
        
        # Create key function
        key_func = lambda x: x.get(campo, 0)
        
        # Prepare algorithm arguments
        sort_kwargs = {}
        if algoritmo == 'bucket':
            sort_kwargs['buckets_count'] = buckets_count
        
        # Sort the data
        reverse = (orden == "desc")
        
        try:
            self.log(f"Ordenando {len(self.pokemon_data)} Pokemon por '{campo}' usando {algoritmo} sort...")
            
            self.sorted_data = sort_func(
                self.pokemon_data,
                key=key_func,
                reverse=reverse,
                **sort_kwargs
            )
            
            order_str = "descendente" if reverse else "ascendente"
            self.log(f"Ordenamiento completado exitosamente!")
            self.log(f"Items: {len(self.sorted_data)}")
            self.log(f"Campo: {campo}")
            self.log(f"Algoritmo: {algoritmo}")
            self.log(f"Orden: {order_str}")
            
            # Show first few results as preview
            self.log(f"Primeros 5 resultados:")
            for i, pokemon in enumerate(self.sorted_data[:5]):
                value = pokemon.get(campo, 'N/A')
                name = pokemon.get('name', 'Unknown')
                self.log(f"  {i+1}. {name} - {campo}: {value}")
            
            if len(self.sorted_data) > 5:
                self.log(f"  ... y {len(self.sorted_data) - 5} más")
            
            # Enable save button
            self.save_button.config(state="normal")
            
        except Exception as e:
            error_msg = f"Error durante el ordenamiento: {e}"
            self.log(error_msg)
            messagebox.showerror("Error", error_msg)
    
    def save_data(self):
        """Save the sorted data to a JSON file."""
        if not self.sorted_data:
            messagebox.showwarning("Warning", "No hay datos ordenados para guardar")
            return
        
        # Open file dialog
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            title="Guardar datos ordenados"
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(self.sorted_data, f, indent=2, ensure_ascii=False)
                
                self.log(f"Datos guardados exitosamente en: {filename}")
                messagebox.showinfo("Success", f"Datos guardados en:\n{filename}")
                
            except Exception as e:
                error_msg = f"Error guardando archivo: {e}"
                self.log(error_msg)
                messagebox.showerror("Error", error_msg)


def main():
    """Main function to run the GUI application."""
    root = tk.Tk()
    app = PokemonSorterGUI(root)
    
    try:
        root.mainloop()
    except KeyboardInterrupt:
        print("Application closed by user")


if __name__ == '__main__':
    main()
