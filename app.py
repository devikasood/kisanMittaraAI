from flask import Flask, redirect, url_for
from api.routes import api_bp
from web.routes import web_bp

app = Flask(__name__)

# Register blueprints
app.register_blueprint(api_bp, url_prefix="/api")
app.register_blueprint(web_bp, url_prefix="/web")

# Root "/" → chatbot home
@app.route("/")
def index():
    return redirect(url_for("web.home"))

if __name__ == "__main__":
    app.run(debug=True)
