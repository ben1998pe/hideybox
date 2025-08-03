# -*- coding: utf-8 -*-
"""
Diálogos de la interfaz de usuario
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from pathlib import Path


class PasswordDialog:
    """Diálogo para solicitar contraseña"""
    
    def __init__(self, parent, title="Contraseña", message="Ingrese la contraseña:"):
        self.result = None
        self.dialog = tk.Toplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("300x150")
        self.dialog.resizable(False, False)
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Centrar diálogo
        self.dialog.geometry("+%d+%d" % (parent.winfo_rootx() + 50, parent.winfo_rooty() + 50))
        
        # Crear widgets
        self.create_widgets(message)
        
        # Configurar eventos
        self.dialog.protocol("WM_DELETE_WINDOW", self.cancel)
        self.password_entry.bind('<Return>', self.ok)
        self.password_entry.bind('<Escape>', self.cancel)
        
        # Enfocar entrada de contraseña
        self.password_entry.focus()
        
        # Esperar hasta que se cierre el diálogo
        parent.wait_window(self.dialog)
    
    def create_widgets(self, message):
        """Crear widgets del diálogo"""
        # Frame principal
        main_frame = ttk.Frame(self.dialog, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid
        self.dialog.columnconfigure(0, weight=1)
        self.dialog.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Mensaje
        message_label = ttk.Label(main_frame, text=message)
        message_label.grid(row=0, column=0, columnspan=2, pady=(0, 10), sticky=tk.W)
        
        # Etiqueta contraseña
        password_label = ttk.Label(main_frame, text="Contraseña:")
        password_label.grid(row=1, column=0, sticky=tk.W, pady=(0, 5))
        
        # Entrada de contraseña
        self.password_entry = ttk.Entry(main_frame, show="*", width=30)
        self.password_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=(0, 5))
        
        # Frame de botones
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.grid(row=2, column=0, columnspan=2, pady=(20, 0))
        buttons_frame.columnconfigure(0, weight=1)
        buttons_frame.columnconfigure(1, weight=1)
        
        # Botones
        ttk.Button(buttons_frame, text="Aceptar", command=self.ok).grid(row=0, column=0, padx=(0, 5))
        ttk.Button(buttons_frame, text="Cancelar", command=self.cancel).grid(row=0, column=1, padx=(5, 0))
    
    def ok(self, event=None):
        """Confirmar contraseña"""
        password = self.password_entry.get()
        if password:
            self.result = password
            self.dialog.destroy()
        else:
            messagebox.showwarning("Contraseña", "Por favor ingrese una contraseña")
    
    def cancel(self, event=None):
        """Cancelar diálogo"""
        self.result = None
        self.dialog.destroy()


class FileSelectionDialog:
    """Diálogo para seleccionar archivo o carpeta"""
    
    def __init__(self, parent, title="Seleccionar", file_types=None, directory=False):
        self.result = None
        self.dialog = tk.Toplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("600x400")
        self.dialog.resizable(True, True)
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Centrar diálogo
        self.dialog.geometry("+%d+%d" % (parent.winfo_rootx() + 50, parent.winfo_rooty() + 50))
        
        # Variables
        self.file_types = file_types or [("Todos los archivos", "*.*")]
        self.directory = directory
        
        # Crear widgets
        self.create_widgets()
        
        # Configurar eventos
        self.dialog.protocol("WM_DELETE_WINDOW", self.cancel)
        
        # Esperar hasta que se cierre el diálogo
        parent.wait_window(self.dialog)
    
    def create_widgets(self):
        """Crear widgets del diálogo"""
        # Frame principal
        main_frame = ttk.Frame(self.dialog, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid
        self.dialog.columnconfigure(0, weight=1)
        self.dialog.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Frame de botones
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.grid(row=2, column=0, pady=(10, 0))
        buttons_frame.columnconfigure(0, weight=1)
        buttons_frame.columnconfigure(1, weight=1)
        
        # Botones
        ttk.Button(buttons_frame, text="Seleccionar", command=self.select).grid(row=0, column=0, padx=(0, 5))
        ttk.Button(buttons_frame, text="Cancelar", command=self.cancel).grid(row=0, column=1, padx=(5, 0))
        
        # Área de selección de archivo
        if self.directory:
            self.result = filedialog.askdirectory(parent=self.dialog, title="Seleccionar carpeta")
        else:
            self.result = filedialog.askopenfilename(
                parent=self.dialog,
                title="Seleccionar archivo",
                filetypes=self.file_types
            )
        
        # Cerrar diálogo automáticamente después de selección
        if self.result:
            self.dialog.destroy()
        else:
            self.cancel()
    
    def select(self):
        """Seleccionar archivo/carpeta"""
        if self.directory:
            path = filedialog.askdirectory(parent=self.dialog, title="Seleccionar carpeta")
        else:
            path = filedialog.askopenfilename(
                parent=self.dialog,
                title="Seleccionar archivo",
                filetypes=self.file_types
            )
        
        if path:
            self.result = path
            self.dialog.destroy()
    
    def cancel(self):
        """Cancelar diálogo"""
        self.result = None
        self.dialog.destroy()


class MasterPasswordDialog:
    """Diálogo para contraseña maestra"""
    
    def __init__(self, parent, setup=False):
        self.result = None
        self.setup = setup
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Contraseña Maestra")
        self.dialog.geometry("350x200")
        self.dialog.resizable(False, False)
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Centrar diálogo
        self.dialog.geometry("+%d+%d" % (parent.winfo_rootx() + 50, parent.winfo_rooty() + 50))
        
        # Crear widgets
        self.create_widgets()
        
        # Configurar eventos
        self.dialog.protocol("WM_DELETE_WINDOW", self.cancel)
        self.password_entry.bind('<Return>', self.ok)
        self.password_entry.bind('<Escape>', self.cancel)
        
        # Enfocar entrada de contraseña
        self.password_entry.focus()
        
        # Esperar hasta que se cierre el diálogo
        parent.wait_window(self.dialog)
    
    def create_widgets(self):
        """Crear widgets del diálogo"""
        # Frame principal
        main_frame = ttk.Frame(self.dialog, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid
        self.dialog.columnconfigure(0, weight=1)
        self.dialog.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Título
        title = "Configurar Contraseña Maestra" if self.setup else "Contraseña Maestra"
        title_label = ttk.Label(main_frame, text=title, font=('Arial', 12, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20), sticky=tk.W)
        
        # Mensaje
        message = ("Esta contraseña protegerá el acceso a archivos ocultos.\n"
                  "Guárdela en un lugar seguro." if self.setup else 
                  "Ingrese la contraseña maestra para acceder a archivos ocultos:")
        message_label = ttk.Label(main_frame, text=message, wraplength=300)
        message_label.grid(row=1, column=0, columnspan=2, pady=(0, 15), sticky=tk.W)
        
        # Etiqueta contraseña
        password_label = ttk.Label(main_frame, text="Contraseña:")
        password_label.grid(row=2, column=0, sticky=tk.W, pady=(0, 5))
        
        # Entrada de contraseña
        self.password_entry = ttk.Entry(main_frame, show="*", width=30)
        self.password_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=(0, 5))
        
        # Confirmar contraseña (solo en setup)
        if self.setup:
            confirm_label = ttk.Label(main_frame, text="Confirmar:")
            confirm_label.grid(row=3, column=0, sticky=tk.W, pady=(0, 5))
            
            self.confirm_entry = ttk.Entry(main_frame, show="*", width=30)
            self.confirm_entry.grid(row=3, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=(0, 5))
        
        # Frame de botones
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.grid(row=4, column=0, columnspan=2, pady=(20, 0))
        buttons_frame.columnconfigure(0, weight=1)
        buttons_frame.columnconfigure(1, weight=1)
        
        # Botones
        ttk.Button(buttons_frame, text="Aceptar", command=self.ok).grid(row=0, column=0, padx=(0, 5))
        ttk.Button(buttons_frame, text="Cancelar", command=self.cancel).grid(row=0, column=1, padx=(5, 0))
    
    def ok(self, event=None):
        """Confirmar contraseña"""
        password = self.password_entry.get()
        
        if not password:
            messagebox.showwarning("Contraseña", "Por favor ingrese una contraseña")
            return
        
        if self.setup:
            confirm = self.confirm_entry.get()
            if password != confirm:
                messagebox.showerror("Error", "Las contraseñas no coinciden")
                return
        
        self.result = password
        self.dialog.destroy()
    
    def cancel(self, event=None):
        """Cancelar diálogo"""
        self.result = None
        self.dialog.destroy() 