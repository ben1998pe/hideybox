# -*- coding: utf-8 -*-
"""
Ventana principal de HideyBox
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from pathlib import Path
import threading
import time

from utils.file_operations import hide_file, show_file, get_hidden_files, show_all_hidden_files
from utils.encryption import encrypt_file, decrypt_file, is_encrypted_file
from utils.registry import setup_context_menu, remove_context_menu, is_context_menu_installed
from .dialogs import PasswordDialog, FileSelectionDialog


class HideyBoxApp:
    """Aplicación principal de HideyBox"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("HideyBox - Ocultar y Proteger Archivos")
        self.root.geometry("800x600")
        self.root.minsize(700, 500)
        
        # Configurar estilo
        self.setup_styles()
        
        # Variables
        self.master_password = None
        self.hidden_files = []
        
        # Crear interfaz
        self.create_widgets()
        
        # Cargar archivos ocultos
        self.refresh_hidden_files()
        
        # Verificar menú contextual
        self.check_context_menu()
    
    def setup_styles(self):
        """Configurar estilos de la interfaz"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configurar colores
        style.configure('Title.TLabel', font=('Arial', 16, 'bold'))
        style.configure('Header.TLabel', font=('Arial', 12, 'bold'))
        style.configure('Success.TLabel', foreground='green')
        style.configure('Error.TLabel', foreground='red')
    
    def create_widgets(self):
        """Crear widgets de la interfaz"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Título
        title_label = ttk.Label(main_frame, text="HideyBox", style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Frame de botones principales
        buttons_frame = ttk.LabelFrame(main_frame, text="Acciones Principales", padding="10")
        buttons_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        buttons_frame.columnconfigure(0, weight=1)
        buttons_frame.columnconfigure(1, weight=1)
        buttons_frame.columnconfigure(2, weight=1)
        
        # Botón ocultar archivo
        self.hide_btn = ttk.Button(buttons_frame, text="Ocultar Archivo/Carpeta", 
                                  command=self.hide_file_action)
        self.hide_btn.grid(row=0, column=0, padx=5, pady=5, sticky=(tk.W, tk.E))
        
        # Botón cifrar archivo
        self.encrypt_btn = ttk.Button(buttons_frame, text="Cifrar Archivo", 
                                    command=self.encrypt_file_action)
        self.encrypt_btn.grid(row=0, column=1, padx=5, pady=5, sticky=(tk.W, tk.E))
        
        # Botón configurar menú contextual
        self.menu_btn = ttk.Button(buttons_frame, text="Configurar Menú Contextual", 
                                  command=self.setup_context_menu_action)
        self.menu_btn.grid(row=0, column=2, padx=5, pady=5, sticky=(tk.W, tk.E))
        
        # Frame de archivos ocultos
        hidden_frame = ttk.LabelFrame(main_frame, text="Archivos Ocultos", padding="10")
        hidden_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
        hidden_frame.columnconfigure(0, weight=1)
        hidden_frame.rowconfigure(1, weight=1)
        
        # Botones de archivos ocultos
        hidden_buttons_frame = ttk.Frame(hidden_frame)
        hidden_buttons_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        hidden_buttons_frame.columnconfigure(1, weight=1)
        
        ttk.Button(hidden_buttons_frame, text="Actualizar Lista", 
                  command=self.refresh_hidden_files).grid(row=0, column=0, padx=(0, 10))
        
        ttk.Button(hidden_buttons_frame, text="Mostrar Todos", 
                  command=self.show_all_files_action).grid(row=0, column=2)
        
        # Treeview para archivos ocultos
        columns = ('Nombre', 'Ruta', 'Tipo', 'Fecha Oculto')
        self.tree = ttk.Treeview(hidden_frame, columns=columns, show='headings', height=15)
        
        # Configurar columnas
        self.tree.heading('Nombre', text='Nombre')
        self.tree.heading('Ruta', text='Ruta')
        self.tree.heading('Tipo', text='Tipo')
        self.tree.heading('Fecha Oculto', text='Fecha Oculto')
        
        self.tree.column('Nombre', width=150)
        self.tree.column('Ruta', width=300)
        self.tree.column('Tipo', width=80)
        self.tree.column('Fecha Oculto', width=120)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(hidden_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=1, column=1, sticky=(tk.N, tk.S))
        
        # Eventos del treeview
        self.tree.bind('<Double-1>', self.on_file_double_click)
        self.tree.bind('<Delete>', self.on_file_delete)
        
        # Frame de estado
        status_frame = ttk.Frame(main_frame)
        status_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
        self.status_label = ttk.Label(status_frame, text="Listo")
        self.status_label.grid(row=0, column=0, sticky=tk.W)
        
        # Menú contextual del treeview
        self.context_menu = tk.Menu(self.root, tearoff=0)
        self.context_menu.add_command(label="Mostrar Archivo", command=self.show_selected_file)
        self.context_menu.add_command(label="Abrir Ubicación", command=self.open_file_location)
        self.context_menu.add_separator()
        self.context_menu.add_command(label="Eliminar de Lista", command=self.remove_from_list)
        
        self.tree.bind('<Button-3>', self.show_context_menu)
    
    def hide_file_action(self):
        """Acción para ocultar archivo"""
        file_path = filedialog.askopenfilename(title="Seleccionar archivo para ocultar")
        if file_path:
            self.hide_file(file_path)
    
    def encrypt_file_action(self):
        """Acción para cifrar archivo"""
        file_path = filedialog.askopenfilename(title="Seleccionar archivo para cifrar")
        if file_path:
            self.encrypt_file(file_path)
    
    def setup_context_menu_action(self):
        """Configurar menú contextual"""
        if is_context_menu_installed():
            if messagebox.askyesno("Menú Contextual", 
                                 "El menú contextual ya está instalado. ¿Desea removerlo?"):
                self.remove_context_menu()
        else:
            if messagebox.askyesno("Menú Contextual", 
                                 "¿Desea instalar el menú contextual en el Explorador de Windows?"):
                self.setup_context_menu()
    
    def hide_file(self, file_path):
        """Ocultar archivo"""
        def hide_thread():
            self.status_label.config(text="Ocultando archivo...")
            success = hide_file(file_path)
            if success:
                self.status_label.config(text="Archivo ocultado exitosamente", style='Success.TLabel')
                self.refresh_hidden_files()
            else:
                self.status_label.config(text="Error al ocultar archivo", style='Error.TLabel')
        
        threading.Thread(target=hide_thread, daemon=True).start()
    
    def encrypt_file(self, file_path):
        """Cifrar archivo"""
        dialog = PasswordDialog(self.root, "Contraseña para cifrar archivo")
        if dialog.result:
            def encrypt_thread():
                self.status_label.config(text="Cifrando archivo...")
                success = encrypt_file(file_path, dialog.result)
                if success:
                    self.status_label.config(text="Archivo cifrado exitosamente", style='Success.TLabel')
                else:
                    self.status_label.config(text="Error al cifrar archivo", style='Error.TLabel')
            
            threading.Thread(target=encrypt_thread, daemon=True).start()
    
    def refresh_hidden_files(self):
        """Actualizar lista de archivos ocultos"""
        self.hidden_files = get_hidden_files()
        
        # Limpiar treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Agregar archivos ocultos
        for file_info in self.hidden_files:
            file_path = Path(file_info['path'])
            self.tree.insert('', 'end', values=(
                file_path.name,
                str(file_path),
                file_info['type'],
                file_info.get('hidden_date', 'N/A')
            ))
        
        self.status_label.config(text=f"Archivos ocultos: {len(self.hidden_files)}")
    
    def show_all_files_action(self):
        """Mostrar todos los archivos ocultos"""
        if not self.hidden_files:
            messagebox.showinfo("Archivos Ocultos", "No hay archivos ocultos para mostrar")
            return
        
        if messagebox.askyesno("Mostrar Archivos", 
                             f"¿Desea mostrar todos los {len(self.hidden_files)} archivos ocultos?"):
            def show_all_thread():
                self.status_label.config(text="Mostrando archivos...")
                success = show_all_hidden_files()
                if success:
                    self.status_label.config(text="Todos los archivos mostrados", style='Success.TLabel')
                    self.refresh_hidden_files()
                else:
                    self.status_label.config(text="Error al mostrar algunos archivos", style='Error.TLabel')
            
            threading.Thread(target=show_all_thread, daemon=True).start()
    
    def on_file_double_click(self, event):
        """Evento de doble clic en archivo"""
        self.show_selected_file()
    
    def on_file_delete(self, event):
        """Evento de tecla Delete"""
        self.remove_from_list()
    
    def show_selected_file(self):
        """Mostrar archivo seleccionado"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Selección", "Por favor seleccione un archivo")
            return
        
        item = self.tree.item(selection[0])
        file_path = item['values'][1]  # Ruta del archivo
        
        if messagebox.askyesno("Mostrar Archivo", f"¿Desea mostrar el archivo:\n{file_path}?"):
            def show_thread():
                self.status_label.config(text="Mostrando archivo...")
                success = show_file(file_path)
                if success:
                    self.status_label.config(text="Archivo mostrado exitosamente", style='Success.TLabel')
                    self.refresh_hidden_files()
                else:
                    self.status_label.config(text="Error al mostrar archivo", style='Error.TLabel')
            
            threading.Thread(target=show_thread, daemon=True).start()
    
    def open_file_location(self):
        """Abrir ubicación del archivo"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Selección", "Por favor seleccione un archivo")
            return
        
        item = self.tree.item(selection[0])
        file_path = item['values'][1]  # Ruta del archivo
        
        try:
            import subprocess
            subprocess.run(['explorer', '/select,', file_path])
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir la ubicación: {e}")
    
    def remove_from_list(self):
        """Remover archivo de la lista"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Selección", "Por favor seleccione un archivo")
            return
        
        item = self.tree.item(selection[0])
        file_path = item['values'][1]  # Ruta del archivo
        
        if messagebox.askyesno("Eliminar de Lista", 
                             f"¿Desea eliminar de la lista el archivo:\n{file_path}?"):
            # Remover de la lista de archivos ocultos
            self.hidden_files = [f for f in self.hidden_files if f['path'] != file_path]
            self.refresh_hidden_files()
            self.status_label.config(text="Archivo removido de la lista")
    
    def show_context_menu(self, event):
        """Mostrar menú contextual"""
        try:
            self.context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.context_menu.grab_release()
    
    def setup_context_menu(self):
        """Configurar menú contextual"""
        def setup_thread():
            self.status_label.config(text="Configurando menú contextual...")
            success = setup_context_menu()
            if success:
                self.status_label.config(text="Menú contextual configurado", style='Success.TLabel')
            else:
                self.status_label.config(text="Error al configurar menú contextual", style='Error.TLabel')
        
        threading.Thread(target=setup_thread, daemon=True).start()
    
    def remove_context_menu(self):
        """Remover menú contextual"""
        def remove_thread():
            self.status_label.config(text="Removiendo menú contextual...")
            success = remove_context_menu()
            if success:
                self.status_label.config(text="Menú contextual removido", style='Success.TLabel')
            else:
                self.status_label.config(text="Error al remover menú contextual", style='Error.TLabel')
        
        threading.Thread(target=remove_thread, daemon=True).start()
    
    def check_context_menu(self):
        """Verificar estado del menú contextual"""
        if is_context_menu_installed():
            self.menu_btn.config(text="Remover Menú Contextual")
        else:
            self.menu_btn.config(text="Configurar Menú Contextual")
    
    def run(self):
        """Ejecutar la aplicación"""
        self.root.mainloop() 