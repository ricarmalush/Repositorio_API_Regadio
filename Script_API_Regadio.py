import os

project_name = "API_REGADIO"
base_dir = os.path.join(os.getcwd(), project_name)

# 1. Definir la lista de carpetas a crear
# Eliminamos las subcarpetas que acordamos que no usaremos por ahora.
directories = [
    "src",
    "src/application",
    "src/domain",
    "src/domain/models",
    "src/infrastructure",
    "src/infrastructure/persistence",
    "src/presentation",
    "src/presentation/api",
    "tests"
]

# 2. Definir la lista de archivos a crear
# Incluimos los archivos __init__.py en las carpetas.
files = [
    "src/__init__.py",
    "src/application/__init__.py",
    "src/domain/__init__.py",
    "src/domain/models/__init__.py",
    "src/infrastructure/__init__.py",
    "src/infrastructure/persistence/__init__.py",
    "src/presentation/__init__.py",
    "src/presentation/api/__init__.py",
    "main.py",
    "requirements.txt",
    ".env",
    "Dockerfile",
    "README.md"
]

# 3. Crear el directorio base del proyecto
os.makedirs(base_dir, exist_ok=True)
print(f"Directorio base del proyecto creado: {base_dir}")

# 4. Crear todas las carpetas
for dir_path in directories:
    path = os.path.join(base_dir, dir_path)
    os.makedirs(path, exist_ok=True)
    print(f"Directorio creado: {path}")

# 5. Crear todos los archivos
for file_path in files:
    path = os.path.join(base_dir, file_path)
    with open(path, 'w') as f:
        pass  # Crea el archivo vacío
    print(f"Archivo creado: {path}")

print("\n¡Estructura de proyecto de Arquitectura Limpia creada con éxito! 🎉")