# ==========================================================
# CodePilot AI
# ai_engine.py
# Final Version 3.0
# ==========================================================

import json
import os
from datetime import datetime

from code_generator import generator
from debugger import debugger

# Future Modules
# from explainer import explainer
# from reviewer import reviewer

# ==========================================================
# Knowledge File
# ==========================================================

KNOWLEDGE_FILE = "knowledge.json"

# ==========================================================
# AI Engine
# ==========================================================

class AIEngine:

    def __init__(self):

        self.name = "CodePilot AI"

        self.version = "3.0"

        self.author = "Abdul Rehman"

        self.model = "CodePilot Core"

        self.languages = [

            "HTML",

            "CSS",

            "JavaScript",

            "Python",

            "React",

            "SQL",

            "C++",

            "Java"

        ]

        self.load_knowledge()

    # ======================================================
    # Load Knowledge
    # ======================================================

    def load_knowledge(self):

        if not os.path.exists(KNOWLEDGE_FILE):

            with open(

                KNOWLEDGE_FILE,

                "w"

            ) as file:

                json.dump(

                    {},

                    file,

                    indent=4

                )

        with open(

            KNOWLEDGE_FILE,

            "r"

        ) as file:

            self.knowledge = json.load(file)

    # ======================================================
    # Save Knowledge
    # ======================================================

    def save_knowledge(self):

        with open(

            KNOWLEDGE_FILE,

            "w"

        ) as file:

            json.dump(

                self.knowledge,

                file,

                indent=4

            )

    # ======================================================
    # AI Chat
    # ======================================================

    def chat(self, message):

        message = message.lower().strip()

        if message == "":

            return "Please type a message."

        greetings = [

            "hi",

            "hello",

            "hey",

            "assalamualaikum"

        ]

        if message in greetings:

            return (

                "👋 Hello Abdul Rehman!\n\n"

                "I am CodePilot AI.\n"

                "How can I help you today?"

            )

        if "html" in message:

            return (

                "HTML is the foundation of every webpage."

            )

        if "css" in message:

            return (

                "CSS controls the design and layout of webpages."

            )

        if "javascript" in message:

            return (

                "JavaScript adds interactivity to websites."

            )

        if "python" in message:

            return (

                "Python is one of the best languages "

                "for AI, Automation and Web Development."

            )

        return (

            "I understand your message.\n\n"

            "In the next version I will answer "

            "using a real AI model."

        )

    # ======================================================
    # Generate Code
    # ======================================================

    def generate_code(

        self,

        language,

        prompt

    ):

        return generator.generate(

            language,

            prompt

        )

    # ======================================================
    # Debug Code
    # ======================================================

    def debug_code(

        self,

        code

    ):

        report = debugger.analyze(

            code

        )

        report["score"] = debugger.quality_score(

            report

        )

        return report