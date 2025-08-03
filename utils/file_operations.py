# -*- coding: utf-8 -*-
"""
Operaciones de archivos para ocultar y mostrar archivos en Windows
"""

import os
import subprocess
import json
import hashlib
from pathlib import Path
from typing import List, Dict, Optional


class FileManager:
    """Gestor de archivos ocultos"""
    
    def __init__(self):
        self.config_file = Path.home() / ".hideybox" / "hidden_files.json"
        self.config_file.parent.mkdir(exist_ok=True)
        self._load_hidden_files()
    
    def _load_hidden_files(self):
        """Cargar lista de archivos ocultos desde archivo de configuración"""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    self.hidden_files = json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                self.hidden_files = []
        else:
            self.hidden_files = []
    
    def _save_hidden_files(self):
        """Guardar lista de archivos ocultos en archivo de configuración"""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.hidden_files, f, indent=2, ensure_ascii=False)
    
    def _get_file_hash(self, file_path: str) -> str:
        """Generar hash único para el archivo"""
        return hashlib.md5(file_path.encode()).hexdigest()
    
    def hide_file(self, file_path: str) -> bool:
        """
        Ocultar archivo o carpeta usando comandos de Windows
        
        Args:
            file_path: Ruta del archivo o carpeta a ocultar
            
        Returns:
            bool: True si se ocultó correctamente, False en caso contrario
        """
        try:
            file_path = Path(file_path).resolve()
            
            if not file_path.exists():
                print(f"Error: El archivo {file_path} no existe")
                return False
            
            # Comando para ocultar archivo (atributo hidden + system)
            cmd = f'attrib +h +s "{file_path}"'
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.returncode == 0:
                # Agregar a la lista de archivos ocultos
                file_info = {
                    'path': str(file_path),
                    'hash': self._get_file_hash(str(file_path)),
                    'hidden_date': str(Path(file_path).stat().st_mtime),
                    'type': 'file' if file_path.is_file() else 'folder'
                }
                
                # Evitar duplicados
                if not any(f['path'] == str(file_path) for f in self.hidden_files):
                    self.hidden_files.append(file_info)
                    self._save_hidden_files()
                
                print(f"Archivo ocultado exitosamente: {file_path}")
                return True
            else:
                print(f"Error al ocultar archivo: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"Error inesperado: {e}")
            return False
    
    def show_file(self, file_path: str) -> bool:
        """
        Mostrar archivo o carpeta oculto
        
        Args:
            file_path: Ruta del archivo o carpeta a mostrar
            
        Returns:
            bool: True si se mostró correctamente, False en caso contrario
        """
        try:
            file_path = Path(file_path).resolve()
            
            if not file_path.exists():
                print(f"Error: El archivo {file_path} no existe")
                return False
            
            # Comando para mostrar archivo (remover atributos hidden + system)
            cmd = f'attrib -h -s "{file_path}"'
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.returncode == 0:
                # Remover de la lista de archivos ocultos
                self.hidden_files = [f for f in self.hidden_files if f['path'] != str(file_path)]
                self._save_hidden_files()
                
                print(f"Archivo mostrado exitosamente: {file_path}")
                return True
            else:
                print(f"Error al mostrar archivo: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"Error inesperado: {e}")
            return False
    
    def get_hidden_files(self) -> List[Dict]:
        """
        Obtener lista de archivos ocultos por el usuario
        
        Returns:
            List[Dict]: Lista de archivos ocultos con información
        """
        # Filtrar archivos que aún existen
        existing_files = []
        for file_info in self.hidden_files:
            file_path = Path(file_info['path'])
            if file_path.exists():
                existing_files.append(file_info)
            else:
                print(f"Archivo no encontrado, removiendo de la lista: {file_info['path']}")
        
        # Actualizar lista si hubo cambios
        if len(existing_files) != len(self.hidden_files):
            self.hidden_files = existing_files
            self._save_hidden_files()
        
        return self.hidden_files
    
    def show_all_hidden_files(self) -> bool:
        """
        Mostrar todos los archivos ocultos
        
        Returns:
            bool: True si se mostraron todos correctamente
        """
        success = True
        hidden_files = self.get_hidden_files()
        
        for file_info in hidden_files:
            if not self.show_file(file_info['path']):
                success = False
        
        return success


# Instancia global del gestor de archivos
file_manager = FileManager()


def hide_file(file_path: str) -> bool:
    """Función de conveniencia para ocultar archivo"""
    return file_manager.hide_file(file_path)


def show_file(file_path: str) -> bool:
    """Función de conveniencia para mostrar archivo"""
    return file_manager.show_file(file_path)


def get_hidden_files() -> List[Dict]:
    """Función de conveniencia para obtener archivos ocultos"""
    return file_manager.get_hidden_files()


def show_all_hidden_files() -> bool:
    """Función de conveniencia para mostrar todos los archivos ocultos"""
    return file_manager.show_all_hidden_files() 