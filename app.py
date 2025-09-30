from flask import Flask, render_template, request, flash

# Initialize the Flask application
app = Flask(__name__)
# A secret key is needed for flashing messages
app.secret_key = 'your_super_secret_key'

# Define the route for the main home page
@app.route('/')
def index():
    """
    Renders the main portfolio page.
    """
    # The personal data is hardcoded here, but could be loaded from a file or database
    portfolio_data = {
        "name": "Aryan Bagul",
        "title": "Full Stack Developer (Python | React.js)",
        "email": "aryanbagul7@gmail.com",
        "phone": "+91 70207 47150",
        "linkedin": "#", # Add your LinkedIn URL
        "github": "#", # Add your GitHub URL
        "summary": "Full Stack Developer with expertise in building scalable, responsive, and performance-driven web applications. Skilled in HTML5, CSS3, JavaScript, React.js, Python, Django, and Flask, with strong database knowledge across SQL, NoSQL, and MongoDB. Passionate about integrating AI and Machine Learning into innovative, real-world solutions.",
        "skills": {
            "Frontend": ["React", "JavaScript (ES6+)", "HTML5", "CSS3", "TailwindCSS"],
            "Backend": ["Python", "Django", "REST APIs", "Flask"],
            "Databases": ["MySQL", "MongoDB"],
            "Other": ["Git", "AI/ML (TensorFlow, PyTorch)", "Creative Media Tools"]
        },
        "education": [
            {
                "degree": "Bachelors in Computer Applications, BCA",
                "university": "North Maharashtra University",
                "years": "2021-2025",
                "details": "CGPA: 8.10/10"
            },
            {
                "degree": "Senior Secondary (XII)",
                "university": "Maharashtra State Board",
                "years": "2019-2021",
                "details": "PCMB, Percentage: 75.00%"
            }
        ],
        "projects": [
            {
                "name": "Maa's Magic - Tiffin Delivery Website",
                "stack": "TypeScript, React.js, Node.js, Express.js, MongoDB",
                "description": "Developed a full-stack Tiffin delivery platform for corporate and government employees with features like order tracking, city-based delivery expansion, and career opportunities."
            },
            {
                "name": "Personal Portfolio Website",
                "stack": "Python, Django, MongoDB, HTML, CSS, JavaScript",
                "description": "Developed a fully responsive personal portfolio website with modern UI/UX design, interactive animations, and dynamic content management using Django and MongoDB."
            },
            {
                "name": "Text Processing Web App",
                "stack": "Django, Python, HTML, CSS, JavaScript, Bootstrap",
                "description": "Built a Django-based web application for various text processing tasks like case conversion, removing punctuation, and character/word counting."
            }
        ]
    }
    return render_template('index.html', data=portfolio_data)

# Define the route to handle form submission
@app.route('/submit_form', methods=['POST'])
def submit_form():
    """
    Handles the contact form submission.
    NOTE: This is a placeholder and doesn't actually send an email.
    """
    if request.method == 'POST':
        # You can add logic here to process the form data,
        # like sending an email or saving it to a database.
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']
        
        # For this example, we'll just flash a success message.
        flash(f'Thank you, {name}! Your message has been received.', 'success')
        
        # Redirect back to the main page
        # In a real app, you might redirect to a 'thank you' page.
        return index()

# Run the app
if __name__ == '__main__':
    # Set debug=True for development, which enables auto-reloading
    app.run(debug=True)
