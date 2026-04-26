# ============================================
# CareerCraft - A Career Quiz App for Students
# Built with Python Flask
# ============================================

from flask import Flask, render_template, request, abort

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
# Career Roadmaps Data
# Each category has a title, icon, color,
# a subtitle, and a list of steps.
# Each step has a title, description (AI-enhanced),
# and a tip for the student.
# -------------------------------------------
ROADMAPS = {
    "T": {
        "title": "Technology Trailblazer",
        "subtitle": "Your step-by-step journey into the world of technology",
        "icon": "💻",
        "color": "#6C63FF",
        "steps": [
            {
                "title": "Choose PCM in 11th Grade",
                "description": "Select Physics, Chemistry, and Mathematics as your core subjects. "
                "Mathematics builds your logical thinking, while Physics helps you understand "
                "how systems work — both are essential for any tech career.",
                "tip": "Also opt for Computer Science or Informatics Practices as an elective!",
            },
            {
                "title": "Build Strong Programming Fundamentals",
                "description": "Start learning a beginner-friendly language like Python or JavaScript. "
                "Practice on platforms like HackerRank, LeetCode, or freeCodeCamp. "
                "Focus on understanding logic, not memorizing syntax.",
                "tip": "Try building small projects — a calculator, a to-do app, or a personal website.",
            },
            {
                "title": "Prepare for Competitive Exams (JEE / State CET)",
                "description": "If you're aiming for top engineering colleges like IITs or NITs, start JEE preparation. "
                "Join a coaching institute or use free resources like NPTEL and Khan Academy. "
                "Consistent practice and mock tests are the key to cracking these exams.",
                "tip": "Don't neglect your board exams — many colleges consider 12th marks too.",
            },
            {
                "title": "Join B.Tech / B.E. in Computer Science",
                "description": "Enroll in a Bachelor of Technology program in Computer Science, IT, or a related field. "
                "During college, focus on Data Structures & Algorithms, Operating Systems, "
                "Databases, and Software Engineering.",
                "tip": "Participate in hackathons, coding contests, and open-source contributions.",
            },
            {
                "title": "Specialize & Build a Portfolio",
                "description": "Choose a specialization — Web Development, AI/ML, Cybersecurity, Cloud Computing, "
                "or Mobile Development. Build real-world projects and host them on GitHub. "
                "A strong portfolio speaks louder than a perfect GPA.",
                "tip": "Contribute to open-source projects and start a tech blog to stand out.",
            },
            {
                "title": "Land Internships & Your First Job",
                "description": "Apply for internships starting in your 2nd year. Platforms like LinkedIn, "
                "Internshala, and AngelList are great for finding opportunities. "
                "Prepare for technical interviews with DSA practice and system design basics.",
                "tip": "Networking matters — attend tech meetups, conferences, and connect on LinkedIn.",
            },
        ],
    },
    "S": {
        "title": "Medical Professional",
        "subtitle": "Your step-by-step journey into the world of medicine & science",
        "icon": "🩺",
        "color": "#00C9A7",
        "steps": [
            {
                "title": "Choose PCB in 11th Grade",
                "description": "Select Physics, Chemistry, and Biology as your core subjects. "
                "Biology is the foundation of medical science, while Chemistry helps you "
                "understand drugs, reactions, and biochemistry essential for medicine.",
                "tip": "Pay extra attention to NCERT textbooks — NEET questions come directly from them.",
            },
            {
                "title": "Prepare for NEET UG",
                "description": "The National Eligibility cum Entrance Test (NEET) is the gateway to medical colleges in India. "
                "Start early preparation with a structured study plan. Focus on Biology (highest weightage), "
                "followed by Chemistry and Physics.",
                "tip": "Solve previous year papers and take weekly mock tests to track progress.",
            },
            {
                "title": "Secure Admission in MBBS / BDS",
                "description": "Based on your NEET score, apply for MBBS (medicine) or BDS (dental) programs. "
                "Government colleges offer affordable education. The MBBS course is 5.5 years including "
                "a 1-year internship where you gain hands-on clinical experience.",
                "tip": "Consider AIIMS and JIPMER for top-tier medical education with minimal fees.",
            },
            {
                "title": "Complete Internship & Gain Clinical Experience",
                "description": "During your final year, you'll do a compulsory rotating internship across departments — "
                "surgery, medicine, pediatrics, gynecology, and more. This is where textbook knowledge "
                "meets real patient care.",
                "tip": "Keep a clinical journal — documenting cases helps during PG entrance prep.",
            },
            {
                "title": "Pursue MD / MS Specialization",
                "description": "After MBBS, appear for NEET PG to specialize. Choose from branches like "
                "Cardiology, Orthopedics, Dermatology, Radiology, Neurology, and more. "
                "Specialization takes 3 additional years and opens doors to advanced practice.",
                "tip": "Research-oriented students can also explore MD in Pharmacology or Pathology.",
            },
            {
                "title": "Practice, Research, or Teach",
                "description": "Start your career as a specialist doctor in hospitals, open your own clinic, "
                "pursue super-specialization (DM/MCh), or enter medical research and academia. "
                "The medical field offers lifelong learning and deeply rewarding career paths.",
                "tip": "Stay updated with medical journals and attend national conferences.",
            },
        ],
    },
    "A": {
        "title": "Creative Visionary",
        "subtitle": "Your step-by-step journey into the world of arts & creativity",
        "icon": "🎨",
        "color": "#FF6584",
        "steps": [
            {
                "title": "Explore Your Creative Interests",
                "description": "Start exploring different art forms — drawing, painting, digital art, photography, "
                "writing, filmmaking, music, or graphic design. Take free online courses on Skillshare "
                "or YouTube to discover what excites you most.",
                "tip": "Maintain a creative journal or sketchbook to document your ideas daily.",
            },
            {
                "title": "Choose Arts / Humanities in 11th Grade",
                "description": "Select subjects like Fine Arts, English Literature, Psychology, History, or Media Studies. "
                "These subjects sharpen your critical thinking, storytelling ability, and cultural awareness — "
                "all essential for a creative career.",
                "tip": "Even if you choose Science or Commerce, you can pursue arts — keep practicing your craft!",
            },
            {
                "title": "Build a Portfolio & Online Presence",
                "description": "Create a portfolio showcasing your best work. Use platforms like Behance, Dribbble, "
                "or a personal website. Start sharing your work on Instagram or YouTube. "
                "A strong portfolio is your ticket to design schools and creative jobs.",
                "tip": "Quality over quantity — 10 polished pieces beat 100 rough drafts.",
            },
            {
                "title": "Pursue a Creative Degree or Diploma",
                "description": "Enroll in programs like B.Des (Design), BFA (Fine Arts), B.A. in Film/Media, "
                "or specialized diploma courses from NID, NIFT, FTII, or Srishti. "
                "International options include Parsons, RISD, and Central Saint Martins.",
                "tip": "Many top design schools have entrance exams — prepare with mock tests and portfolio reviews.",
            },
            {
                "title": "Gain Real-World Experience",
                "description": "Intern at design studios, advertising agencies, media houses, or production companies. "
                "Freelance projects are also great for building experience and earning while learning. "
                "Platforms like Fiverr and Upwork can help you get started.",
                "tip": "Collaborate with other creatives — teamwork skills are vital in the creative industry.",
            },
            {
                "title": "Launch Your Creative Career",
                "description": "Become a Graphic Designer, UI/UX Designer, Content Creator, Film Director, Animator, "
                "Art Director, or start your own creative studio. The creative industry values originality "
                "and a unique voice — so keep creating and evolving.",
                "tip": "Never stop learning — take advanced courses, attend workshops, and study trends.",
            },
        ],
    },
    "B": {
        "title": "Business Leader",
        "subtitle": "Your step-by-step journey into the world of business & entrepreneurship",
        "icon": "📈",
        "color": "#FFA62B",
        "steps": [
            {
                "title": "Choose Commerce in 11th Grade",
                "description": "Select subjects like Accountancy, Business Studies, Economics, and Mathematics. "
                "These subjects build your understanding of markets, money management, and business operations — "
                "the building blocks of any business career.",
                "tip": "Mathematics is optional but highly recommended — it opens doors to B.Com (Hons) and MBA.",
            },
            {
                "title": "Develop Business Awareness Early",
                "description": "Start reading business news (Economic Times, Mint), follow entrepreneurs on LinkedIn, "
                "and listen to business podcasts. Understanding real-world markets and business models "
                "gives you a huge advantage over your peers.",
                "tip": "Try starting a small venture — even selling handmade products online counts as experience!",
            },
            {
                "title": "Pursue B.Com / BBA / B.A. Economics",
                "description": "Enroll in a Bachelor's program in Commerce, Business Administration, or Economics. "
                "Top colleges include SRCC, Christ University, St. Xavier's, and Symbiosis. "
                "Focus on internships and case study competitions during college.",
                "tip": "Join the entrepreneurship or finance club — campus activities build your network.",
            },
            {
                "title": "Gain Professional Certifications",
                "description": "Complement your degree with certifications like CA (Chartered Accountant), "
                "CFA (Chartered Financial Analyst), Digital Marketing certifications, or "
                "courses in Data Analytics and Financial Modeling from platforms like Coursera.",
                "tip": "Even one strong certification can make your resume stand out in job applications.",
            },
            {
                "title": "Get an MBA or Start Your Venture",
                "description": "Prepare for CAT / GMAT and aim for top B-schools like IIMs, ISB, or international schools. "
                "An MBA sharpens your leadership, strategy, and management skills. "
                "Alternatively, if you have a business idea, this is the time to take the leap!",
                "tip": "MBA is not mandatory — many successful entrepreneurs never got one. Choose your path wisely.",
            },
            {
                "title": "Rise in Corporate or Build Your Empire",
                "description": "Join as a Management Trainee, Consultant, Financial Analyst, or Marketing Manager. "
                "Or launch your startup with a solid business plan. Whether you climb the corporate ladder "
                "or build your own company — leadership, resilience, and continuous learning are your best tools.",
                "tip": "Find a mentor — the right guidance can accelerate your career by years.",
            },
        ],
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
# Route: Roadmap Landing (Category Selector)
# -------------------------------------------
@app.route("/roadmap", strict_slashes=False)
def roadmap():
    """Render the roadmap category selector page."""
    categories = []
    for key, data in ROADMAPS.items():
        categories.append({
            "key": key,
            "title": data["title"],
            "subtitle": data["subtitle"],
            "icon": data["icon"],
            "color": data["color"],
        })
    return render_template("roadmap.html", categories=categories)


# -------------------------------------------
# Route: Roadmap Detail (Step-by-Step Guide)
# -------------------------------------------
@app.route("/roadmap/<category>")
def roadmap_detail(category):
    """Render the roadmap detail page for a specific career category."""
    category = category.upper()
    if category not in ROADMAPS:
        abort(404)
    roadmap_data = ROADMAPS[category]
    return render_template(
        "roadmap_detail.html",
        roadmap=roadmap_data,
        category=category,
    )


# -------------------------------------------
# Run the app in debug mode
# -------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
