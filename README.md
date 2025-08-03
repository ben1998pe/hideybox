# HideyBox

Una aplicación de escritorio para Windows que permite ocultar y proteger archivos y carpetas de manera segura.

## Características principales

- **Ocultación de archivos**: Utiliza comandos nativos de Windows (`attrib +h +s`) para ocultar archivos y carpetas del sistema
- **Interfaz gráfica intuitiva**: GUI moderna y fácil de usar con Tkinter
- **Protección con contraseña**: Contraseña maestra para acceder a archivos ocultos
- **Cifrado AES**: Cifrado de archivos con algoritmo AES-256 para máxima seguridad
- **Integración con Explorador de Windows**: Menú contextual para ocultar archivos directamente desde el explorador
- **Empaquetado como EXE**: Listo para distribuir como aplicación ejecutable

## Estructura del proyecto

```
hideybox/
├── main.py              # Punto de entrada principal
├── ui/
│   ├── __init__.py
│   ├── main_window.py   # Ventana principal de la aplicación
│   └── dialogs.py       # Diálogos de la interfaz
├── utils/
│   ├── __init__.py
│   ├── file_operations.py  # Operaciones de ocultar/mostrar archivos
│   ├── encryption.py       # Cifrado y descifrado AES
│   └── registry.py         # Configuración del menú contextual
├── requirements.txt      # Dependencias del proyecto
└── build.py             # Script para empaquetar con PyInstaller
```

## Instalación y uso

### Requisitos
- Python 3.8+
- Windows 10/11

### Instalación
1. Clonar o descargar el proyecto
2. Instalar dependencias: `pip install -r requirements.txt`
3. Ejecutar: `python main.py`

### Empaquetado como EXE
```bash
python build.py
```

## Funcionalidades

### Ocultar archivos
- Seleccionar archivo/carpeta desde la interfaz
- Ocultar usando comandos nativos de Windows
- Archivos quedan invisibles en el explorador

### Mostrar archivos ocultos
- Lista de archivos ocultos por el usuario
- Opción de mostrar archivos individuales o todos
- Protección con contraseña maestra

### Cifrado de archivos
- Cifrado AES-256 para archivos sensibles
- Contraseña personalizada para cada archivo
- Descifrado seguro con verificación de integridad

### Integración con Windows
- Menú contextual "Ocultar con HideyBox"
- Acceso directo desde el explorador de archivos
- Configuración automática del registro de Windows

## Seguridad

- Contraseña maestra para acceder a archivos ocultos
- Cifrado AES-256 para archivos sensibles
- No almacena contraseñas en texto plano
- Verificación de integridad de archivos cifrados

## Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT. 