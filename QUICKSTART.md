# Blackjack Trainer - Quick Start Guide

## 🎯 What You've Built

A fully functional progressive blackjack training web application with:

### Core Features
✅ **User Authentication System**
  - Registration and login
  - Secure password hashing
  - Session management

✅ **Progressive Learning System**
  - 6 structured lessons (basic strategy → card counting)
  - Sequential unlocking (complete one to unlock next)
  - Three-part lesson structure: Lesson → Quiz → Practice

✅ **Interactive Quizzes**
  - 3 questions per lesson
  - Multiple choice format
  - 70% passing score required
  - Detailed explanations for answers

✅ **Hands-On Practice Mode**
  - 10 practice hands per lesson
  - Real blackjack game engine
  - Instant feedback on decisions
  - Strategy hints and recommendations

✅ **User Dashboard**
  - Progress tracking and statistics
  - Lesson completion status
  - Performance metrics
  - Quick navigation to current lesson

## 🚀 Getting Started

### Installation
```bash
cd /root/blackjack_trainer
pip install -r requirements.txt
```

### Running the App
```bash
# Method 1: Direct
python3 app.py

# Method 2: Using the start script
./start.sh
```

The app will be available at: **http://127.0.0.1:5000**

### First Time Setup
1. Open browser to http://127.0.0.1:5000
2. Click "Register here"
3. Create your account
4. Login and start learning!

## 📚 Lesson Content

### Lesson 1: Introduction to Blackjack Basics
- Card values and hand types
- Basic actions (Hit, Stand, Double, Split)
- Dealer rules

### Lesson 2: Hard Totals 17+
- Always stand strategy
- Why it works mathematically

### Lesson 3: Hard Totals 13-16
- Dealer-dependent strategy
- Stiff hands management

### Lesson 4: Doubling Down
- When to double on 9, 10, 11
- Maximizing profit opportunities

### Lesson 5: Soft Hands Introduction
- Playing with Aces
- Aggressive vs conservative strategy

### Lesson 6: Card Counting Basics
- Hi-Lo counting system
- Running count concept
- When deck favors player

## 🎮 How to Use

### Learning Flow
Each lesson follows this progression:
1. **Read** - Study the strategy concepts
2. **Quiz** - Test your knowledge (70% to pass)
3. **Practice** - Play 10 hands applying what you learned
4. **Complete** - Unlock the next lesson!

### Practice Mode
- Click "Deal New Hand" to start
- Make your decision: Hit, Stand, or Double
- See immediate feedback on correctness
- View recommended action based on basic strategy
- Complete 10 hands to finish the lesson

### Dashboard
- Track overall progress
- See completion percentage
- Access any unlocked lesson
- Jump directly to quizzes or practice

## 🗂 Project Structure

```
blackjack_trainer/
├── app.py                    # Main Flask application
├── models.py                 # Database models
├── lesson_data.py            # Lesson content
├── requirements.txt          # Dependencies
├── start.sh                  # Startup script
├── blackjack_trainer.db      # SQLite database
├── templates/                # HTML templates
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── lesson.html
│   ├── quiz.html
│   ├── quiz_results.html
│   ├── practice.html
│   └── old_trainer.html
└── static/                   # CSS and JavaScript
    ├── styles.css
    ├── app.js
    └── practice.js
```

## 🛠 Technical Stack

- **Backend**: Flask, Flask-SQLAlchemy, Flask-Login
- **Database**: SQLite
- **Frontend**: HTML, CSS, Vanilla JavaScript
- **Authentication**: Password hashing with Werkzeug

## 📈 Adding New Content

### Adding a New Lesson

Edit `lesson_data.py` and add to `LESSONS_DATA`:

```python
{
    "order": 7,
    "title": "Your Lesson Title",
    "category": "basic_strategy",  # or "card_counting"
    "content": """
        <h3>Your Content</h3>
        <p>Lesson text...</p>
    """,
    "quiz": [
        {
            "question": "Your question?",
            "option_a": "Answer A",
            "option_b": "Answer B",
            "option_c": "Answer C",
            "option_d": "Answer D",
            "correct_answer": "A",  # A, B, C, or D
            "explanation": "Why this is correct"
        },
        # Add 2 more questions...
    ]
}
```

Then delete `blackjack_trainer.db` and restart the app to reinitialize.

## 🎨 Customization

### Styling
Edit `static/styles.css` to change:
- Color scheme (see CSS variables at top)
- Layout and spacing
- Button styles
- Card designs

### Game Rules
Edit the basic strategy logic in `app.py`:
- `recommend_action()` - Strategy recommendations
- `hand_total()` - Hand value calculation
- Deck configuration in `create_deck()`

## 🔒 Security Notes

**Before Production:**
1. Change `SECRET_KEY` in `app.py`
2. Use environment variables for sensitive data
3. Enable HTTPS
4. Use a production WSGI server (gunicorn)
5. Set up proper database backups

## 🐛 Troubleshooting

### Database Issues
```bash
# Reset database
rm blackjack_trainer.db
python3 app.py  # Will recreate and initialize
```

### Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Port Already in Use
```bash
# Kill process on port 5000
lsof -ti:5000 | xargs kill -9
```

## 🎯 Next Steps

Consider adding:
- [ ] Split functionality in practice mode
- [ ] True count calculation for card counting
- [ ] More advanced lessons (betting strategies, etc.)
- [ ] User statistics and graphs
- [ ] Achievement system
- [ ] Leaderboards
- [ ] Mobile responsive improvements
- [ ] Dark/light theme toggle

## 📞 Support

For issues or questions:
1. Check the README.md for detailed documentation
2. Review the code comments in app.py
3. Test in development mode with debug=True

## 🎉 Success!

Your blackjack training app is ready! Users can now:
- Create accounts
- Progress through structured lessons
- Take quizzes to test knowledge
- Practice with real gameplay
- Track their learning journey

**Happy Training! 🃏♠️♥️♣️♦️**
