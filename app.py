
from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, session
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from typing import List
import random
import json
from datetime import datetime
from models import db, User, Lesson, QuizQuestion, UserProgress, GameSession
from lesson_data import LESSONS_DATA

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-this-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blackjack_trainer.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

RANKS = ["2","3","4","5","6","7","8","9","10","J","Q","K","A"]

def card_value(rank: str) -> int:
    if rank in ["J","Q","K","10"]:
        return 10
    if rank == "A":
        return 11
    return int(rank)

def is_pair(cards: List[str]) -> bool:
    return len(cards) == 2 and cards[0] == cards[1]

def hand_total(cards: List[str]):
    """Return (total, soft) where soft means an Ace counted as 11 without busting."""
    total = 0
    aces = 0
    for c in cards:
        v = card_value(c)
        if c == "A":
            aces += 1
        total += v
    # Reduce Aces from 11 to 1 as needed
    soft = False
    while total > 21 and aces:
        total -= 10
        aces -= 1
    if aces > 0:  # At least one Ace still counted as 11
        soft = total <= 21
    return total, soft

def recommend_action(player_cards: List[str], dealer_up: str, can_split: bool=True) -> str:
    """Basic strategy for 6-8 decks, dealer stands on soft 17, DAS allowed, no surrender.
       Returns a recommended action: 'Hit', 'Stand', 'Double', or 'Split'.
    """
    dealer = dealer_up
    # Treat face cards as 10 for upcard logic
    dealer_val = 11 if dealer == "A" else (10 if dealer in ["10", "J", "Q", "K"] else int(dealer))

    # Pair logic
    if can_split and is_pair(player_cards):
        r = player_cards[0]
        if r == "A": return "Split"
        if r == "8": return "Split"
        if r == "10" or r in ["J","Q","K"]: return "Stand"
        if r == "9":
            return "Split" if dealer_val in [2,3,4,5,6,8,9] else "Stand"
        if r == "7":
            return "Split" if dealer_val in [2,3,4,5,6,7] else "Hit"
        if r == "6":
            return "Split" if dealer_val in [2,3,4,5,6] else "Hit"
        if r == "5":
            # Treat as hard 10
            return "Double" if dealer_val in [2,3,4,5,6,7,8,9] else "Hit"
        if r == "4":
            return "Split" if dealer_val in [5,6] else "Hit"
        if r in ["2","3"]:
            return "Split" if dealer_val in [2,3,4,5,6,7] else "Hit"

    total, soft = hand_total(player_cards)

    # Soft totals
    if soft and any(c == "A" for c in player_cards):
        # Normalize soft totals by the non-ace card value
        # Determine the value of non-ace when counting one Ace as 11
        other_total = total - 11
        # We only care about totals 13-20 (A,2 .. A,9)
        if total >= 20:  # A,9 or better
            return "Stand"
        if total == 19:  # A,8
            # Some tables double vs 6; we keep it simple: stand
            return "Stand"
        if total == 18:  # A,7
            if dealer_val in [3,4,5,6]:
                return "Double"
            if dealer_val in [2,7,8]:
                return "Stand"
            return "Hit"
        if total == 17:  # A,6
            return "Double" if dealer_val in [3,4,5,6] else "Hit"
        if total in [16,15]:  # A,5 / A,4
            return "Double" if dealer_val in [4,5,6] else "Hit"
        if total in [14,13]:  # A,3 / A,2
            return "Double" if dealer_val in [5,6] else "Hit"

    # Hard totals
    if total >= 17:
        return "Stand"
    if total == 16:
        return "Stand" if dealer_val in [2,3,4,5,6] else "Hit"
    if total == 15:
        return "Stand" if dealer_val in [2,3,4,5,6] else "Hit"
    if total in [13,14]:
        return "Stand" if dealer_val in [2,3,4,5,6] else "Hit"
    if total == 12:
        return "Stand" if dealer_val in [4,5,6] else "Hit"
    if total == 11:
        return "Double" if dealer_val != 11 else "Hit"
    if total == 10:
        return "Double" if dealer_val in [2,3,4,5,6,7,8,9] else "Hit"
    if total == 9:
        return "Double" if dealer_val in [3,4,5,6] else "Hit"
    return "Hit"


# Hi-Lo count helper for client reference (optional API)
HI_LO = {
    "2": 1, "3": 1, "4": 1, "5": 1, "6": 1,
    "7": 0, "8": 0, "9": 0,
    "10": -1, "J": -1, "Q": -1, "K": -1, "A": -1
}


# ========== Authentication Routes ==========

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'error')
            return redirect(url_for('register'))
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered', 'error')
            return redirect(url_for('register'))
        
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user)
            next_page = request.args.get('next')
            return redirect(next_page or url_for('dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')


@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'success')
    return redirect(url_for('login'))


# ========== Dashboard & Main Routes ==========

@app.get("/")
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))


@app.get("/dashboard")
@login_required
def dashboard():
    # Get all lessons with progress
    lessons = Lesson.query.order_by(Lesson.order).all()
    progress_dict = {}
    
    for lesson in lessons:
        progress = UserProgress.query.filter_by(
            user_id=current_user.id,
            lesson_id=lesson.id
        ).first()
        progress_dict[lesson.id] = progress
    
    # Calculate stats
    total_lessons = len(lessons)
    completed_lessons = sum(1 for p in progress_dict.values() if p and p.completed)
    
    # Get current lesson
    current_lesson = current_user.get_current_lesson()
    
    # Get recent game sessions
    recent_games = GameSession.query.filter_by(
        user_id=current_user.id
    ).order_by(GameSession.created_at.desc()).limit(10).all()
    
    return render_template('dashboard.html', 
                         lessons=lessons,
                         progress_dict=progress_dict,
                         total_lessons=total_lessons,
                         completed_lessons=completed_lessons,
                         current_lesson=current_lesson,
                         recent_games=recent_games)


# ========== Lesson Routes ==========

@app.get("/lesson/<int:lesson_id>")
@login_required
def view_lesson(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    
    # Check if lesson is unlocked
    if not current_user.is_lesson_unlocked(lesson_id):
        flash('Complete the previous lesson first!', 'error')
        return redirect(url_for('dashboard'))
    
    # Get or create progress
    progress = UserProgress.query.filter_by(
        user_id=current_user.id,
        lesson_id=lesson_id
    ).first()
    
    if not progress:
        progress = UserProgress(user_id=current_user.id, lesson_id=lesson_id)
        db.session.add(progress)
    
    progress.lesson_viewed = True
    db.session.commit()
    
    return render_template('lesson.html', lesson=lesson, progress=progress)


@app.get("/quiz/<int:lesson_id>")
@login_required
def take_quiz(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    
    if not current_user.is_lesson_unlocked(lesson_id):
        flash('Complete the previous lesson first!', 'error')
        return redirect(url_for('dashboard'))
    
    questions = QuizQuestion.query.filter_by(lesson_id=lesson_id).all()
    progress = UserProgress.query.filter_by(
        user_id=current_user.id,
        lesson_id=lesson_id
    ).first()
    
    if not progress:
        progress = UserProgress(user_id=current_user.id, lesson_id=lesson_id)
        db.session.add(progress)
        db.session.commit()
    
    return render_template('quiz.html', lesson=lesson, questions=questions, progress=progress)


@app.post("/quiz/<int:lesson_id>/submit")
@login_required
def submit_quiz(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    questions = QuizQuestion.query.filter_by(lesson_id=lesson_id).all()
    
    # Get user answers
    score = 0
    results = []
    
    for question in questions:
        user_answer = request.form.get(f'question_{question.id}')
        is_correct = user_answer == question.correct_answer
        if is_correct:
            score += 1
        
        results.append({
            'question': question.question,
            'user_answer': user_answer,
            'correct_answer': question.correct_answer,
            'is_correct': is_correct,
            'explanation': question.explanation
        })
    
    # Calculate percentage
    percentage = int((score / len(questions)) * 100) if questions else 0
    
    # Update progress
    progress = UserProgress.query.filter_by(
        user_id=current_user.id,
        lesson_id=lesson_id
    ).first()
    
    if not progress:
        progress = UserProgress(user_id=current_user.id, lesson_id=lesson_id)
        db.session.add(progress)
    
    progress.quiz_score = percentage
    progress.quiz_attempts += 1
    db.session.commit()
    
    passed = percentage >= 70  # 70% to pass
    
    return render_template('quiz_results.html', 
                         lesson=lesson,
                         results=results,
                         score=score,
                         total=len(questions),
                         percentage=percentage,
                         passed=passed,
                         progress=progress)


@app.get("/practice/<int:lesson_id>")
@login_required
def practice_game(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    
    if not current_user.is_lesson_unlocked(lesson_id):
        flash('Complete the previous lesson first!', 'error')
        return redirect(url_for('dashboard'))
    
    progress = UserProgress.query.filter_by(
        user_id=current_user.id,
        lesson_id=lesson_id
    ).first()
    
    if not progress:
        progress = UserProgress(user_id=current_user.id, lesson_id=lesson_id)
        db.session.add(progress)
        db.session.commit()
    
    # Check if quiz passed
    if not progress.quiz_score or progress.quiz_score < 70:
        flash('Pass the quiz first before practice!', 'error')
        return redirect(url_for('take_quiz', lesson_id=lesson_id))
    
    return render_template('practice.html', lesson=lesson, progress=progress)


@app.post("/practice/<int:lesson_id>/complete")
@login_required
def complete_lesson(lesson_id):
    progress = UserProgress.query.filter_by(
        user_id=current_user.id,
        lesson_id=lesson_id
    ).first()
    
    if progress and not progress.completed:
        # Check if requirements are met
        if (progress.lesson_viewed and 
            progress.quiz_score and progress.quiz_score >= 70 and
            progress.practice_hands_completed >= 10):
            
            progress.completed = True
            progress.completed_at = datetime.utcnow()
            db.session.commit()
            
            return jsonify({'success': True, 'message': 'Lesson completed!'})
    
    return jsonify({'success': False, 'message': 'Requirements not met'})


# ========== Game API Routes ==========

@app.post("/api/game/new")
@login_required
def new_game():
    """Start a new practice hand"""
    lesson_id = request.json.get('lesson_id')
    
    # Create a new deck and deal
    deck = create_deck()
    player_cards = [deck.pop(), deck.pop()]
    dealer_cards = [deck.pop(), deck.pop()]
    
    # Store in session
    session['deck'] = deck
    session['player_cards'] = player_cards
    session['dealer_cards'] = dealer_cards
    session['game_over'] = False
    
    # Calculate recommendation
    recommendation = recommend_action(player_cards, dealer_cards[0])
    
    return jsonify({
        'player_cards': player_cards,
        'dealer_upcard': dealer_cards[0],
        'recommendation': recommendation,
        'player_total': hand_total(player_cards)[0],
        'player_soft': hand_total(player_cards)[1]
    })


@app.post("/api/game/action")
@login_required
def game_action():
    """Handle player action"""
    action = request.json.get('action')
    lesson_id = request.json.get('lesson_id')
    
    player_cards = session.get('player_cards', [])
    dealer_cards = session.get('dealer_cards', [])
    deck = session.get('deck', [])
    
    if not player_cards or session.get('game_over'):
        return jsonify({'error': 'No active game'}), 400
    
    # Get correct action
    correct_action = recommend_action(player_cards, dealer_cards[0])
    was_correct = action == correct_action
    
    # Process action
    result = {
        'was_correct': was_correct,
        'correct_action': correct_action
    }
    
    if action == 'Hit':
        player_cards.append(deck.pop())
        session['player_cards'] = player_cards
        player_total, player_soft = hand_total(player_cards)
        
        if player_total > 21:
            session['game_over'] = True
            result['game_over'] = True
            result['outcome'] = 'bust'
            result['message'] = 'Bust! You lose.'
        else:
            result['player_cards'] = player_cards
            result['player_total'] = player_total
            result['player_soft'] = player_soft
            result['new_recommendation'] = recommend_action(player_cards, dealer_cards[0], can_split=False)
    
    elif action == 'Stand':
        # Play dealer's hand
        dealer_total, _ = hand_total(dealer_cards)
        while dealer_total < 17:
            dealer_cards.append(deck.pop())
            dealer_total, _ = hand_total(dealer_cards)
        
        player_total, _ = hand_total(player_cards)
        
        session['game_over'] = True
        result['game_over'] = True
        result['dealer_cards'] = dealer_cards
        result['dealer_total'] = dealer_total
        result['player_total'] = player_total
        
        if dealer_total > 21:
            result['outcome'] = 'win'
            result['message'] = 'Dealer busts! You win!'
        elif player_total > dealer_total:
            result['outcome'] = 'win'
            result['message'] = 'You win!'
        elif player_total < dealer_total:
            result['outcome'] = 'loss'
            result['message'] = 'Dealer wins.'
        else:
            result['outcome'] = 'push'
            result['message'] = 'Push (tie).'
    
    elif action == 'Double':
        player_cards.append(deck.pop())
        player_total, _ = hand_total(player_cards)
        
        if player_total > 21:
            session['game_over'] = True
            result['game_over'] = True
            result['outcome'] = 'bust'
            result['message'] = 'Bust! You lose.'
            result['player_cards'] = player_cards
            result['player_total'] = player_total
        else:
            # Play dealer's hand
            dealer_total, _ = hand_total(dealer_cards)
            while dealer_total < 17:
                dealer_cards.append(deck.pop())
                dealer_total, _ = hand_total(dealer_cards)
            
            session['game_over'] = True
            result['game_over'] = True
            result['dealer_cards'] = dealer_cards
            result['dealer_total'] = dealer_total
            result['player_cards'] = player_cards
            result['player_total'] = player_total
            
            if dealer_total > 21:
                result['outcome'] = 'win'
                result['message'] = 'Dealer busts! You win double!'
            elif player_total > dealer_total:
                result['outcome'] = 'win'
                result['message'] = 'You win double!'
            elif player_total < dealer_total:
                result['outcome'] = 'loss'
                result['message'] = 'Dealer wins. Double loss.'
            else:
                result['outcome'] = 'push'
                result['message'] = 'Push (tie).'
    
    # Update progress if game is over
    if result.get('game_over') and lesson_id:
        progress = UserProgress.query.filter_by(
            user_id=current_user.id,
            lesson_id=lesson_id
        ).first()
        
        if progress:
            progress.practice_hands_completed += 1
            if was_correct:
                progress.practice_hands_correct += 1
            db.session.commit()
        
        # Save game session
        game_session = GameSession(
            user_id=current_user.id,
            lesson_id=lesson_id,
            player_cards=json.dumps(player_cards),
            dealer_cards=json.dumps(dealer_cards),
            player_action=action,
            correct_action=correct_action,
            was_correct=was_correct,
            result=result.get('outcome'),
            is_active=False
        )
        db.session.add(game_session)
        db.session.commit()
    
    return jsonify(result)


def create_deck():
    """Create a shuffled deck (6 decks)"""
    deck = RANKS * 24  # 6 decks
    random.shuffle(deck)
    return list(deck)


@app.get("/old-trainer")
@login_required
def old_trainer():
    """Keep the old strategy advisor and counting trainer"""
    return render_template("old_trainer.html", ranks=RANKS)


@app.post("/api/decision")
def decision():
    data = request.get_json(force=True)
    player = data.get("player", [])
    dealer = data.get("dealer", "")
    can_split = bool(data.get("can_split", True))
    if not player or not dealer:
        return jsonify({"error": "Provide 'player' (list of ranks) and 'dealer' (rank)."}), 400
    try:
        rec = recommend_action(player, dealer, can_split)
        total, soft = hand_total(player)
        return jsonify({"recommendation": rec, "total": total, "soft": soft})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        # Initialize lessons if database is empty
        if Lesson.query.count() == 0:
            print("Initializing lessons...")
            for lesson_data in LESSONS_DATA:
                lesson = Lesson(
                    order=lesson_data['order'],
                    title=lesson_data['title'],
                    category=lesson_data['category'],
                    content=lesson_data['content']
                )
                db.session.add(lesson)
                db.session.flush()  # Get the lesson ID
                
                # Add quiz questions
                for q_data in lesson_data['quiz']:
                    question = QuizQuestion(
                        lesson_id=lesson.id,
                        question=q_data['question'],
                        option_a=q_data['option_a'],
                        option_b=q_data['option_b'],
                        option_c=q_data['option_c'],
                        option_d=q_data['option_d'],
                        correct_answer=q_data['correct_answer'],
                        explanation=q_data.get('explanation', '')
                    )
                    db.session.add(question)
            
            db.session.commit()
            print("Lessons initialized!")
    
    app.run(host='0.0.0.0', port=5000, debug=True)

