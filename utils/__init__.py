# -*- coding: utf-8 -*-
"""
Módulo utils - Utilidades para operaciones de archivos y cifrado
"""

from .file_operations import hide_file, show_file, get_hidden_files
from .encryption import encrypt_file, decrypt_file
from .registry import setup_context_menu, remove_context_menu

__all__ = [
    'hide_file',
    'show_file', 
    'get_hidden_files',
    'encrypt_file',
    'decrypt_file',
    'setup_context_menu',
    'remove_context_menu'
] 