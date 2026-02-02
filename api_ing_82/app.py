# Importar dependencias básicas
from flask import Flask
# Importar blueprint del controlador
from controllers.HomeController import blueprint_home
# Importar extensiones (db y migrate)
from extensions import db, migrate
# Importar clase de configuración
from config import Config


def create_app():
    # Inicializar instancia de Flask
    app = Flask(__name__)
    
    # Cargar configuración desde la clase Config
    app.config.from_object(Config)
    
    # Vincular extensiones con la app
    db.init_app(app)
    migrate.init_app(app, db)
    
    # Registrar blueprint de home
    app.register_blueprint(blueprint_home, url_prefix='/api/v1')
    
    # Ruta adicional (opcional, si no quieres moverla al controlador)
    @app.route('/')
    def home():
        return {'msj': 'hola mundo desde flask y docker'}
    
    return app


if __name__ == '__main__':
    # Crear la app con la configuración
    app = create_app()
    # Ejecutar servidor con debug según entorno (mejor usar la config)
    app.run(
        debug=app.config['ENV'] == 'development',
        host='0.0.0.0'
    )