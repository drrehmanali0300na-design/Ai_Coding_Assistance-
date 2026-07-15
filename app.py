# ==========================================================
# CodePilot AI
# app.py
# Final Version 3.0
# ==========================================================

from flask import Flask
from flask import request
from flask import jsonify
from flask import send_from_directory

from flask_cors import CORS

import os
import json
import logging
from datetime import datetime

# ==========================================================
# AI Modules
# ==========================================================

from ai_engine import ai

# Future Modules

# from code_generator import generator
# from debugger import debugger
# from explainer import explainer
# from review import reviewer

# ==========================================================
# Flask App
# ==========================================================

app = Flask(

    __name__,

    static_folder="static",

    static_url_path=""

)

CORS(app)

# ==========================================================
# Project Information
# ==========================================================

PROJECT_NAME = "CodePilot AI"

VERSION = "3.0"

AUTHOR = "Abdul Rehman"

# ==========================================================
# Folder Structure
# ==========================================================

UPLOAD_FOLDER = "uploads"

GENERATED_FOLDER = "generated"

LOG_FOLDER = "logs"

DATABASE_FOLDER = "database"

os.makedirs(

    UPLOAD_FOLDER,

    exist_ok=True

)

os.makedirs(

    GENERATED_FOLDER,

    exist_ok=True

)

os.makedirs(

    LOG_FOLDER,

    exist_ok=True

)

os.makedirs(

    DATABASE_FOLDER,

    exist_ok=True

)

# ==========================================================
# Logging
# ==========================================================

logging.basicConfig(

    filename=os.path.join(

        LOG_FOLDER,

        "server.log"

    ),

    level=logging.INFO,

    format="%(asctime)s | %(levelname)s | %(message)s"

)

# ==========================================================
# Knowledge File
# ==========================================================

KNOWLEDGE_FILE = "knowledge.json"

if not os.path.exists(

    KNOWLEDGE_FILE

):

    with open(

        KNOWLEDGE_FILE,

        "w"

    ) as file:

        json.dump(

            {},

            file,

            indent=4

        )

# ==========================================================
# Helper Functions
# ==========================================================

def success(data):

    return jsonify({

        "success":True,

        "time":datetime.now().strftime(

            "%d-%m-%Y %H:%M:%S"

        ),

        **data

    })



def failed(message,status=400):

    return jsonify({

        "success":False,

        "message":message,

        "time":datetime.now().strftime(

            "%d-%m-%Y %H:%M:%S"

        )

    }),status

# ==========================================================
# Home
# ==========================================================

@app.route("/")

def home():

    return send_from_directory(

        app.static_folder,

        "Coding.html"

    )

# ==========================================================
# Health
# ==========================================================

@app.route("/health")

def health():

    return success({

        "project":PROJECT_NAME,

        "version":VERSION,

        "status":"Running"

    })

# ==========================================================
# System Information
# ==========================================================

@app.route("/system")

def system():

    return success(

        ai.system_info()

    )

# ==========================================================
# AI Chat
# ==========================================================

@app.route(

    "/chat",

    methods=["POST"]

)

def chat():

    data=request.get_json()

    if not data:

        return failed(

            "No JSON Data."

        )

    message=data.get(

        "message",

        ""

    ).strip()

    if message=="":

        return failed(

            "Message is empty."

        )

    reply=ai.chat(

        message

    )

    logging.info(

        f"CHAT : {message}"

    )

    return success({

        "reply":reply

    })

# ==========================================================
# Code Generator
# ==========================================================

@app.route(

    "/generate",

    methods=["POST"]

)

def generate():

    data=request.get_json()

    if not data:

        return failed(

            "No JSON Data."

        )

    language=data.get(

        "language",

        ""

    )

    prompt=data.get(

        "prompt",

        ""

    )

    if language=="":

        return failed(

            "Language Missing."

        )

    if prompt=="":

        return failed(

            "Prompt Missing."

        )

    code=ai.generate_code(

        language,

        prompt

    )

    return success({

        "language":language,

        "generated_code":code

    })
# ==========================================================
# Debug API
# ==========================================================

@app.route(

    "/debug",

    methods=["POST"]

)

def debug():

    data = request.get_json()

    if not data:

        return failed(

            "No JSON Data."

        )

    code = data.get(

        "code",

        ""

    )

    result = ai.debug_code(

        code

    )

    logging.info(

        "Debug API Called"

    )

    return success({

        "report": result

    })


# ==========================================================
# Explain Code API
# ==========================================================

@app.route(

    "/explain",

    methods=["POST"]

)

def explain():

    data = request.get_json()

    if not data:

        return failed(

            "No JSON Data."

        )

    code = data.get(

        "code",

        ""

    )

    explanation = ai.explain_code(

        code

    )

    logging.info(

        "Explain API Called"

    )

    return success({

        "explanation": explanation

    })


# ==========================================================
# Project Review API
# ==========================================================

@app.route(

    "/review",

    methods=["POST"]

)

def review():

    data = request.get_json()

    if not data:

        return failed(

            "No JSON Data."

        )

    project = data.get(

        "project",

        ""

    )

    return success({

        "project": project,

        "review":

        "Project review module will be connected in Phase 5."

    })


# ==========================================================
# README Generator API
# ==========================================================

@app.route(

    "/readme",

    methods=["POST"]

)

def readme():

    data = request.get_json()

    if not data:

        return failed(

            "No JSON Data."

        )

    project = data.get(

        "project",

        "My Project"

    )

    readme_text = f"""

# {project}

Generated by CodePilot AI

## Features

- AI Chat

- Code Generator

- Debugger

- Explain Code

"""

    return success({

        "readme": readme_text

    })


# ==========================================================
# Upload API
# ==========================================================

@app.route(

    "/upload",

    methods=["POST"]

)

def upload():

    if "file" not in request.files:

        return failed(

            "No File Selected."

        )

    file = request.files["file"]

    if file.filename == "":

        return failed(

            "Empty Filename."

        )

    save_path = os.path.join(

        UPLOAD_FOLDER,

        file.filename

    )

    file.save(

        save_path

    )

    logging.info(

        f"Uploaded : {file.filename}"

    )

    return success({

        "filename": file.filename,

        "path": save_path

    })


# ==========================================================
# AI Information
# ==========================================================

@app.route(

    "/about"

)

def about():

    return success({

        "project": PROJECT_NAME,

        "version": VERSION,

        "author": AUTHOR,

        "engine": "CodePilot AI Engine"

    })


# ==========================================================
# Error Handlers
# ==========================================================

@app.errorhandler(404)

def page_not_found(error):

    return failed(

        "404 - Page Not Found",

        404

    )


@app.errorhandler(500)

def server_error(error):

    logging.error(

        str(error)

    )

    return failed(

        "500 - Internal Server Error",

        500

    )


# ==========================================================
# Run Server
# ==========================================================

if __name__ == "__main__":

    print("=" * 60)

    print("🚀 CodePilot AI")

    print("=" * 60)

    print(f"Project : {PROJECT_NAME}")

    print(f"Version : {VERSION}")

    print(f"Author  : {AUTHOR}")

    print("=" * 60)

    print("🌐 Local Server")

    print("http://127.0.0.1:5000")

    print("=" * 60)

    logging.info(

        "Server Started"

    )

    app.run(

        host="0.0.0.0",

        port=5000,

        debug=True

    )