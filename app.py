from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def home():
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        if username == "admin" and password == "password":
            return """
            <!DOCTYPE html>
            <html lang="id">
            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <title>Dashboard - Flask Login Tiank</title>
                <style>
                    body { font-family: Arial, sans-serif; background: #f4f6f9; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
                    .card { background: #fff; padding: 32px; border-radius: 10px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); text-align: center; max-width: 400px; }
                    h2 { color: #16a34a; margin-bottom: 10px; }
                    a { display: inline-block; margin-top: 16px; text-decoration: none; color: #2563eb; }
                </style>
            </head>
            <body>
                <div class="card">
                    <h2>Login Berhasil!</h2>
                    <p>Selamat datang, <strong>admin</strong>.</p>
                    <a href="/login">Kembali ke Halaman Login</a>
                </div>
            </body>
            </html>
            """
        else:
            error = "Username atau password salah!"
    return render_template("login.html", error=error)

if __name__ == "__main__":
    app.run(debug=True)
