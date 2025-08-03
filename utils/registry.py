# -*- coding: utf-8 -*-
"""
Configuración del menú contextual en el registro de Windows
"""

import os
import sys
import subprocess
from pathlib import Path


def setup_context_menu():
    """
    Configurar menú contextual "Ocultar con HideyBox" en el registro de Windows
    """
    try:
        # Obtener ruta del ejecutable
        if getattr(sys, 'frozen', False):
            # Si está empaquetado como exe
            exe_path = sys.executable
        else:
            # Si está ejecutándose desde Python
            exe_path = str(Path(__file__).parent.parent / "main.py")
            exe_path = f'python "{exe_path}"'
        
        # Comandos para configurar el registro
        commands = [
            # Crear clave para archivos
            f'reg add "HKEY_CLASSES_ROOT\\*\\shell\\HideyBox" /v "MUIVerb" /t REG_SZ /d "Ocultar con HideyBox" /f',
            f'reg add "HKEY_CLASSES_ROOT\\*\\shell\\HideyBox" /v "Icon" /t REG_SZ /d "shell32.dll,7" /f',
            f'reg add "HKEY_CLASSES_ROOT\\*\\shell\\HideyBox\\command" /ve /t REG_SZ /d "{exe_path} --hide \\"%1\\"" /f',
            
            # Crear clave para carpetas
            f'reg add "HKEY_CLASSES_ROOT\\Directory\\shell\\HideyBox" /v "MUIVerb" /t REG_SZ /d "Ocultar con HideyBox" /f',
            f'reg add "HKEY_CLASSES_ROOT\\Directory\\shell\\HideyBox" /v "Icon" /t REG_SZ /d "shell32.dll,7" /f',
            f'reg add "HKEY_CLASSES_ROOT\\Directory\\shell\\HideyBox\\command" /ve /t REG_SZ /d "{exe_path} --hide \\"%1\\"" /f',
            
            # Crear clave para unidades
            f'reg add "HKEY_CLASSES_ROOT\\Drive\\shell\\HideyBox" /v "MUIVerb" /t REG_SZ /d "Ocultar con HideyBox" /f',
            f'reg add "HKEY_CLASSES_ROOT\\Drive\\shell\\HideyBox" /v "Icon" /t REG_SZ /d "shell32.dll,7" /f',
            f'reg add "HKEY_CLASSES_ROOT\\Drive\\shell\\HideyBox\\command" /ve /t REG_SZ /d "{exe_path} --hide \\"%1\\"" /f'
        ]
        
        # Ejecutar comandos
        for cmd in commands:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            if result.returncode != 0:
                print(f"Error ejecutando comando: {cmd}")
                print(f"Error: {result.stderr}")
                return False
        
        print("Menú contextual configurado exitosamente")
        print("Reinicia el Explorador de Windows para ver los cambios")
        return True
        
    except Exception as e:
        print(f"Error configurando menú contextual: {e}")
        return False


def remove_context_menu():
    """
    Remover menú contextual "Ocultar con HideyBox" del registro de Windows
    """
    try:
        # Comandos para remover del registro
        commands = [
            # Remover clave para archivos
            'reg delete "HKEY_CLASSES_ROOT\\*\\shell\\HideyBox" /f',
            
            # Remover clave para carpetas
            'reg delete "HKEY_CLASSES_ROOT\\Directory\\shell\\HideyBox" /f',
            
            # Remover clave para unidades
            'reg delete "HKEY_CLASSES_ROOT\\Drive\\shell\\HideyBox" /f'
        ]
        
        # Ejecutar comandos
        for cmd in commands:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            if result.returncode != 0:
                print(f"Error ejecutando comando: {cmd}")
                print(f"Error: {result.stderr}")
                return False
        
        print("Menú contextual removido exitosamente")
        print("Reinicia el Explorador de Windows para ver los cambios")
        return True
        
    except Exception as e:
        print(f"Error removiendo menú contextual: {e}")
        return False


def is_context_menu_installed() -> bool:
    """
    Verificar si el menú contextual está instalado
    
    Returns:
        bool: True si está instalado
    """
    try:
        # Verificar si existe la clave del registro
        cmd = 'reg query "HKEY_CLASSES_ROOT\\*\\shell\\HideyBox"'
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        return result.returncode == 0
    except:
        return False 