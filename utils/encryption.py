# -*- coding: utf-8 -*-
"""
Módulo de cifrado AES para archivos
"""

import os
import base64
import hashlib
from pathlib import Path
from typing import Optional
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


class FileEncryption:
    """Clase para cifrar y descifrar archivos usando AES"""
    
    def __init__(self):
        self.salt = b'hideybox_salt_2024'  # Salt fijo para la aplicación
    
    def _generate_key(self, password: str) -> bytes:
        """
        Generar clave AES desde contraseña
        
        Args:
            password: Contraseña del usuario
            
        Returns:
            bytes: Clave AES generada
        """
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=self.salt,
            iterations=100000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
        return key
    
    def encrypt_file(self, file_path: str, password: str) -> bool:
        """
        Cifrar archivo con contraseña
        
        Args:
            file_path: Ruta del archivo a cifrar
            password: Contraseña para cifrar
            
        Returns:
            bool: True si se cifró correctamente
        """
        try:
            file_path = Path(file_path)
            
            if not file_path.exists():
                print(f"Error: El archivo {file_path} no existe")
                return False
            
            # Generar clave desde contraseña
            key = self._generate_key(password)
            fernet = Fernet(key)
            
            # Leer archivo original
            with open(file_path, 'rb') as f:
                file_data = f.read()
            
            # Cifrar datos
            encrypted_data = fernet.encrypt(file_data)
            
            # Guardar archivo cifrado
            encrypted_path = file_path.with_suffix(file_path.suffix + '.encrypted')
            with open(encrypted_path, 'wb') as f:
                f.write(encrypted_data)
            
            # Eliminar archivo original
            file_path.unlink()
            
            print(f"Archivo cifrado exitosamente: {encrypted_path}")
            return True
            
        except Exception as e:
            print(f"Error al cifrar archivo: {e}")
            return False
    
    def decrypt_file(self, file_path: str, password: str) -> bool:
        """
        Descifrar archivo con contraseña
        
        Args:
            file_path: Ruta del archivo cifrado
            password: Contraseña para descifrar
            
        Returns:
            bool: True si se descifró correctamente
        """
        try:
            file_path = Path(file_path)
            
            if not file_path.exists():
                print(f"Error: El archivo {file_path} no existe")
                return False
            
            # Generar clave desde contraseña
            key = self._generate_key(password)
            fernet = Fernet(key)
            
            # Leer archivo cifrado
            with open(file_path, 'rb') as f:
                encrypted_data = f.read()
            
            # Descifrar datos
            decrypted_data = fernet.decrypt(encrypted_data)
            
            # Guardar archivo descifrado
            original_path = file_path.with_suffix('').with_suffix('')
            if original_path.suffix == '.encrypted':
                original_path = original_path.with_suffix('')
            
            with open(original_path, 'wb') as f:
                f.write(decrypted_data)
            
            # Eliminar archivo cifrado
            file_path.unlink()
            
            print(f"Archivo descifrado exitosamente: {original_path}")
            return True
            
        except Exception as e:
            print(f"Error al descifrar archivo: {e}")
            return False
    
    def is_encrypted_file(self, file_path: str) -> bool:
        """
        Verificar si un archivo está cifrado
        
        Args:
            file_path: Ruta del archivo
            
        Returns:
            bool: True si el archivo está cifrado
        """
        return Path(file_path).suffix == '.encrypted'


# Instancia global del cifrador
encryption = FileEncryption()


def encrypt_file(file_path: str, password: str) -> bool:
    """Función de conveniencia para cifrar archivo"""
    return encryption.encrypt_file(file_path, password)


def decrypt_file(file_path: str, password: str) -> bool:
    """Función de conveniencia para descifrar archivo"""
    return encryption.decrypt_file(file_path, password)


def is_encrypted_file(file_path: str) -> bool:
    """Función de conveniencia para verificar si archivo está cifrado"""
    return encryption.is_encrypted_file(file_path) 