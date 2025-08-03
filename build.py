#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para empaquetar HideyBox como ejecutable
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path


def build_executable():
    """Empaquetar la aplicación como ejecutable"""
    
    print("=== HideyBox - Build Script ===")
    print("Empaquetando aplicación como ejecutable...")
    
    # Verificar que PyInstaller esté instalado
    try:
        import PyInstaller
        print(f"PyInstaller version: {PyInstaller.__version__}")
    except ImportError:
        print("Error: PyInstaller no está instalado")
        print("Instale con: pip install pyinstaller")
        return False
    
    # Configuración de PyInstaller
    cmd = [
        'pyinstaller',
        '--onefile',                    # Un solo archivo ejecutable
        '--windowed',                   # Sin consola (GUI)
        '--name=HideyBox',              # Nombre del ejecutable
        '--icon=icon.ico',              # Icono (si existe)
        '--add-data=ui;ui',             # Incluir módulo ui
        '--add-data=utils;utils',       # Incluir módulo utils
        '--hidden-import=tkinter',      # Incluir tkinter
        '--hidden-import=tkinter.ttk',  # Incluir ttk
        '--hidden-import=cryptography', # Incluir cryptography
        '--hidden-import=pathlib',      # Incluir pathlib
        '--clean',                      # Limpiar archivos temporales
        'main.py'                       # Archivo principal
    ]
    
    # Remover opciones que no existen
    if not Path('icon.ico').exists():
        cmd.remove('--icon=icon.ico')
    
    print(f"Comando: {' '.join(cmd)}")
    print()
    
    # Ejecutar PyInstaller
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("Build completado exitosamente!")
        print()
        
        # Verificar que el ejecutable se creó
        exe_path = Path('dist/HideyBox.exe')
        if exe_path.exists():
            size_mb = exe_path.stat().st_size / (1024 * 1024)
            print(f"Ejecutable creado: {exe_path}")
            print(f"Tamaño: {size_mb:.1f} MB")
            print()
            print("El ejecutable está listo para distribuir.")
            return True
        else:
            print("Error: No se encontró el ejecutable generado")
            return False
            
    except subprocess.CalledProcessError as e:
        print(f"Error durante el build: {e}")
        print(f"Salida de error: {e.stderr}")
        return False
    except Exception as e:
        print(f"Error inesperado: {e}")
        return False


def clean_build():
    """Limpiar archivos de build"""
    print("Limpiando archivos de build...")
    
    dirs_to_remove = ['build', 'dist', '__pycache__']
    files_to_remove = ['HideyBox.spec']
    
    for dir_name in dirs_to_remove:
        if Path(dir_name).exists():
            shutil.rmtree(dir_name)
            print(f"Removido: {dir_name}")
    
    for file_name in files_to_remove:
        if Path(file_name).exists():
            Path(file_name).unlink()
            print(f"Removido: {file_name}")
    
    print("Limpieza completada.")


def create_installer():
    """Crear instalador básico"""
    print("Creando instalador...")
    
    # Crear script de instalación
    install_script = '''@echo off
echo Instalando HideyBox...
echo.

REM Crear directorio de instalación
if not exist "C:\\Program Files\\HideyBox" mkdir "C:\\Program Files\\HideyBox"

REM Copiar ejecutable
copy "dist\\HideyBox.exe" "C:\\Program Files\\HideyBox\\"

REM Crear acceso directo en escritorio
echo @echo off > "%USERPROFILE%\\Desktop\\HideyBox.bat"
echo "C:\\Program Files\\HideyBox\\HideyBox.exe" %%* >> "%USERPROFILE%\\Desktop\\HideyBox.bat"

REM Crear entrada en menú inicio
if not exist "%APPDATA%\\Microsoft\\Windows\\Start Menu\\Programs\\HideyBox" mkdir "%APPDATA%\\Microsoft\\Windows\\Start Menu\\Programs\\HideyBox"
copy "dist\\HideyBox.exe" "%APPDATA%\\Microsoft\\Windows\\Start Menu\\Programs\\HideyBox\\"

echo.
echo Instalación completada!
echo HideyBox está disponible en el escritorio y menú inicio.
pause
'''
    
    with open('install.bat', 'w', encoding='utf-8') as f:
        f.write(install_script)
    
    print("Instalador creado: install.bat")


def main():
    """Función principal"""
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == 'clean':
            clean_build()
            return
        elif command == 'installer':
            create_installer()
            return
        elif command == 'help':
            print("Uso: python build.py [comando]")
            print("Comandos:")
            print("  (sin comando) - Construir ejecutable")
            print("  clean         - Limpiar archivos de build")
            print("  installer     - Crear script de instalación")
            print("  help          - Mostrar esta ayuda")
            return
    
    # Build por defecto
    if build_executable():
        print("\n¿Desea crear un instalador? (s/n): ", end='')
        try:
            response = input().lower()
            if response in ['s', 'si', 'y', 'yes']:
                create_installer()
        except KeyboardInterrupt:
            print("\nOperación cancelada.")


if __name__ == "__main__":
    main() 