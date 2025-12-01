
# Blackjack Trainer - Progressive Learning Platform

A comprehensive blackjack training web application with user profiles, structured lessons, quizzes, and hands-on practice. This app teaches both basic strategy and card counting through an iterative, gamified learning experience.

## Features

### 🎓 Progressive Learning System
- **Structured Lessons**: 6 comprehensive lessons covering basic strategy and card counting
- **Interactive Quizzes**: Test your knowledge after each lesson (70% required to pass)
- **Hands-On Practice**: Play 10 practice hands per lesson with real-time feedback
- **Progress Tracking**: Track completion status, quiz scores, and practice accuracy

### 👤 User Profiles
- User registration and authentication
- Personal dashboard showing progress and statistics
- Lesson unlocking system (complete one to unlock the next)
- Session-based game state management

### 📚 Lesson Topics
1. **Introduction to Blackjack Basics** - Card values, hand types, basic actions
2. **Hard Totals: 17 and Above** - Always stand strategy
3. **Hard Totals: 13-16 Strategy** - Dealer-dependent decisions
4. **Doubling Down on Hard Totals** - When to double for maximum profit
5. **Soft Hands: Introduction** - Playing hands with Aces
6. **Introduction to Card Counting** - Hi-Lo counting system basics

### 🎮 Practice Features
- Real blackjack game engine with Hit, Stand, and Double actions
- Instant feedback on decision accuracy
- Recommended action hints based on basic strategy
- Automatic lesson completion when requirements met

### 🛠 Strategy Tools
- Strategy advisor for any hand combination
- Hi-Lo counting trainer
- Reference tools accessible from dashboard

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/jacporAZ/BlackJackWebApp.git
cd blackjack_trainer

# 2. Create and activate virtual environment
python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1

# Mac/Linux
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the application
python app.py
```

The app will automatically:
- Create the SQLite database (`blackjack_trainer.db`)
- Initialize all lessons and quiz questions
- Start the Flask development server on `http://127.0.0.1:5000`

### First Time Setup

1. Open your browser to `http://127.0.0.1:5000`
2. Click "Register here" to create your account
3. Login with your credentials
4. Start with Lesson 1 from your dashboard!

## Usage

### Learning Flow

Each lesson follows this structure:
1. **Read the Lesson** - Learn the strategy concepts with detailed explanations
2. **Take the Quiz** - Answer 3 questions (70% required to pass)
3. **Practice 10 Hands** - Apply what you learned with real gameplay
4. **Complete & Move On** - Unlock the next lesson!

### Dashboard

Your dashboard shows:
- Overall progress statistics
- Current lesson to continue
- All lessons with completion status
- Quick access to lessons, quizzes, and practice

### Practice Mode

- Each hand shows your cards and dealer's upcard
- Make your decision (Hit, Stand, Double)
- Get instant feedback on correctness
- See the recommended action based on basic strategy
- Complete 10 hands to finish the lesson

## Project Structure

```
blackjack_trainer/
├── app.py                 # Main Flask application with all routes
├── models.py              # Database models (User, Lesson, Quiz, Progress)
├── lesson_data.py         # Lesson content and quiz questions
├── requirements.txt       # Python dependencies
├── templates/             # HTML templates
│   ├── base.html         # Base template with navigation
│   ├── login.html        # Login page
│   ├── register.html     # Registration page
│   ├── dashboard.html    # User dashboard
│   ├── lesson.html       # Lesson viewing page
│   ├── quiz.html         # Quiz taking page
│   ├── quiz_results.html # Quiz results display
│   ├── practice.html     # Practice game page
│   └── old_trainer.html  # Strategy tools page
├── static/               # Static assets
│   ├── styles.css        # All styling
│   ├── app.js           # Strategy advisor & counting trainer
│   └── practice.js      # Practice game logic
└── blackjack_trainer.db  # SQLite database (created on first run)
```

## Technical Details

### Backend (Flask)
- **Flask-SQLAlchemy**: Database ORM for user data and progress
- **Flask-Login**: User authentication and session management
- **SQLite**: Lightweight database for easy deployment
- Basic strategy engine with proper blackjack rules (6-8 decks, S17, DAS)

### Frontend
- Responsive HTML/CSS design with dark theme
- Vanilla JavaScript (no frameworks required)
- AJAX for game state management
- Real-time feedback and score tracking

### Database Schema
- **User**: Authentication and profile
- **Lesson**: Lesson content and metadata
- **QuizQuestion**: Quiz questions with multiple choice answers
- **UserProgress**: Tracks lesson completion, quiz scores, practice hands
- **GameSession**: Records each practice hand for statistics

## Development

### Adding New Lessons

Edit `lesson_data.py` to add new lessons:

```python
{
    "order": 7,
    "title": "Your New Lesson",
    "category": "basic_strategy",  # or "card_counting"
    "content": """<h3>Your Content</h3>...""",
    "quiz": [
        {
            "question": "Your question?",
            "option_a": "Answer A",
            "option_b": "Answer B",
            "option_c": "Answer C",
            "option_d": "Answer D",
            "correct_answer": "A",
            "explanation": "Why A is correct"
        }
    ]
}
```

Delete `blackjack_trainer.db` and restart to reinitialize with new lessons.

### Running in Production

For production deployment:

```bash
# Install production server
pip install gunicorn

# Run with gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

**Important**: Change the SECRET_KEY in `app.py` before deploying!

## Future Enhancements

- [ ] Split hands functionality
- [ ] Advanced card counting lessons (true count, bet sizing)
- [ ] Achievement system and badges
- [ ] Leaderboards and social features
- [ ] Multiple rule set support (H17, European, etc.)
- [ ] Mobile app version
- [ ] Detailed statistics and performance analytics
- [ ] Export progress reports

## License

This project is for educational purposes only. Practice responsible gaming.

## Credits

Developed as a progressive learning tool for mastering blackjack basic strategy and card counting fundamentals.

