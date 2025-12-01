from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    progress = db.relationship('UserProgress', backref='user', lazy=True, cascade='all, delete-orphan')
    game_sessions = db.relationship('GameSession', backref='user', lazy=True, cascade='all, delete-orphan')
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def get_current_lesson(self):
        """Get the next lesson the user should work on"""
        completed = {p.lesson_id for p in self.progress if p.completed}
        for lesson in Lesson.query.order_by(Lesson.order).all():
            if lesson.id not in completed:
                return lesson
        return None  # All lessons completed
    
    def is_lesson_unlocked(self, lesson_id):
        """Check if user can access this lesson"""
        lesson = Lesson.query.get(lesson_id)
        if not lesson:
            return False
        if lesson.order == 1:
            return True
        
        # Check if previous lesson is completed
        prev_lesson = Lesson.query.filter_by(order=lesson.order - 1).first()
        if prev_lesson:
            progress = UserProgress.query.filter_by(
                user_id=self.id, 
                lesson_id=prev_lesson.id
            ).first()
            return progress and progress.completed
        return True


class Lesson(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order = db.Column(db.Integer, nullable=False, unique=True)
    title = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(50), nullable=False)  # 'basic_strategy' or 'card_counting'
    content = db.Column(db.Text, nullable=False)
    
    # Relationships
    quiz_questions = db.relationship('QuizQuestion', backref='lesson', lazy=True, cascade='all, delete-orphan')
    progress_records = db.relationship('UserProgress', backref='lesson', lazy=True, cascade='all, delete-orphan')


class QuizQuestion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    lesson_id = db.Column(db.Integer, db.ForeignKey('lesson.id'), nullable=False)
    question = db.Column(db.Text, nullable=False)
    option_a = db.Column(db.String(200), nullable=False)
    option_b = db.Column(db.String(200), nullable=False)
    option_c = db.Column(db.String(200), nullable=False)
    option_d = db.Column(db.String(200), nullable=False)
    correct_answer = db.Column(db.String(1), nullable=False)  # 'A', 'B', 'C', or 'D'
    explanation = db.Column(db.Text)


class UserProgress(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    lesson_id = db.Column(db.Integer, db.ForeignKey('lesson.id'), nullable=False)
    
    # Progress tracking
    lesson_viewed = db.Column(db.Boolean, default=False)
    quiz_score = db.Column(db.Integer)  # Percentage
    quiz_attempts = db.Column(db.Integer, default=0)
    practice_hands_completed = db.Column(db.Integer, default=0)
    practice_hands_correct = db.Column(db.Integer, default=0)
    completed = db.Column(db.Boolean, default=False)
    completed_at = db.Column(db.DateTime)
    
    started_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    __table_args__ = (db.UniqueConstraint('user_id', 'lesson_id'),)


class GameSession(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    lesson_id = db.Column(db.Integer, db.ForeignKey('lesson.id'))
    
    # Game state
    player_cards = db.Column(db.String(100))  # JSON string
    dealer_cards = db.Column(db.String(100))  # JSON string
    player_action = db.Column(db.String(20))  # Hit, Stand, Double, Split
    correct_action = db.Column(db.String(20))
    was_correct = db.Column(db.Boolean)
    result = db.Column(db.String(20))  # Win, Loss, Push, Blackjack
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)
