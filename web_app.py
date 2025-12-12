from flask import Flask, request, session, jsonify, render_template_string
import secrets, random

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# Game config
FIXED_STEPS = 10
STEP_START_MULT = 1.2
STEP_GROW = 1.2
STEP_SURVIVAL_ODDS = 0.7

def make_pads():
    pads = []
    cur = STEP_START_MULT
    for _ in range(FIXED_STEPS):
        pads.append(round(cur, 4))
        cur *= STEP_GROW
    return pads

PADS = make_pads()
