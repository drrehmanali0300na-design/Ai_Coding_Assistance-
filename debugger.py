# ==========================================================
# CodePilot AI
# debugger.py
# Version 2.0
# ==========================================================

import re


class Debugger:

    def __init__(self):

        self.name = "CodePilot AI Debugger"

    # ======================================================
    # Main Debug Function
    # ======================================================

    def analyze(self, code):

        report = {

            "success": True,

            "errors": [],

            "warnings": [],

            "suggestions": []

        }

        if not code.strip():

            report["success"] = False

            report["errors"].append(

                "No code provided."

            )

            return report

        self.check_brackets(code, report)

        self.check_semicolon(code, report)

        self.check_console(code, report)

        self.check_tabs(code, report)

        self.check_long_lines(code, report)

        self.check_trailing_spaces(code, report)

        return report

    # ======================================================
    # Brackets
    # ======================================================

    def check_brackets(self, code, report):

        if code.count("{") != code.count("}"):

            report["errors"].append(

                "Curly brackets are not balanced."

            )

        if code.count("(") != code.count(")"):

            report["errors"].append(

                "Round brackets are not balanced."

            )

        if code.count("[") != code.count("]"):

            report["errors"].append(

                "Square brackets are not balanced."

            )

    # ======================================================
    # Missing Semicolon
    # ======================================================

    def check_semicolon(self, code, report):

        lines = code.splitlines()

        for number, line in enumerate(lines, start=1):

            text = line.strip()

            if (

                text

                and

                not text.startswith("//")

                and

                "=" in text

                and

                not text.endswith(";")

                and

                not text.endswith("{")

                and

                not text.endswith("}")

            ):

                report["warnings"].append(

                    f"Line {number}: Possible missing semicolon."

                )

    # ======================================================
    # Console.log
    # ======================================================

    def check_console(self, code, report):

        if "console.log(" in code:

            report["suggestions"].append(

                "Remove console.log() before production."

            )

    # ======================================================
    # Tabs
    # ======================================================

    def check_tabs(self, code, report):

        if "\t" in code:

            report["suggestions"].append(

                "Replace tabs with spaces for consistent formatting."

            )

    # ======================================================
    # Long Lines
    # ======================================================

    def check_long_lines(self, code, report):

        lines = code.splitlines()

        for number, line in enumerate(lines, start=1):

            if len(line) > 120:

                report["warnings"].append(

                    f"Line {number}: Very long line."

                )

    # ======================================================
    # Trailing Spaces
    # ======================================================

    def check_trailing_spaces(self, code, report):

        lines = code.splitlines()

        for number, line in enumerate(lines, start=1):

            if line.endswith(" "):

                report["suggestions"].append(

                    f"Line {number}: Remove trailing spaces."

                )

    # ======================================================
    # Score
    # ======================================================

    def quality_score(self, report):

        score = 100

        score -= len(report["errors"]) * 20

        score -= len(report["warnings"]) * 5

        if score < 0:

            score = 0

        return score


debugger = Debugger()