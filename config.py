class Config:
    pass

class DevelopmentConfig(Config):
    user = "root"
    password = "rootpassword"
    host = "127.0.0.1"
    port = 3306
    database = "api"

    POKEMON_API = "https://pokeapi.co/api/v2/"
    ENDPOINT_POKEMON = "pokemon/"
    
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

config = {
    'development': DevelopmentConfig,
}