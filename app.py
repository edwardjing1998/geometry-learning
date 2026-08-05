import io
import os

from flask import Flask, jsonify, render_template, request, send_file

from geometry_diagrams import create_diagram


def create_app():
    app = Flask(__name__)

    @app.get("/")
    def home():
        return render_template("index.html")

    @app.get("/lesson")
    def lesson():
        return render_template("lesson.html")

    @app.get("/diagram/<int:step>.png")
    def diagram(step):
        if step not in range(1, 6):
            return jsonify(error="Step must be between 1 and 5."), 404
        image = io.BytesIO()
        create_diagram(step).savefig(image, format="png", dpi=150, bbox_inches="tight")
        image.seek(0)
        return send_file(image, mimetype="image/png", max_age=3600)

    @app.post("/api/check-answer")
    def check_answer():
        data = request.get_json(silent=True) or {}
        try:
            answer = float(data.get("answer"))
        except (TypeError, ValueError):
            return jsonify(correct=False, message="Enter a number from 0 to 180."), 400

        if answer == 60:
            return jsonify(correct=True, message="Correct! 55° + 65° + 60° = 180°.")
        return jsonify(
            correct=False,
            message="Try again. The three interior angles of a triangle total 180°.",
        )

    @app.get("/healthz")
    @app.get("/readyz")
    def health():
        return jsonify(status="ok")

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
