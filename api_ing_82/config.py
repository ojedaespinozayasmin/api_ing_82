import os
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env (asegúrate de que exista en la raíz del proyecto)
load_dotenv()


class Config:
    # Configuración de entorno
    ENV = os.getenv('FLASK_ENV', 'development')  # Valor por defecto si no existe la variable
    
    # Configuración de base de datos
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///app.db')  # Valor por defecto (SQLite local)
    SQLALCHEMY_DATABASE_URI = DATABASE_URL  # Evitar repetición de código
    
    # Desactivar seguimiento de modificaciones (ahorra recursos y evita advertencias)
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Opcional: Mostrar consultas SQL en consola (útil para desarrollo)
    if ENV == 'development':
        SQLALCHEMY_ECHO = True