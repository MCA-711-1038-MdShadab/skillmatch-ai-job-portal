from flask import Flask, render_template, request, redirect, session
import mysql.connector
from PyPDF2 import PdfReader
import requests

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)
app.secret_key = "secret_Key"

# Database connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Mysql_Password",
    database="job_portal"
)

cursor = db.cursor()

# Home Page
@app.route("/")
def home():
    return render_template("index.html")

# Test DB
@app.route("/testdb")
def testdb():
    cursor.execute("SELECT * FROM users")
    data = cursor.fetchall()
    return str(data)

# AI matching
def calculate_match(resume_text, job_text):

    documents = [resume_text, job_text]

    tfidf = TfidfVectorizer()

    matrix = tfidf.fit_transform(documents)

    similarity = cosine_similarity(matrix[0:1], matrix[1:2])

    score = similarity[0][0]

    return int(score * 100)

    

# Register
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")

        # Check Existing Email
        check_query = """
        SELECT * FROM users
        WHERE email=%s
        """

        cursor.execute(check_query, (email,))

        existing_user = cursor.fetchone()

        # If email already exists
        if existing_user:

            return render_template(
                "already_registered.html"
)

        # Insert User
        query = """
        INSERT INTO users(name, email, password)
        VALUES(%s, %s, %s)
        """

        values = (name, email, password)

        cursor.execute(query, values)

        db.commit()

        return render_template(
            "register_success.html"
        )

    return render_template("register.html")       

# Login
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        query = "SELECT * FROM users WHERE email=%s AND password=%s"
        cursor.execute(query, (email, password))
        user = cursor.fetchone()

        if user:
            session["user"] = email
            return redirect("/dashboard")
        else:
            return render_template("login_error.html")

    return render_template("login.html")

# Dashboard
@app.route("/dashboard")
def dashboard():

    if "user" in session:

        email = session["user"]

        # Recommended Jobs
        cursor.execute("SELECT * FROM jobs")
        jobs = cursor.fetchall()

        # Applied Jobs
        query = """
        SELECT applications.id, jobs.title, jobs.location
        FROM applications
        JOIN jobs ON applications.job_id = jobs.id
        WHERE applications.user_email = %s
        """

        cursor.execute(query, (email,))
        applied_jobs = cursor.fetchall()

        # Total Applied Jobs
        applied_count = len(applied_jobs)

        # Total Recommended Jobs
        recommended_count = len(jobs)
        profile_status = "Active"

        return render_template(
    "dashboard.html",
    jobs=jobs,
    applied_jobs=applied_jobs,
    applied_count=applied_count,
    recommended_count=recommended_count,
    profile_status=profile_status
)

    return redirect("/login")

@app.route("/tcs_interview")
def tcs_interview():

    questions = [
        "Tell me about yourself.",
        "What is OOP?",
        "What is DBMS?",
        "Difference between C and C++?",
        "What is SQL?",
        "What is Primary Key?",
        "Explain Normalization.",
        "What is Python?",
        "What is Inheritance?",
        "What is Polymorphism?",
        "What is Flask?",
        "Difference between GET and POST?",
        "What is an API?",
        "What are joins in SQL?",
        "What is Exception Handling?",
        "What are Data Structures?",
        "What is Linked List?",
        "What are your strengths?",
        "What are your weaknesses?",
        "Why should we hire you?"
    ]

    return render_template(
        "interveiw_Que.html",
        company="TCS",
        questions=questions
    )
    
@app.route("/accenture_interview")
def accenture_interview():   
    
        questions = [
            "Tell me about yourself.",
            "Why do you want to work at Accenture?",
            "What do you know about Accenture?",
            "What is SDLC?",
            "What is Agile methodology?",
            "Difference between GET and POST methods?",
            "What is an API?",
            "What is cloud computing?",
            "What is machine learning?",
            "What is data analytics?",
            "What is a database index?",
            "What is a foreign key?",
            "Difference between stack and queue?",
            "What is exception handling?",
            "What is multithreading?",
            "What are Python decorators?",
            "What is Flask?",
            "Explain REST API.",
            "How do you handle pressure and deadlines?",
            "Why should we hire you?"
        ]  
        return render_template(
            "interveiw_Que.html",
            company="Accenture",
            questions=questions
    )  
@app.route("/infosys_interview")
def infosys_interview():

    questions = [
        "Tell me about yourself.",
        "Why do you want to join Infosys?",
        "What do you know about Infosys?",
        "What is SDLC?",
        "What is DBMS?",
        "What is Normalization?",
        "What is a Primary Key?",
        "Difference between C and C++?",
        "What is Java?",
        "What is Python?",
        "What is OOP?",
        "What is Inheritance?",
        "What is Polymorphism?",
        "What is Exception Handling?",
        "What is SQL?",
        "What are Joins in SQL?",
        "Explain Agile Methodology.",
        "What are your strengths?",
        "What are your weaknesses?",
        "Where do you see yourself in 5 years?"
    ]

    return render_template(
        "interveiw_Que.html",
        company="Infosys",
        questions=questions
    )  
@app.route("/amazon_interview")
def amazon_interview():

    questions = [
        "Tell me about yourself.",
        "Why do you want to work at Amazon?",
        "What do you know about Amazon Leadership Principles?",
        "Explain a challenging project you worked on.",
        "What is a Data Structure?",
        "Difference between Stack and Queue?",
        "What is a Linked List?",
        "What is a Binary Tree?",
        "What is Time Complexity?",
        "What is Big O Notation?",
        "What is a Hash Table?",
        "What is OOP?",
        "What is Inheritance?",
        "What is Polymorphism?",
        "What is DBMS?",
        "What is Normalization?",
        "What is SQL?",
        "Describe a situation where you showed leadership.",
        "How do you handle tight deadlines?",
        "Why should Amazon hire you?"
    ]

    return render_template(
        "interveiw_Que.html",
        company="Amazon",
        questions=questions
    )   
@app.route("/cognizant_interview")
def cognizant_interview():

    questions = [
        "Tell me about yourself.",
        "Why do you want to join Cognizant?",
        "What do you know about Cognizant?",
        "What is OOP?",
        "What is Encapsulation?",
        "What is Abstraction?",
        "What is Inheritance?",
        "What is Polymorphism?",
        "What is DBMS?",
        "What is SQL?",
        "What is a Primary Key?",
        "What is a Foreign Key?",
        "What is Python?",
        "What is Java?",
        "What is Exception Handling?",
        "Difference between GET and POST?",
        "What is an API?",
        "How do you work in a team?",
        "What are your strengths?",
        "Why should we hire you?"
    ]

    return render_template(
        "interveiw_Que.html",
        company="Cognizant",
        questions=questions
    )           
        
        
@app.route("/wipro_interview")
def wipro_interview():
    questions = [
        "Tell me about yourself",
        "What is Python?",
        "Why do you want to join Wipro?",
        "What do you know about Wipro?",
        "What is the difference between C and C++?",
        "Explain OOP concepts.",
        "What is a constructor?",
        "What is inheritance?",
        "What is polymorphism?",
        "What is DBMS?",
        "What is normalization?",
        "What is a primary key?",
        "What is SQL?",
        "Difference between WHERE and HAVING clause?",
        "What is Python?",
        "Difference between List and Tuple in Python?",
        "What are your strengths?",
        "What are your weaknesses?",
        "Can you relocate to another city?",
        "Describe a challenging situation you faced.",
        "Where do you see yourself in 5 years?"
        
    ]
    return render_template(
        "interveiw_Que.html",
        company="Wipro",
        questions=questions
    )
    
@app.route("/python_interview")
def python_interview():

    questions = [
        "What is Python?",
        "What are the key features of Python?",
        "Difference between List and Tuple?",
        "What is a Dictionary in Python?",
        "What is a Set?",
        "What are Python Modules?",
        "What is a Package?",
        "Explain OOP concepts in Python.",
        "What is Inheritance?",
        "What is Polymorphism?",
        "What are Decorators?",
        "What are Lambda Functions?",
        "What is Exception Handling?",
        "What is a Virtual Environment?",
        "Difference between == and is?",
        "What is Flask?",
        "What is Django?",
        "What is Multithreading?",
        "What is a REST API?",
        "Why do you want to become a Python Developer?"
    ]

    return render_template(
        "interveiw_Que.html",
        company="Python Developer",
        questions=questions
    )
@app.route("/java_interview")
def java_interview():

    questions = [
        "What is Java?",
        "What are the features of Java?",
        "What is JVM?",
        "What is JDK and JRE?",
        "What is OOP?",
        "What is Inheritance?",
        "What is Polymorphism?",
        "What is Abstraction?",
        "What is Encapsulation?",
        "Difference between Interface and Abstract Class?",
        "What is Exception Handling?",
        "What is a Constructor?",
        "What is Method Overloading?",
        "What is Method Overriding?",
        "What is Collection Framework?",
        "Difference between ArrayList and LinkedList?",
        "What is Multithreading?",
        "What is JDBC?",
        "What is Spring Boot?",
        "Why do you want to work as a Java Developer?"
    ]

    return render_template(
        "interveiw_Que.html",
        company="Java Developer",
        questions=questions
    )    
@app.route("/data_analyst_interview")
def data_analyst_interview():

    questions = [
        "What is Data Analysis?",
        "What is Data Cleaning?",
        "What is Data Visualization?",
        "What is Excel?",
        "What is SQL?",
        "What is a Primary Key?",
        "What is a Foreign Key?",
        "What is Normalization?",
        "What is Power BI?",
        "What is Tableau?",
        "What is Python used for in Data Analytics?",
        "What are Pandas?",
        "What is NumPy?",
        "What is Data Mining?",
        "Difference between Structured and Unstructured Data?",
        "What is a KPI?",
        "What is a Dashboard?",
        "What is ETL?",
        "What is Business Intelligence?",
        "Why do you want to become a Data Analyst?"
    ]

    return render_template(
        "interveiw_Que.html",
        company="Data Analyst",
        questions=questions
    )    
@app.route("/ai_interview")
def ai_interview():

    questions = [
        "What is Artificial Intelligence?",
        "What is Machine Learning?",
        "What is Deep Learning?",
        "Difference between AI and ML?",
        "What is Supervised Learning?",
        "What is Unsupervised Learning?",
        "What is Reinforcement Learning?",
        "What is a Neural Network?",
        "What is a Dataset?",
        "What is Overfitting?",
        "What is Underfitting?",
        "What is Feature Engineering?",
        "What is NLP?",
        "What is Computer Vision?",
        "What is TensorFlow?",
        "What is PyTorch?",
        "What is Model Training?",
        "What is Model Evaluation?",
        "What are Large Language Models?",
        "Why do you want to become an AI Engineer?"
    ]

    return render_template(
        "interveiw_Que.html",
        company="AI Engineer",
        questions=questions
    )    
@app.route("/software_interview")
def software_interview():

    questions = [
        "What is Software Engineering?",
        "What is SDLC?",
        "What is Agile Methodology?",
        "What is Waterfall Model?",
        "What is OOP?",
        "What is DBMS?",
        "What is SQL?",
        "What is Version Control?",
        "What is Git?",
        "What is GitHub?",
        "What is API?",
        "What is Testing?",
        "Difference between Unit Testing and Integration Testing?",
        "What is Debugging?",
        "What is a Design Pattern?",
        "What is Cloud Computing?",
        "What is DevOps?",
        "What is CI/CD?",
        "How do you handle project deadlines?",
        "Why do you want to become a Software Engineer?"
    ]

    return render_template(
        "interveiw_Que.html",
        company="Software Engineer",
        questions=questions
    )    
    

# Real Job Search API
@app.route("/search")
def search():

    role = request.args.get("role")
    location = request.args.get("location")

    print("ROLE =", role)
    print("LOCATION =", location)

    # Default Values
    if not role:
        role = "Python Developer"

    if not location:
        location = "India"

    print("FINAL ROLE =", role)
    print("FINAL LOCATION =", location)

    url = "https://jsearch.p.rapidapi.com/search"

    querystring = {
    "query": f"{role} jobs in {location} India",
    "page": "1",
    "num_pages": "1",
    "country": "in"
    }

    headers = {
        "X-RapidAPI-Key": "API-Key",
        "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
    }

    try:

        response = requests.get(
            url,
            headers=headers,
            params=querystring,
            timeout=30
        )

        data = response.json()

        print("API RESPONSE:")
        print(data)

        jobs = data.get("data", [])

        # <-- YAHAN INDIA FILTER CODE

        india_jobs = []

        for job in jobs:

            if str(job.get("job_country", "")).lower() == "in":

                india_jobs.append(job)

        jobs = india_jobs

        print("TOTAL INDIA JOBS =", len(jobs))

        if jobs:
            print("FIRST COUNTRY =", jobs[0].get("job_country"))


    except Exception as e:

        print("API ERROR:", e)

        return render_template(
            "search_results.html",
            jobs=[],
            role=role,
            location=location
        )

    # User Skills
    user_skills = session.get("skills", [])

    print("USER SKILLS:", user_skills)

    # AI Matching
    for job in jobs:

        job_text = (
            str(job.get("job_title", "")) + " " +
            str(job.get("job_description", "")) + " " +
            str(job.get("job_employment_type", "")) + " " +
            str(job.get("job_city", ""))
        ).lower()

        matched_skills = []

        for skill in user_skills:

            if skill.lower() in job_text:
                matched_skills.append(skill)

        total_skills = len(user_skills)
        matched_count = len(matched_skills)

        if total_skills > 0:
            match = int(
                (matched_count / total_skills) * 100
            )
        else:
            match = 0

        job["match"] = f"{match}% Match"
        job["matched_skills"] = matched_skills
        
        print("TOTAL JOBS BEFORE TEMPLATE =", len(jobs))


    return render_template(
        "search_results.html",
        jobs=jobs,
        role=role,
        location=location
    )

# Apply System
@app.route("/apply/<int:job_id>")
def apply(job_id):

    try:

        if "user" in session:

            email = session["user"]

            # Check if already applied
            check_query = """
            SELECT * FROM applications
            WHERE user_email=%s AND job_id=%s
            """

            cursor.execute(check_query, (email, job_id))

            already_applied = cursor.fetchone()

            if already_applied:
                return render_template("already_applied.html")

            # Get Job Skills
            cursor.execute(
                "SELECT skills FROM jobs WHERE id=%s",
                (job_id,)
            )

            job_skills_data = cursor.fetchone()

            job_skills = []

            if job_skills_data:

                job_skills = job_skills_data[0].split(",")

            # User Skills
            user_skills = session.get("skills", [])

            # Missing Skills
            missing_skills = []

            # AI Comparison
            if user_skills:

                for skill in job_skills:

                    if skill.strip().lower() not in [
                        s.lower() for s in user_skills
                    ]:

                        missing_skills.append(skill.strip())

            # Insert Application
            query = """
            INSERT INTO applications (user_email, job_id)
            VALUES (%s, %s)
            """

            values = (email, job_id)

            cursor.execute(query, values)

            db.commit()

            return render_template(
                "success.html",
                user_skills=user_skills,
                missing_skills=missing_skills,
                job_skills=job_skills
            )

        return redirect("/login")

    except Exception as e:
        return str(e)
    

# Upload Resume + AI Skill Detection
@app.route("/upload_resume", methods=["POST"])
def upload_resume():

    if "resume" not in request.files:
        return "No file selected"

    file = request.files["resume"]

    if file.filename == "":
        return "No file selected"

    filepath = "uploads/" + file.filename

    file.save(filepath)

    # Read PDF
    reader = PdfReader(filepath)

    text = ""

    resume_score = 50
    suggestions = []

    for page in reader.pages:

        page_text = page.extract_text()

    print("PAGE TEXT:")
    print(page_text)

    if page_text:
        text += page_text

    print("TEXT LENGTH =", len(text))
    print(text[:1000])

    # Skills List
    skills = [
        "Python",
        "Flask",
        "MySQL",
        "HTML",
        "CSS",
        "JavaScript",
        "Java",
        "C++",
        "SQL",
        "React",
        "Git",
        "GitHub",
        "Docker",
        "AWS",
        "REST API",
        "Machine Learning",
        "Data Analytics",
        "Bootstrap"
]

    detected_skills = []

    # Detect Skills
    for skill in skills:

        if skill.lower() in text.lower():
            detected_skills.append(skill)
            
    # Career Recommendations

    career_recommendations = []

    if "Python" in detected_skills:
        career_recommendations.append("Python Developer")

    if "Flask" in detected_skills:
        career_recommendations.append("Backend Developer")

    if "MySQL" in detected_skills:
        career_recommendations.append("Database Developer")

    if "HTML" in detected_skills and "CSS" in detected_skills:
        career_recommendations.append("Frontend Developer")

    if "Java" in detected_skills:
        career_recommendations.append("Java Developer")

    if "Machine Learning" in detected_skills:
        career_recommendations.append("Machine Learning Engineer")

    if "Data Analytics" in detected_skills:
        career_recommendations.append("Data Analyst")
        
    # ATS Score

    ats_score = 0

    if "summary" in text.lower():
        ats_score += 20

    if "project" in text.lower():
        ats_score += 20

    if "certificate" in text.lower():
        ats_score += 20

    if "experience" in text.lower():
        ats_score += 20

    if len(detected_skills) >= 5:
        ats_score += 20    
        
        # Resume Strengths

    strengths = []

    if "Python" in detected_skills:
        strengths.append("Strong Python Skills")

    if "MySQL" in detected_skills:
        strengths.append("Database Knowledge")

    if "project" in text.lower():
        strengths.append("Project Experience")

    if "certificate" in text.lower():
        strengths.append("Multiple Certifications")

    # Missing Skills
    missing_skills = []

    for skill in skills:

        if skill not in detected_skills:
            missing_skills.append(skill)
            
   # Projects Check
    if "project" in text.lower():
     resume_score += 10
    else:
     suggestions.append("Add Projects Section")

   # Certifications Check
    if "certificate" in text.lower():
     resume_score += 10
    else:
     suggestions.append("Add Certifications")

    # Summary Check
    if "summary" in text.lower():
     resume_score += 10
    else:
        suggestions.append("Add Professional Summary")

    # Experience Check
    if "experience" in text.lower():
        resume_score += 10
    else:
        suggestions.append("Add Experience Section")

    # Limit Score
    if resume_score > 100:
        resume_score = 100

    
    # Increase Score Based On Skills
    resume_score += len(detected_skills) * 5
    
    # Limit Score Again
    if resume_score > 100:
        resume_score = 100
     
    # Resume Grade

    if resume_score >= 90:
        resume_grade = "A+"

    elif resume_score >= 80:
        resume_grade = "A"

    elif resume_score >= 70:
        resume_grade = "B"

    elif resume_score >= 60:
        resume_grade = "C"

    else:
        resume_grade = "D"    

    # Save Resume Data In Session
    session["skills"] = detected_skills
    session["resume_text"] = text
        
    return render_template(
    "resume_success.html",
    detected_skills=detected_skills,
    missing_skills=missing_skills,
    career_recommendations=career_recommendations,
    ats_score=ats_score,
    strengths=strengths,
    resume_score=resume_score,
    resume_grade=resume_grade,
    suggestions=suggestions
)



# Cancel Application
@app.route("/cancel_application/<int:app_id>")
def cancel_application(app_id):

    query = "DELETE FROM applications WHERE id=%s"

    cursor.execute(query, (app_id,))
    db.commit()

    return redirect("/dashboard")   

# Admin Panel
@app.route("/admin", methods=["GET", "POST"])
def admin():

    # Add Job
    if request.method == "POST":

        title = request.form.get("title")
        location = request.form.get("location")
        skills = request.form.get("skills")

        query = """
        INSERT INTO jobs (title, location, skills)
        VALUES (%s, %s, %s)
        """

        values = (title, location, skills)

        cursor.execute(query, values)
        db.commit()

        return render_template("job_success.html")

    # Total Users
    cursor.execute("SELECT COUNT(*) FROM users")
    total_users = cursor.fetchone()[0]

    # Total Jobs
    cursor.execute("SELECT COUNT(*) FROM jobs")
    total_jobs = cursor.fetchone()[0]

    # Total Applications
    cursor.execute("SELECT COUNT(*) FROM applications")
    total_applications = cursor.fetchone()[0]

    # Recent Users
    cursor.execute("SELECT * FROM users ORDER BY id DESC LIMIT 5")
    recent_users = cursor.fetchall()

    print(recent_users)

    return render_template(
        "admin.html",
        total_users=total_users,
        total_jobs=total_jobs,
        total_applications=total_applications,
        recent_users=recent_users
    )
    
# Admin Users Page
@app.route("/admin/users")
def admin_users():

    cursor.execute("SELECT * FROM users")

    users = cursor.fetchall()

    return render_template(
        "admin_users.html",
        users=users
    )


# Admin Jobs Page
@app.route("/admin/jobs")
def admin_jobs():

    cursor.execute("SELECT * FROM jobs")

    jobs = cursor.fetchall()

    return render_template(
        "admin_jobs.html",
        jobs=jobs
    )


# Admin Applications Page
@app.route("/admin/applications")
def admin_applications():

    cursor.execute("SELECT * FROM applications")

    applications = cursor.fetchall()

    return render_template(
        "admin_applications.html",
        applications=applications
    )

# Logout
@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)