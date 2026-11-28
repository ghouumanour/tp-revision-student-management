from flask import Flask, render_template, request
from student_manager import (calculate_average, get_mention,
                             is_admitted, validate_grades)

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    if request.method == "POST":
        raw = request.form.get("notes", "").strip()
        if not raw:
            error = "Erreur : veuillez saisir des notes."
        else:
            try:
                grades = [float(x.strip()) for x in raw.split(",")]
                if not validate_grades(grades):
                    error = "Erreur : notes invalides (entre 0 et 20)."
                else:
                    avg = calculate_average(grades)
                    result = {
                        "average": avg,
                        "mention": get_mention(avg),
                        "admitted": "Admis" if is_admitted(avg) else "Non admis",
                    }
            except ValueError:
                error = "Erreur : format de notes invalide."
    return render_template("index.html", result=result, error=error)


if __name__ == "__main__":
    app.run(debug=False)