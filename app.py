
from flask import Flask, render_template, request
from main import LinkedInProfileOptimizer

app = Flask(__name__)

optimizer = LinkedInProfileOptimizer()


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():

    profile = {
        "name": request.form.get("name", ""),
        "headline": request.form.get("headline", ""),
        "summary": request.form.get("summary", ""),

        "skills": [
            s.strip()
            for s in request.form.get("skills", "").split(",")
            if s.strip()
        ],

        "experience": [
            request.form.get("experience", "")
        ] if request.form.get("experience", "").strip() else [],

        "education": [
            request.form.get("education", "")
        ] if request.form.get("education", "").strip() else [],

        "certifications": [
            request.form.get("certifications", "")
        ] if request.form.get("certifications", "").strip() else []
    }

    result = optimizer.analyze_profile(profile)

    return render_template(
        'result.html',
        profile=profile,
        result=result
    )


if __name__ == '__main__':
    app.run(debug=True)
