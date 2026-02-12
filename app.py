from flask import Flask, render_template, request, redirect, session, flash
import mysql.connector
from werkzeug.security import check_password_hash

app = Flask(__name__, template_folder="templates")
app.secret_key = "ekskul_secret"

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="db_ekskul_alif"
    )

@app.route("/")
def index():
    return render_template("login.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username_alif = request.form.get("username_alif")
        password_alif = request.form.get("password_alif")

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        query = "SELECT * FROM tbl_user_alif WHERE username_alif=%s"
        cursor.execute(query, (username_alif,))
        user = cursor.fetchone()

        if user and check_password_hash(user["password_alif"], password_alif):
            session["login"] = True
            session["id_user_alif"] = user["id_user_alif"]
            session["nama_alif"] = user["nama_alif"]
            session["role_alif"] = user["role_alif"]

            cursor.close()
            conn.close()

            if user["role_alif"] == "admin":
                return redirect("/admin_dashboard_alif")
            else:
                return redirect("/siswa_dashboard_alif")
        else:
            flash("Username atau password salah.")

        cursor.close()
        conn.close()

    return render_template("login.html")

@app.route("/admin_dashboard_alif")
def admin_dashboard_alif():
    if "login" not in session or session["role_alif"] != "admin":  
        return redirect("/login")

    return "Welcome Admin, dashboard content here."

@app.route("/siswa_dashboard_alif")
def siswa_dashboard_alif():
    if "login" not in session or session["role_alif"] != "siswa":  
        return redirect("/login")
    return render_template("siswa_dashboard_alif.html")

@app.route("/logout")
def logout():
    session.clear()  
    return redirect("/login")

if __name__ == "__main__":
    app.run(debug=True)
