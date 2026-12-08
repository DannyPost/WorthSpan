from flask import Flask, render_template
import os

def create_app(test_config = None):
    app = Flask(__name__)

    if test_config is not None:
        app.config.from_mapping(test_config)

    @app.get("/")
    def home():
        return render_template("home.html")
    
    return app
    