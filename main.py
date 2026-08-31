from flask import Flask, request, render_template_string, redirect
from endpoints import api_bp
from ddgs import DDGS
import random

app = Flask(__name__)
app.register_blueprint(api_bp)
