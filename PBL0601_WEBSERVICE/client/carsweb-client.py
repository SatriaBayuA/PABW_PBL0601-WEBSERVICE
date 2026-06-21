from flask import Flask, render_template, request, redirect, url_for
import json, requests

app = Flask(__name__)

global appType 
appType = 'Web Service'

@app.route('/')
def index():
    return render_template('index.html', appType=appType)

@app.route('/createcar')
def createcar():
    return render_template('createcar.html', appType=appType)

@app.route('/createcarsave', methods=['GET','POST'])
def createcarsave():
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']

    # Kirim sebagai form data biasa agar bisa dibaca oleh reqparse server
    datacar = {
        "carname" : fName,
        "carbrand" : fBrand, 
        "carmodel" : fModel,
        "carprice" : fPrice
    }
    
    alamatserver = "http://localhost:5012/cars/"
    
    try:
        # Menggunakan parameter data=datacar tanpa headers json agar server reqparse bisa membaca
        kirimdata = requests.post(alamatserver, data=datacar)
    except requests.exceptions.ConnectionError:
        return "Eror: Server API di Port 5012 belum dinyalakan!"

    return redirect(url_for('readcar'))

@app.route('/readcar')
def readcar():
    alamatserver = "http://localhost:5012/cars/"
    datas = requests.get(alamatserver)
    rows = json.loads(datas.text)
    return render_template('readcar.html', rows=rows, appType=appType)

# ====================================================================
# 1. FUNGSI UPDATE SISI CLIENT (Menampilkan Halaman & Eksekusi Simpan)
# ====================================================================
@app.route('/updatecar')
def updatecar():
    return render_template('updatecar.html', appType=appType)

@app.route('/updatecarsave', methods=['GET','POST'])
def updatecarsave():
    # Mengambil inputan dari form updatecar.html
    fId = request.form['carId']
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']

    datacar = {
        "id": fId,
        "carname" : fName,
        "carbrand" : fBrand, 
        "carmodel" : fModel,
        "carprice" : fPrice
    }
    
    alamatserver = "http://localhost:5012/cars/"
    # Mengirimkan data dengan method PUT ke Server API
    kirimdata = requests.put(alamatserver, data=datacar)
    return redirect(url_for('readcar'))

@app.route('/deletecar')
def deletecar():
    return render_template('deletecar.html', appType=appType)

@app.route('/deletecarsave', methods=['GET','POST'])
def deletecarsave():
    fName = request.form['carName']
    datacar = {
        "carname" : fName
    }
    alamatserver = "http://localhost:5012/cars/"
    kirimdata = requests.delete(alamatserver, data=datacar)
    return redirect(url_for('readcar'))

# ====================================================================
# 2. FUNGSI SEARCH SISI CLIENT (Menampilkan Halaman & Eksekusi Cari)
# ====================================================================
@app.route('/searchcar')
def searchcar():
    return render_template('searchcar.html', appType=appType)

@app.route('/searchcarsave', methods=['GET','POST'])
def searchcarsave():
    # Mengambil keyword nama mobil yang dicari dari searchcar.html
    keyword = request.form['carName']
    
    # Menembak URL Server API dengan tambahan query string (?search=keyword)
    alamatserver = f"http://localhost:5012/cars/?search={keyword}"
    datas = requests.get(alamatserver)
    
    rows = json.loads(datas.text)
    # Hasil pencarian dilempar ke halaman tabel (readcar.html) agar muncul daftarnya
    return render_template('readcar.html', rows=rows, appType=appType)

if __name__ == '__main__':
    app.run(
        host = '0.0.0.0',
        debug = True,
        port = 5011
    )