from flask import Flask, request, session, jsonify, render_template_string
import secrets, random

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# Game config
FIXED_STEPS = 10
STEP_START_MULT = 1.2
STEP_GROW = 1.2
STEP_SURVIVAL_ODDS = 0.7

