#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HideyBox - Aplicación para ocultar y proteger archivos en Windows
Punto de entrada principal de la aplicación
"""

import sys
import os
import argparse
from pathlib import Path

# Agregar el directorio raíz al path para importaciones
sys.path.insert(0, str(Path(__file__).parent))

from ui.main_window import HideyBoxApp
from utils.file_operations import hide_file, show_file
from utils.registry import setup_context_menu, remove_context_menu


def main():
    """Función principal de la aplicación"""
    parser = argparse.ArgumentParser(description='HideyBox - Ocultar y proteger archivos')
    parser.add_argument('--hide', type=str, help='Ocultar archivo especificado')
    parser.add_argument('--show', type=str, help='Mostrar archivo especificado')
    parser.add_argument('--setup-menu', action='store_true', help='Configurar menú contextual')
    parser.add_argument('--remove-menu', action='store_true', help='Remover menú contextual')
    
    args = parser.parse_args()
    
    # Si se pasan argumentos de línea de comandos
    if args.hide:
        print(f"Ocultando archivo: {args.hide}")
        hide_file(args.hide)
        return
    
    if args.show:
        print(f"Mostrando archivo: {args.show}")
        show_file(args.show)
        return
    
    if args.setup_menu:
        print("Configurando menú contextual...")
        setup_context_menu()
        return
    
    if args.remove_menu:
        print("Removiendo menú contextual...")
        remove_context_menu()
        return
    
    # Iniciar la aplicación GUI
    app = HideyBoxApp()
    app.run()


if __name__ == "__main__":
    main() 