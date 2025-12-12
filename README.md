# EduAid - Smart Student Opportunity Finder

A comprehensive web application helping students find scholarships, part-time jobs, and free online courses all in one platform.

## Features

1. **Splash Screen** - Beautiful 5-second loading screen with progress bar
2. **Registration System** - Phone validation (10 digits) and email verification
3. **Smart Dashboard** - Real-time stats and quick access to all features
4. **Scholarship Browser** - 15+ real scholarships with detailed information
5. **Job Finder** - 15+ internships and part-time jobs from top companies
6. **Course Explorer** - 15+ free courses from leading platforms
7. **Feedback Forum** - Community discussion and feedback system
8. **Search & Filter** - Live search across all opportunities
9. **Dark/Light Mode** - Theme toggle for comfortable viewing
10. **Live Clock** - Real-time clock display
11. **Motivational Quotes** - Random inspiring quotes
12. **Smart Notifications** - Rotating notification banners
13. **Save Favorites** - Bookmark opportunities for later

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Make sure the logo file 'logo (2).png' is in the `static/img/` directory

3. Run the application:
```bash
python app.py
```

4. Open your browser and navigate to: `http://127.0.0.1:5000/`

## File Structure

```
EduAid/
├── app.py                          # Flask backend with all routes
├── requirements.txt                # Python dependencies
├── eduaid.db                       # SQLite database (auto-created)
├── templates/
│   ├── splash.html                # Splash screen
│   ├── register.html              # Registration form
│   ├── dashboard.html             # Main dashboard
│   ├── scholarships.html          # Scholarship listings
│   ├── scholarship_detail.html    # Individual scholarship details
│   ├── jobs.html                  # Job listings
│   ├── job_detail.html            # Individual job details
│   ├── courses.html               # Course listings
│   ├── course_detail.html         # Individual course details
│   └── feedback.html              # Feedback forum
├── static/
│   ├── css/
│   │   └── style.css              # Enhanced styling
│   ├── js/
│   │   └── script.js              # Interactive features
│   └── img/
│       └── logo (2).png           # Application logo
```

## Database

The application uses SQLite with the following tables:

- **users** - Registered user information
- **scholarships** - 15 pre-loaded scholarship opportunities
- **jobs** - 15 pre-loaded job/internship opportunities
- **courses** - 15 pre-loaded free course opportunities
- **feedback** - User feedback and forum posts

All data is automatically initialized on first run.

## Technologies Used

- **Backend**: Flask (Python)
- **Database**: SQLite
- **Frontend**: HTML5, CSS3, JavaScript
- **Features**: Session management, real-time updates, theme switching

## User Flow

1. **Splash Screen** (5 seconds) → Auto-redirects to registration
2. **Registration** → Validates phone (10 digits) and email
3. **Dashboard** → View stats and access all features
4. **Browse** → Search and filter scholarships/jobs/courses
5. **Details** → Click any item to see full information
6. **Apply** → External links to application pages
7. **Save** → Bookmark items using localStorage
8. **Feedback** → Share thoughts in the forum

## Notes

- The application runs completely offline after setup
- All data is stored locally in SQLite
- Theme preference is saved in browser localStorage
- Session-based authentication for user tracking
- Responsive design works on all devices

## Future Enhancements

- Email notifications for new opportunities
- Advanced filtering (by location, salary, etc.)
- User profile management
- Admin panel for adding opportunities
- Export saved items to PDF
- API integration for real-time job updates

---

Made with care for students worldwide!