from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import sqlite3
from datetime import datetime
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

def init_db():
    conn = sqlite3.connect('eduaid.db')
    c = conn.cursor()

    c.execute('''CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    phone TEXT,
                    email TEXT UNIQUE,
                    registered_date TEXT
                )''')

    c.execute('''CREATE TABLE IF NOT EXISTS scholarships (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    amount TEXT,
                    last_date TEXT,
                    degree TEXT,
                    description TEXT,
                    eligibility TEXT,
                    link TEXT
                )''')

    c.execute('''CREATE TABLE IF NOT EXISTS jobs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT,
                    company TEXT,
                    location TEXT,
                    type TEXT,
                    salary TEXT,
                    description TEXT,
                    requirements TEXT,
                    link TEXT
                )''')

    c.execute('''CREATE TABLE IF NOT EXISTS courses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT,
                    platform TEXT,
                    level TEXT,
                    duration TEXT,
                    description TEXT,
                    skills TEXT,
                    link TEXT
                )''')

    c.execute('''CREATE TABLE IF NOT EXISTS feedback (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT,
                    message TEXT,
                    date TEXT
                )''')

    conn.commit()

    c.execute("SELECT COUNT(*) FROM scholarships")
    if c.fetchone()[0] == 0:
        scholarships_data = [
            ('National Merit Scholarship', '$50,000', '2025-12-31', 'Undergraduate', 'Full tuition scholarship for outstanding students with exceptional academic records.', 'GPA 3.8+, SAT 1400+', 'https://nationalmerit.org'),
            ('Google Student Scholarship', '$10,000', '2025-11-30', 'Graduate', 'Support for computer science students pursuing innovation in technology.', 'CS Major, GPA 3.5+', 'https://google.com/scholarships'),
            ('Women in STEM Scholarship', '$15,000', '2025-10-15', 'Undergraduate', 'Empowering women to pursue careers in science, technology, engineering, and mathematics.', 'Female, STEM major', 'https://womeninstem.org'),
            ('Athletic Excellence Award', '$20,000', '2025-09-30', 'Undergraduate', 'Recognizing student-athletes who excel both academically and in sports.', 'Varsity athlete, GPA 3.0+', 'https://athleticawards.org'),
            ('International Student Grant', '$12,000', '2025-12-01', 'Graduate', 'Supporting international students studying in the United States.', 'International student status', 'https://intlstudents.edu'),
            ('Arts & Creativity Scholarship', '$8,000', '2025-10-30', 'Undergraduate', 'For students demonstrating exceptional talent in visual or performing arts.', 'Portfolio submission required', 'https://artsscholarship.org'),
            ('Business Leaders of Tomorrow', '$18,000', '2025-11-15', 'Graduate', 'Developing future business leaders through educational support.', 'Business major, leadership experience', 'https://businessleaders.org'),
            ('Community Service Award', '$7,500', '2025-12-20', 'Undergraduate', 'Honoring students dedicated to community service and social impact.', '100+ volunteer hours', 'https://communityservice.org'),
            ('Engineering Innovation Fund', '$25,000', '2025-11-10', 'Graduate', 'Supporting innovative engineering projects and research.', 'Engineering major, research proposal', 'https://enginnovation.org'),
            ('First Generation Scholarship', '$10,000', '2025-12-15', 'Undergraduate', 'Helping first-generation college students achieve their educational dreams.', 'First-gen college student', 'https://firstgen.edu'),
            ('Minority Excellence Program', '$15,000', '2025-10-25', 'Undergraduate', 'Promoting diversity and inclusion in higher education.', 'Underrepresented minority', 'https://minorityexcellence.org'),
            ('Healthcare Heroes Scholarship', '$12,000', '2025-11-20', 'Graduate', 'Supporting future healthcare professionals.', 'Healthcare/Medical major', 'https://healthcareheroes.org'),
            ('Environmental Sustainability Grant', '$9,000', '2025-12-05', 'Graduate', 'For students committed to environmental conservation and sustainability.', 'Environmental studies major', 'https://envgrant.org'),
            ('Math & Science Excellence', '$14,000', '2025-10-20', 'Undergraduate', 'Recognizing outstanding achievement in mathematics and science.', 'Math/Science major, GPA 3.7+', 'https://mathscience.org'),
            ('Future Teachers Scholarship', '$11,000', '2025-11-25', 'Undergraduate', 'Supporting students pursuing careers in education.', 'Education major, commitment to teaching', 'https://futureteachers.org')
        ]
        c.executemany("INSERT INTO scholarships (name, amount, last_date, degree, description, eligibility, link) VALUES (?, ?, ?, ?, ?, ?, ?)", scholarships_data)

    c.execute("SELECT COUNT(*) FROM jobs")
    if c.fetchone()[0] == 0:
        jobs_data = [
            ('Software Engineering Intern', 'Microsoft', 'Remote', 'Internship', '$35/hour', 'Work on cutting-edge software projects with experienced engineers.', 'CS degree in progress, Python/Java', 'https://careers.microsoft.com'),
            ('Data Analyst', 'Amazon', 'Seattle, WA', 'Part-time', '$30/hour', 'Analyze large datasets to drive business decisions.', 'SQL, Excel, Statistics background', 'https://amazon.jobs'),
            ('Marketing Assistant', 'HubSpot', 'Boston, MA', 'Part-time', '$25/hour', 'Support marketing campaigns and content creation.', 'Marketing major, social media experience', 'https://hubspot.com/careers'),
            ('Research Assistant', 'Stanford University', 'Stanford, CA', 'Part-time', '$22/hour', 'Assist faculty with academic research projects.', 'Strong academic record, research interest', 'https://stanford.edu/jobs'),
            ('Graphic Designer', 'Adobe', 'Remote', 'Internship', '$28/hour', 'Create visual content for various digital platforms.', 'Design portfolio, Adobe Creative Suite', 'https://adobe.com/careers'),
            ('Web Developer', 'Shopify', 'Remote', 'Part-time', '$32/hour', 'Build and maintain e-commerce websites.', 'HTML, CSS, JavaScript, React', 'https://shopify.com/careers'),
            ('Content Writer', 'BuzzFeed', 'New York, NY', 'Part-time', '$24/hour', 'Write engaging articles and social media content.', 'Strong writing skills, creativity', 'https://buzzfeed.com/jobs'),
            ('UX Designer Intern', 'Apple', 'Cupertino, CA', 'Internship', '$40/hour', 'Design user interfaces for innovative products.', 'Design portfolio, Figma/Sketch', 'https://apple.com/careers'),
            ('Customer Success Associate', 'Salesforce', 'Remote', 'Part-time', '$26/hour', 'Help customers succeed with Salesforce products.', 'Communication skills, tech-savvy', 'https://salesforce.com/careers'),
            ('Financial Analyst Intern', 'Goldman Sachs', 'New York, NY', 'Internship', '$45/hour', 'Support financial analysis and modeling projects.', 'Finance/Economics major, Excel', 'https://goldmansachs.com/careers'),
            ('Teaching Assistant', 'Khan Academy', 'Remote', 'Part-time', '$20/hour', 'Help students learn through online tutoring.', 'Strong academic background, patience', 'https://khanacademy.org/careers'),
            ('Social Media Manager', 'Netflix', 'Los Angeles, CA', 'Part-time', '$29/hour', 'Manage social media presence and engagement.', 'Social media expertise, analytics', 'https://netflix.com/jobs'),
            ('Product Management Intern', 'Meta', 'Menlo Park, CA', 'Internship', '$42/hour', 'Work on product strategy and development.', 'Analytical skills, tech interest', 'https://meta.com/careers'),
            ('Lab Technician', 'Pfizer', 'New York, NY', 'Part-time', '$27/hour', 'Support laboratory research and testing.', 'Science background, lab experience', 'https://pfizer.com/careers'),
            ('Video Editor', 'YouTube', 'Remote', 'Part-time', '$31/hour', 'Edit video content for various creators.', 'Adobe Premiere, Final Cut Pro', 'https://youtube.com/jobs')
        ]
        c.executemany("INSERT INTO jobs (title, company, location, type, salary, description, requirements, link) VALUES (?, ?, ?, ?, ?, ?, ?, ?)", jobs_data)

    c.execute("SELECT COUNT(*) FROM courses")
    if c.fetchone()[0] == 0:
        courses_data = [
            ('Python for Everybody', 'Coursera', 'Beginner', '8 weeks', 'Learn Python programming from scratch with hands-on projects.', 'Programming, Data Analysis', 'https://coursera.org/python'),
            ('Machine Learning', 'Stanford Online', 'Intermediate', '11 weeks', 'Comprehensive introduction to machine learning and AI.', 'ML, AI, Python, Statistics', 'https://stanford.edu/ml'),
            ('Web Development Bootcamp', 'Udemy', 'Beginner', '12 weeks', 'Complete web development course covering HTML, CSS, JavaScript, and React.', 'HTML, CSS, JavaScript, React', 'https://udemy.com/webdev'),
            ('Data Science Professional', 'IBM', 'Intermediate', '10 weeks', 'Master data science tools and techniques.', 'Python, SQL, Data Visualization', 'https://ibm.com/training'),
            ('Digital Marketing', 'Google', 'Beginner', '6 weeks', 'Learn digital marketing fundamentals and strategies.', 'SEO, SEM, Social Media Marketing', 'https://google.com/digitalgarage'),
            ('Cloud Computing Basics', 'AWS', 'Beginner', '4 weeks', 'Introduction to cloud computing with Amazon Web Services.', 'Cloud Computing, AWS', 'https://aws.amazon.com/training'),
            ('Graphic Design Specialization', 'CalArts', 'Intermediate', '16 weeks', 'Develop your graphic design skills from concept to execution.', 'Design, Adobe Creative Suite', 'https://calarts.edu/design'),
            ('Financial Markets', 'Yale', 'Intermediate', '7 weeks', 'Understand how financial markets work and investment strategies.', 'Finance, Investment, Economics', 'https://yale.edu/finance'),
            ('iOS App Development', 'Apple', 'Intermediate', '10 weeks', 'Build iOS apps with Swift and SwiftUI.', 'Swift, iOS Development, Xcode', 'https://apple.com/education'),
            ('Cybersecurity Fundamentals', 'Cisco', 'Beginner', '8 weeks', 'Learn to protect systems and networks from cyber threats.', 'Security, Networking, Ethical Hacking', 'https://cisco.com/training'),
            ('Project Management Professional', 'PMI', 'Advanced', '12 weeks', 'Master project management methodologies and best practices.', 'Project Management, Leadership', 'https://pmi.org/certifications'),
            ('Creative Writing', 'University of Iowa', 'Beginner', '6 weeks', 'Develop your creative writing skills across various genres.', 'Writing, Storytelling, Literature', 'https://uiowa.edu/writing'),
            ('Business Analytics', 'Wharton', 'Intermediate', '9 weeks', 'Use data analytics to make better business decisions.', 'Analytics, Business Strategy, Excel', 'https://wharton.upenn.edu/analytics'),
            ('Public Speaking Mastery', 'TED', 'Beginner', '5 weeks', 'Learn to deliver compelling presentations and speeches.', 'Communication, Presentation Skills', 'https://ted.com/speaking'),
            ('Blockchain Fundamentals', 'MIT', 'Advanced', '8 weeks', 'Understand blockchain technology and cryptocurrency.', 'Blockchain, Cryptocurrency, Programming', 'https://mit.edu/blockchain')
        ]
        c.executemany("INSERT INTO courses (title, platform, level, duration, description, skills, link) VALUES (?, ?, ?, ?, ?, ?, ?)", courses_data)

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def splash():
    return render_template('splash.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/register_user', methods=['POST'])
def register_user():
    name = request.form['name']
    phone = request.form['phone']
    email = request.form['email']
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = sqlite3.connect('eduaid.db')
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users (name, phone, email, registered_date) VALUES (?, ?, ?, ?)",
                  (name, phone, email, date))
        conn.commit()
        session['user_email'] = email
        session['user_name'] = name
        conn.close()
        return redirect(url_for('dashboard'))
    except sqlite3.IntegrityError:
        conn.close()
        return redirect(url_for('register'))

@app.route('/dashboard')
def dashboard():
    if 'user_email' not in session:
        return redirect(url_for('register'))

    conn = sqlite3.connect('eduaid.db')
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM scholarships")
    scholarship_count = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM jobs")
    job_count = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM courses")
    course_count = c.fetchone()[0]
    conn.close()

    return render_template('dashboard.html',
                         user_name=session.get('user_name'),
                         scholarship_count=scholarship_count,
                         job_count=job_count,
                         course_count=course_count)

@app.route('/scholarships')
def scholarships():
    if 'user_email' not in session:
        return redirect(url_for('register'))

    conn = sqlite3.connect('eduaid.db')
    c = conn.cursor()
    c.execute("SELECT * FROM scholarships")
    scholarships = c.fetchall()
    conn.close()
    return render_template('scholarships.html', scholarships=scholarships)

@app.route('/scholarship/<int:id>')
def scholarship_detail(id):
    if 'user_email' not in session:
        return redirect(url_for('register'))

    conn = sqlite3.connect('eduaid.db')
    c = conn.cursor()
    c.execute("SELECT * FROM scholarships WHERE id=?", (id,))
    scholarship = c.fetchone()
    conn.close()
    return render_template('scholarship_detail.html', scholarship=scholarship)

@app.route('/jobs')
def jobs():
    if 'user_email' not in session:
        return redirect(url_for('register'))

    conn = sqlite3.connect('eduaid.db')
    c = conn.cursor()
    c.execute("SELECT * FROM jobs")
    jobs = c.fetchall()
    conn.close()
    return render_template('jobs.html', jobs=jobs)

@app.route('/job/<int:id>')
def job_detail(id):
    if 'user_email' not in session:
        return redirect(url_for('register'))

    conn = sqlite3.connect('eduaid.db')
    c = conn.cursor()
    c.execute("SELECT * FROM jobs WHERE id=?", (id,))
    job = c.fetchone()
    conn.close()
    return render_template('job_detail.html', job=job)

@app.route('/courses')
def courses():
    if 'user_email' not in session:
        return redirect(url_for('register'))

    conn = sqlite3.connect('eduaid.db')
    c = conn.cursor()
    c.execute("SELECT * FROM courses")
    courses = c.fetchall()
    conn.close()
    return render_template('courses.html', courses=courses)

@app.route('/course/<int:id>')
def course_detail(id):
    if 'user_email' not in session:
        return redirect(url_for('register'))

    conn = sqlite3.connect('eduaid.db')
    c = conn.cursor()
    c.execute("SELECT * FROM courses WHERE id=?", (id,))
    course = c.fetchone()
    conn.close()
    return render_template('course_detail.html', course=course)

@app.route('/feedback')
def feedback():
    if 'user_email' not in session:
        return redirect(url_for('register'))

    conn = sqlite3.connect('eduaid.db')
    c = conn.cursor()
    c.execute("SELECT * FROM feedback ORDER BY id DESC")
    feedbacks = c.fetchall()
    conn.close()
    return render_template('feedback.html', feedbacks=feedbacks)

@app.route('/add_feedback', methods=['POST'])
def add_feedback():
    username = request.form['username']
    message = request.form['message']
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = sqlite3.connect('eduaid.db')
    c = conn.cursor()
    c.execute("INSERT INTO feedback (username, message, date) VALUES (?, ?, ?)",
              (username, message, date))
    conn.commit()
    conn.close()
    return redirect(url_for('feedback'))

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('splash'))

if __name__ == '__main__':
    app.run(debug=True)