# ============================================
# CareerCraft - A Career Quiz App for Students
# Built with Python Flask
# ============================================

from flask import Flask, render_template, request

# Create the Flask application instance
app = Flask(__name__)

# -------------------------------------------
# Quiz Questions Data
# Each question has a prompt and 4 options.
# Each option maps to a career category:
#   T = Technology, A = Arts, S = Science, B = Business
# -------------------------------------------
QUESTIONS = [
    {
        "id": 1,
        "question": "What do you enjoy doing in your free time?",
        "options": [
            {"text": "Building apps or exploring gadgets", "category": "T"},
            {"text": "Drawing, painting, or writing stories", "category": "A"},
            {"text": "Doing science experiments or solving puzzles", "category": "S"},
            {"text": "Organizing events or selling things", "category": "B"},
        ],
    },
    {
        "id": 2,
        "question": "Which school subject do you like the most?",
        "options": [
            {"text": "Computer Science or Mathematics", "category": "T"},
            {"text": "Art, Music, or English Literature", "category": "A"},
            {"text": "Physics, Chemistry, or Biology", "category": "S"},
            {"text": "Economics or Business Studies", "category": "B"},
        ],
    },
    {
        "id": 3,
        "question": "How would your friends describe you?",
        "options": [
            {"text": "A problem-solver who loves tech", "category": "T"},
            {"text": "A creative person with big ideas", "category": "A"},
            {"text": "A curious mind who asks lots of questions", "category": "S"},
            {"text": "A natural leader and great communicator", "category": "B"},
        ],
    },
    {
        "id": 4,
        "question": "What kind of project excites you?",
        "options": [
            {"text": "Creating a website or a game", "category": "T"},
            {"text": "Designing a poster or making a short film", "category": "A"},
            {"text": "Building a model rocket or a robot", "category": "S"},
            {"text": "Starting a small business or a fundraiser", "category": "B"},
        ],
    },
    {
        "id": 5,
        "question": "Where would you love to work someday?",
        "options": [
            {"text": "A tech company like Google or Microsoft", "category": "T"},
            {"text": "A design studio or a movie set", "category": "A"},
            {"text": "A research lab or a hospital", "category": "S"},
            {"text": "A startup or a multinational corporation", "category": "B"},
        ],
    },
]

# -------------------------------------------
# Career Results Data
# Maps each category to a title, description,
# careers list, icon, and color theme.
# -------------------------------------------
RESULTS = {
    "T": {
        "title": "🚀 Technology Trailblazer",
        "description": "You have a natural talent for technology and problem-solving! "
        "You love building things with code and exploring how gadgets work. "
        "The tech world is full of exciting opportunities for you.",
        "careers": [
            "Software Developer",
            "Data Scientist",
            "Cybersecurity Analyst",
            "AI / ML Engineer",
            "Game Developer",
        ],
        "icon": "💻",
        "color": "#6C63FF",
    },
    "A": {
        "title": "🎨 Creative Visionary",
        "description": "Your imagination knows no bounds! You express yourself through art, "
        "design, and storytelling. The creative industry needs passionate "
        "people like you to shape culture and inspire others.",
        "careers": [
            "Graphic Designer",
            "Film Director",
            "Content Writer",
            "UI/UX Designer",
            "Animator",
        ],
        "icon": "🎭",
        "color": "#FF6584",
    },
    "S": {
        "title": "🔬 Science Explorer",
        "description": "Your curiosity drives you to understand how the world works! "
        "You love experiments, discoveries, and pushing the boundaries "
        "of human knowledge. Science needs minds like yours.",
        "careers": [
            "Research Scientist",
            "Doctor / Surgeon",
            "Environmental Engineer",
            "Biotechnologist",
            "Astronomer",
        ],
        "icon": "🧪",
        "color": "#00C9A7",
    },
    "B": {
        "title": "📈 Business Leader",
        "description": "You're a born leader with a knack for strategy and communication! "
        "You love organizing, planning, and turning ideas into action. "
        "The business world is your playground.",
        "careers": [
            "Entrepreneur",
            "Marketing Manager",
            "Financial Analyst",
            "Management Consultant",
            "Product Manager",
        ],
        "icon": "💼",
        "color": "#FFA62B",
    },
}


# -------------------------------------------
# Route: Home Page
# -------------------------------------------
@app.route("/")
def home():
    """Render the home / landing page."""
    return render_template("index.html")


# -------------------------------------------
# Route: Quiz Page
# -------------------------------------------
@app.route("/quiz")
def quiz():
    """Render the quiz page with all questions."""
    return render_template("quiz.html", questions=QUESTIONS)


# -------------------------------------------
# Route: Result Page (handles quiz submission)
# -------------------------------------------
@app.route("/result", methods=["POST"])
def result():
    """
    Process the quiz answers and determine the
    career category with the highest score.
    """
    # Count how many times each category was chosen
    scores = {"T": 0, "A": 0, "S": 0, "B": 0}

    for q in QUESTIONS:
        # Get the answer for each question from the form
        answer = request.form.get(f"q{q['id']}")
        if answer and answer in scores:
            scores[answer] += 1

    # Find the category with the highest score
    top_category = max(scores, key=scores.get)

    # Get the result data for that category
    result_data = RESULTS[top_category]

    return render_template("result.html", result=result_data, scores=scores)


# -------------------------------------------
# Run the app in debug mode
# -------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
