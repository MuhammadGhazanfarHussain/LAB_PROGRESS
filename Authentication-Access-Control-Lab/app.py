from flask import Flask, request
from flask_bcrypt import Bcrypt

app = Flask(__name__)
bcrypt = Bcrypt(app)


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or not password:
            return "Both fields are required!", 400

        password_hash = bcrypt.generate_password_hash(password).decode("utf-8")

        # Learning stage: the hash is generated but is not saved to a database yet.
        # Never store or log the original plaintext password.
        return f"Password hashed successfully for {username}!"

    return """
    <h1>Create Account</h1>

    <form method="POST">
        <label>Username:</label>
        <input type="text" name="username" required>

        <br><br>

        <label>Password:</label>
        <input type="password" name="password" required>

        <br><br>

        <button type="submit">Register</button>
    </form>
    """


if __name__ == "__main__":
    # Local learning only. Do not expose the debug server to a network.
    app.run(debug=True)
