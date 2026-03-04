from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector

app = Flask(__name__)
app.secret_key = 'secret'

# Koneksi ke database MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  # kosongkan jika tidak ada password
    database="diagnosa"
)

@app.route('/admin')
def admin_dashboard():
    cursor = db.cursor()
    cursor.execute("SELECT COUNT(*) FROM gejala")
    jumlah_gejala = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM penyakit")
    jumlah_penyakit = cursor.fetchone()[0]

    return render_template('dasboard.html', jumlah_gejala=jumlah_gejala, jumlah_penyakit=jumlah_penyakit)


# ========== GEJALA ==========

@app.route('/admin/gejala')
def data_gejala():
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM gejala")
    gejala = cursor.fetchall()
    return render_template('gejala.html', gejala=gejala)

@app.route('/admin/gejala/tambah', methods=['POST'])
def tambah_gejala():
    kode = request.form['kode']
    nama = request.form['gejala']
    cursor = db.cursor()
    cursor.execute("INSERT INTO gejala (kode_gejala, gejala) VALUES (%s, %s)", (kode, nama))
    db.commit()
    flash('Gejala berhasil ditambahkan.')
    return redirect(url_for('data_gejala'))

@app.route('/admin/gejala/hapus/<int:id>')
def hapus_gejala(id):
    cursor = db.cursor()
    cursor.execute("DELETE FROM gejala WHERE id_gejala = %s", (id,))
    db.commit()
    flash('Gejala berhasil dihapus.')
    return redirect(url_for('data_gejala'))

# ========== PENYAKIT ==========

@app.route('/admin/penyakit')
def data_penyakit():
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM penyakit")
    penyakit = cursor.fetchall()
    return render_template('penyakit.html', penyakit=penyakit)

@app.route('/admin/penyakit/tambah', methods=['POST'])
def tambah_penyakit():
    nama = request.form['nama']
    deskripsi = request.form['deskripsi']
    solusi = request.form['solusi']
    cursor = db.cursor()
    cursor.execute("INSERT INTO penyakit (nama_penyakit, deskripsi, solusi) VALUES (%s, %s, %s)", (nama, deskripsi, solusi))
    db.commit()
    flash('Penyakit berhasil ditambahkan.')
    return redirect(url_for('data_penyakit'))

@app.route('/admin/penyakit/hapus/<int:id>')
def hapus_penyakit(id):
    cursor = db.cursor()
    cursor.execute("DELETE FROM penyakit WHERE id_penyakit = %s", (id,))
    db.commit()
    flash('Penyakit berhasil dihapus.')
    return redirect(url_for('data_penyakit'))

if __name__ == '__main__':
    app.run(debug=True)
