from flask import Flask, jsonify
from peewee import *
from flask_restful import Resource, Api, reqparse 

app = Flask(__name__)
api = Api(app)

db = SqliteDatabase('carsweb.db')

class BaseModel(Model):
    class Meta:
        database = db

class TBCarsWeb(BaseModel):
    carname = TextField()
    carbrand = TextField() 
    carmodel = TextField()
    carprice = TextField()

def create_tables():
    with db:
        db.create_tables([TBCarsWeb])

@app.route('/')
def masukkeindeks():
    return "Server Ready"

@app.route('/read')
def readdata():
    rows = TBCarsWeb.select()    
    datas=[]

    for row in rows:
        datas.append({
            'id':row.id,
            'carname':row.carname,
            'carbrand':row.carbrand,
            'carmodel':row.carmodel,
            'carprice':row.carprice
        })
    return jsonify(datas)

class CAR(Resource):
    # ==================== FITUR SEARCH (GET) ====================
    def get(self):
        # Ambil argument query parameter '?search=' dari URL jika ada
        parser = reqparse.RequestParser()
        parser.add_argument('search', type=str, location='args')
        args = parser.parse_args()
        keyword = args.get('search')

        if keyword:
            # Melakukan pencarian data mobil berdasarkan nama atau model yang mirip (LIKE)
            rows = TBCarsWeb.select().where(
                (TBCarsWeb.carname.contains(keyword)) | 
                (TBCarsWeb.carmodel.contains(keyword)) |
                (TBCarsWeb.carbrand.contains(keyword))
            )
        else:
            # Jika tidak ada parameter search, tampilkan semua seperti bawaan semula
            rows = TBCarsWeb.select()    
        
        datas=[]
        for row in rows:
            datas.append({
                'id':row.id,
                'carname':row.carname,
                'carbrand':row.carbrand,
                'carmodel':row.carmodel,
                'carprice':row.carprice
            })
        return jsonify(datas)

    # ==================== FITUR POST ====================
    def post(self):
        parserData = reqparse.RequestParser()
        parserData.add_argument('carname', location='form')
        parserData.add_argument('carbrand', location='form')
        parserData.add_argument('carmodel', location='form')
        parserData.add_argument('carprice', location='form')

        parserAmbilData = parserData.parse_args()

        fName = parserAmbilData.get('carname')
        fBrand = parserAmbilData.get('carbrand')
        fModel = parserAmbilData.get('carmodel')
        fPrice = parserAmbilData.get('carprice')

        TBCarsWeb.create(
            carname=fName,
            carbrand=fBrand,
            carmodel=fModel,
            carprice=fPrice
        )

        rows = TBCarsWeb.select()
        datas = []

        for row in rows:
            datas.append({
                'id': row.id,
                'carname': row.carname,
                'carbrand': row.carbrand,
                'carmodel': row.carmodel,
                'carprice': row.carprice
            })

        return jsonify(datas)

    # ==================== FITUR UPDATE (PUT) ====================
    def put(self):
        parserData = reqparse.RequestParser()

        parserData.add_argument('id', type=int, location='form')
        parserData.add_argument('carname', location='form')
        parserData.add_argument('carbrand', location='form')
        parserData.add_argument('carmodel', location='form')
        parserData.add_argument('carprice', location='form')

        parserAmbilData = parserData.parse_args()

        fId = parserAmbilData.get('id')
        fName = parserAmbilData.get('carname')
        fBrand = parserAmbilData.get('carbrand')
        fModel = parserAmbilData.get('carmodel')
        fPrice = parserAmbilData.get('carprice')

        TBCarsWeb.update(
            carname=fName,
            carbrand=fBrand,
            carmodel=fModel,
            carprice=fPrice
        ).where(
            TBCarsWeb.id == fId
        ).execute()

        rows = TBCarsWeb.select()
        datas = []

        for row in rows:
            datas.append({
                'id': row.id,
                'carname': row.carname,
                'carbrand': row.carbrand,
                'carmodel': row.carmodel,
                'carprice': row.carprice
            })

        return jsonify(datas)

    # ==================== FITUR DELETE ====================
    def delete(self):
        parserData = reqparse.RequestParser()

        parserData.add_argument('carname', location='form')

        parserAmbilData = parserData.parse_args()

        fName = parserAmbilData.get('carname')

        TBCarsWeb.delete().where(
            TBCarsWeb.carname == fName
        ).execute()

        rows = TBCarsWeb.select()
        datas = []

        for row in rows:
            datas.append({
                'id': row.id,
                'carname': row.carname,
                'carbrand': row.carbrand,
                'carmodel': row.carmodel,
                'carprice': row.carprice
            })

        return jsonify(datas)

api.add_resource(CAR, '/cars/', endpoint="cars/")

if __name__ == '__main__':
    create_tables()
    app.run(
        host = '0.0.0.0',
        debug = True,
        port=5012
        )