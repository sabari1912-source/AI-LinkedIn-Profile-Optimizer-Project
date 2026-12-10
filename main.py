
import re
import nltk
import pandas as pd

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer


# Download required NLTK resources
nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)


class LinkedInProfileOptimizer:

    def __init__(self):

        self.stop_words = set(stopwords.words('english'))
        self.lemmatizer = WordNetLemmatizer()

        self.industry_keywords = {
            "AI & Data Science": [
                "artificial intelligence",
                "machine learning",
                "data science",
                "deep learning",
                "python",
                "data analysis",
                "tensorflow"
            ],

            "Software Development": [
                "python",
                "java",
                "javascript",
                "html",
                "css",
                "sql",
                "software development"
            ],

            "Cybersecurity": [
                "cybersecurity",
                "network security",
                "cryptography",
                "ethical hacking"
            ]
        }

        self.skill_database = [
            "python",
            "java",
            "sql",
            "machine learning",
            "deep learning",
            "data analysis",
            "tensorflow",
            "communication",
            "teamwork",
            "leadership"
        ]

    def preprocess_text(self, text):

        text = text.lower()
        text = re.sub(r'[^a-zA-Z\s]', '', text)

        words = text.split()

        words = [
            self.lemmatizer.lemmatize(word)
            for word in words
            if word not in self.stop_words
        ]

        return ' '.join(words)

    def calculate_completeness(self, profile):

        checks = {
            "Headline": bool(profile["headline"]),
            "Summary": len(profile["summary"]) >= 100,
            "Experience": bool(profile["experience"]),
            "Education": bool(profile["education"]),
            "Skills": len(profile["skills"]) >= 5,
            "Certifications": bool(profile["certifications"])
        }

        completed = sum(checks.values())

        completeness = round(
            (completed / len(checks)) * 100, 1
        )

        return completeness, checks

    def extract_keywords(self, profile):

        text = (
            profile["headline"] + " " +
            profile["summary"]
        ).lower()

        found_keywords = []

        for industry, keywords in self.industry_keywords.items():

            for keyword in keywords:

                if keyword in text:

                    found_keywords.append({
                        "keyword": keyword,
                        "industry": industry
                    })

        return found_keywords

    def identify_missing_skills(self, profile):

        current_skills = [
            skill.lower() for skill in profile["skills"]
        ]

        missing = [
            skill for skill in self.skill_database
            if skill not in current_skills
        ]

        return missing

    def generate_recommendations(self, profile, completeness):

        recommendations = []

        if not profile["headline"]:
            recommendations.append(
                "Add a professional LinkedIn headline."
            )

        if len(profile["summary"]) < 100:
            recommendations.append(
                "Improve your LinkedIn summary with skills and achievements."
            )

        if not profile["experience"]:
            recommendations.append(
                "Add your professional or internship experience."
            )

        if len(profile["skills"]) < 5:
            recommendations.append(
                "Add at least five relevant technical skills."
            )

        if not profile["certifications"]:
            recommendations.append(
                "Add relevant professional certifications."
            )

        if completeness < 60:
            recommendations.append(
                "Your profile needs significant improvement."
            )

        elif completeness < 100:
            recommendations.append(
                "Improve the remaining incomplete sections."
            )

        else:
            recommendations.append(
                "Excellent! Keep your profile updated."
            )

        return recommendations

    def calculate_overall_score(
        self, completeness, keywords, profile
    ):

        score = completeness * 0.7

        keyword_bonus = min(len(keywords) * 2, 15)

        score += keyword_bonus

        if len(profile["skills"]) >= 5:
            score += 10

        if profile["experience"]:
            score += 5

        return min(round(score, 1), 100)

    def generate_headline(self, profile):

        suggestions = []

        if profile["skills"]:

            skill = profile["skills"][0]

            suggestions.append(
                f"AI & Data Science Student | {skill} Enthusiast"
            )

            suggestions.append(
                f"Aspiring Professional | {skill} | Technology"
            )

            suggestions.append(
                f"Passionate Learner | {skill} | Problem Solving"
            )

        return suggestions

    def analyze_profile(self, profile):

        completeness, checks = self.calculate_completeness(
            profile
        )

        keywords = self.extract_keywords(profile)

        missing_skills = self.identify_missing_skills(
            profile
        )

        recommendations = self.generate_recommendations(
            profile, completeness
        )

        overall_score = self.calculate_overall_score(
            completeness, keywords, profile
        )

        headlines = self.generate_headline(profile)

        # Pandas profile section analysis
        df = pd.DataFrame(
            list(checks.items()),
            columns=["Profile Section", "Completed"]
        )

        return {
            "completeness": completeness,
            "checks": checks,
            "dataframe": df,
            "keywords": keywords,
            "missing_skills": missing_skills,
            "recommendations": recommendations,
            "overall_score": overall_score,
            "headlines": headlines
        }


# Run terminal version only when main.py is executed directly

if __name__ == "__main__":

    optimizer = LinkedInProfileOptimizer()

    print("\nAI LINKEDIN PROFILE OPTIMIZER")

    name = input("\nEnter Your Name: ")
    headline = input("Enter Your Headline: ")
    summary = input("Enter Your Summary: ")

    skills = input("Enter Skills separated by commas: ")
    skills = [
        s.strip() for s in skills.split(",") if s.strip()
    ]

    experience = input("Enter Experience (or None): ")
    education = input("Enter Education (or None): ")
    certifications = input("Enter Certifications (or None): ")

    profile = {
        "name": name,
        "headline": headline,
        "summary": summary,
        "skills": skills,
        "experience": [] if experience.lower() == "none" else [experience],
        "education": [] if education.lower() == "none" else [education],
        "certifications": [] if certifications.lower() == "none" else [certifications]
    }

    result = optimizer.analyze_profile(profile)

    print("\nPROFILE COMPLETENESS:", result["completeness"], "%")
    print("OVERALL SCORE:", result["overall_score"], "/100")

    print("\nKEYWORDS FOUND:")
    for item in result["keywords"]:
        print("-", item["keyword"])

    print("\nMISSING SKILLS:")
    for skill in result["missing_skills"]:
        print("-", skill)

    print("\nRECOMMENDATIONS:")
    for recommendation in result["recommendations"]:
        print("-", recommendation)
