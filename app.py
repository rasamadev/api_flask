from config import config
from models import db, RobinsonList, Pokemon
from utils import fetch

import asyncio
import httpx
import json
from flask import Flask
from sqlalchemy import insert, update

# import db
# from db_models import robinson_list

def create_app(enviroment):
    '''
    - EJECUTAR FLASK:
    flask --app app run --debug
    '''

    app = Flask(__name__)
    app.config.from_object(enviroment)
    with app.app_context():
        db.init_app(app)
    return app

enviroment = config['development']
app = create_app(enviroment)

@app.get("/check")
async def check_robinson():
    print('recibido')
    ids = [i[0] for i in db.session.query(Pokemon.id).filter(Pokemon.name == None).limit(100)]
    # ids = [2000]
    
    urls = [f"{enviroment.POKEMON_API}{enviroment.ENDPOINT_POKEMON}{id}" for id in ids]
    sem = asyncio.Semaphore(10)  # Máximo 10 peticiones simultáneas

    async with httpx.AsyncClient() as client:
        tareas = [fetch(client, sem, u) for u in urls]
        # resultados = [(i['id'], i['name']) for i in await asyncio.gather(*tareas, return_exceptions=True)]
        resultados = [i for i in await asyncio.gather(*tareas, return_exceptions=True)]

    try:
        for result in resultados:
            if not isinstance(result, httpx.HTTPStatusError):
                id = result['id']
                name = result['name']

                stmt = update(Pokemon).where(Pokemon.id == id).values(name=name)
                db.session.execute(stmt)
                db.session.flush()
            else:
                # RECOGER CODIGO DE ERROR (404 u otros...)
                content = result.response.content
                content_dict = json.loads(content.decode('utf-8'))
                status = content_dict['status']
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return f"HA OCURRIDO UNA EXCEPCION: {e}" 

    return "Done."


@app.get("/insert")
def insert_thousand_rows():
    try:
        for i in range(0,1000):
            stmt = insert(Pokemon).values(name=None)
            result = db.session.execute(stmt)
            db.session.flush()

        db.session.commit()
        return "DONE."
    except:
        db.session.rollback()


@app.get("/delete_robinson")
def delete_robinson():
    return "NOT IMPLEMENTED YET"


# @app.post("/post")
# def create_task():
#     return "NOT IMPLEMENTED."



# @app.put("/put/<int:id>")
# def update_task(id: int):
#     return "NOT IMPLEMENTED."



# @app.delete("/delete/<int:task_id>")
# def delete_task(id: int):
#     return "NOT IMPLEMENTED."



if __name__ == "__main__":
    app.run(debug=True)