from flask import Flask, session, redirect, render_template, request, flash

app = Flask(__name__)
app.secret_key = 'hellosecret'

@app.route("/")
def index():
    return "Home <a href='/login'>Login</a> | <a href='/dashboard'>Dashboard</a>"

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form.get("username")
        pwd = request.form.get("password")
        if user == "admin" and pwd == "123":
            session["admin"] = True
            print("Session set:", dict(session))
            return redirect("/dashboard")
        flash("Wrong login")
        return redirect("/login")
    return '''
    <form method="post">
        <input name="username">
        <input name="password" type="password">
        <button>Login</button>
    </form>
    '''

@app.route("/dashboard")
def dashboard():
    print("Dashboard sees session:", dict(session))
    if not session.get("admin"):
        return redirect("/login")
    return "Welcome Admin <a href='/logout'>Logout</a>"

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
