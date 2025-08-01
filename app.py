#with the user authentication
# # app.py

# from flask import Flask, render_template, request, redirect, jsonify, flash, session
# from flask_mysqldb import MySQL
# import pytesseract
# import cv2
# import os
# from datetime import datetime
# from config import MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DB, UPLOAD_FOLDER, SECRET_KEY

# app = Flask(__name__)
# app.config['MYSQL_HOST'] = MYSQL_HOST
# app.config['MYSQL_USER'] = MYSQL_USER
# app.config['MYSQL_PASSWORD'] = MYSQL_PASSWORD
# app.config['MYSQL_DB'] = MYSQL_DB
# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# app.secret_key = SECRET_KEY   # ✅ This MUST come BEFORE MySQL init

# mysql = MySQL(app)


# # For Windows users:
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# def save_image(file, prefix):
#     if file:
#         filename = f"{prefix}_{datetime.now().strftime('%Y%m%d%H%M%S')}.jpg"
#         path = os.path.join(UPLOAD_FOLDER, filename)
#         file.save(path)
#         return path
#     return None

# def extract_nic(image_path):
#     img = cv2.imread(image_path)
#     text = pytesseract.image_to_string(img)
#     import re
#     match = re.search(r'\d{9}[VvXx]', text)
#     return match.group(0) if match else None

# @app.route("/")
# def index():
#     return render_template("index.html")

# @app.route("/admin/login", methods=["GET", "POST"])
# def admin_login():
#     if request.method == "POST":
#         username = request.form['username']
#         password = request.form['password']
#         cur = mysql.connection.cursor()
#         cur.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
#         user = cur.fetchone()
#         if user:
#             session['admin'] = True
#             return redirect("/admin/dashboard")
#         else:
#             flash("Login failed", "error")
#             return redirect("/admin/login")
#     return render_template("admin_login.html")

# @app.route("/admin/dashboard")
#   # Debugging line
# def dashboard():
#     print("Session content:", dict(session))
#     if 'admin' not in session:
#         return redirect("/admin/login")
#     cur = mysql.connection.cursor()
#     cur.execute("SELECT * FROM attendance ORDER BY timestamp DESC")
#     records = cur.fetchall()
#     return render_template("modern_admin_dashboard.html", records=records)

# @app.after_request
# def add_header(response):
#     response.headers['Cache-Control'] = 'no-store'
#     return response

# @app.route("/ocr", methods=["POST"])
# def ocr():
#     file = request.files['image']
#     path = save_image(file, "ocr")
#     nic = extract_nic(path)
#     return jsonify({"nic": nic})

# @app.route("/submit", methods=["POST"])
# def submit():
#     nic = request.form['nic']
#     company = request.form['company']
#     action = request.form['action']
#     front = save_image(request.files.get('front'), "front")
#     back = save_image(request.files.get('back'), "back")

#     cur = mysql.connection.cursor()
#     cur.execute("""
#         INSERT INTO attendance (nic, company, action, image_front, image_back)
#         VALUES (%s, %s, %s, %s, %s)
#     """, (nic, company, action, front, back))
#     mysql.connection.commit()

#     return jsonify({"status": "success", "message": "Attendance recorded"})

# if __name__ == "__main__":
#     if not os.path.exists("uploads"):
#         os.makedirs("uploads")
#     app.run(debug=True)














from flask import Flask, render_template, request, redirect, session, flash
from flask_mysqldb import MySQL
import os
from config import MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DB, SECRET_KEY

app = Flask(__name__)
app.config['MYSQL_HOST'] = MYSQL_HOST
app.config['MYSQL_USER'] = MYSQL_USER
app.config['MYSQL_PASSWORD'] = MYSQL_PASSWORD
app.config['MYSQL_DB'] = MYSQL_DB
app.secret_key = SECRET_KEY

mysql = MySQL(app)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        username = request.form['username']
        password = request.form['password']

        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
        user = cur.fetchone()

        if user:
            session['admin'] = True
            print("Session just set:", dict(session))
            return redirect("/admin/dashboard")
        else:
            flash("Invalid credentials")
            return redirect("/admin/login")

    return render_template("admin_login.html")

@app.route("/admin/dashboard")
def admin_dashboard():
    print("Session content:", dict(session))
    if not session.get('admin'):
        return redirect("/admin/login")

    return render_template("modern_admin_dashboard.html")

@app.route("/admin/logout")
def logout():
    session.clear()
    return redirect("/admin/login")

if __name__ == "__main__":
    if not os.path.exists("uploads"):
        os.makedirs("uploads")

    app.run(debug=True, use_reloader=False)













#without use authentication

# from flask import Flask, render_template, request, redirect, jsonify
# from flask_mysqldb import MySQL
# import pytesseract
# import cv2
# import os
# from datetime import datetime
# from config import MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DB, UPLOAD_FOLDER, SECRET_KEY

# app = Flask(__name__)
# app.config['MYSQL_HOST'] = MYSQL_HOST
# app.config['MYSQL_USER'] = MYSQL_USER
# app.config['MYSQL_PASSWORD'] = MYSQL_PASSWORD
# app.config['MYSQL_DB'] = MYSQL_DB
# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# app.secret_key = SECRET_KEY

# mysql = MySQL(app)

# # For Windows users:
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# def save_image(file, prefix):
#     if file:
#         filename = f"{prefix}_{datetime.now().strftime('%Y%m%d%H%M%S')}.jpg"
#         path = os.path.join(UPLOAD_FOLDER, filename)
#         file.save(path)
#         return path
#     return None

# def extract_nic(image_path):
#     img = cv2.imread(image_path)
#     text = pytesseract.image_to_string(img)
#     import re
#     match = re.search(r'\d{9}[VvXx]', text)
#     return match.group(0) if match else None

# @app.route("/")
# def index():
#     return render_template("index.html")

# @app.route("/admin/dashboard")
# def dashboard():
#     cur = mysql.connection.cursor()
#     cur.execute("SELECT * FROM attendance ORDER BY timestamp DESC")
#     records = cur.fetchall()
#     return render_template("modern_admin_dashboard.html", records=records)

# @app.after_request
# def add_header(response):
#     response.headers['Cache-Control'] = 'no-store'
#     return response

# @app.route("/ocr", methods=["POST"])
# def ocr():
#     file = request.files['image']
#     path = save_image(file, "ocr")
#     nic = extract_nic(path)
#     return jsonify({"nic": nic})

# @app.route("/submit", methods=["POST"])
# def submit():
#     nic = request.form['nic']
#     company = request.form['company']
#     action = request.form['action']
#     front = save_image(request.files.get('front'), "front")
#     back = save_image(request.files.get('back'), "back")

#     cur = mysql.connection.cursor()
#     cur.execute("""
#         INSERT INTO attendance (nic, company, action, image_front, image_back)
#         VALUES (%s, %s, %s, %s, %s)
#     """, (nic, company, action, front, back))
#     mysql.connection.commit()

#     return jsonify({"status": "success", "message": "Attendance recorded"})

# if __name__ == "__main__":
#     if not os.path.exists("uploads"):
#         os.makedirs("uploads")
#     app.run(debug=True)
