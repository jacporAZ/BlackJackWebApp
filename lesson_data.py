"""
Lesson content and quiz data for the Blackjack Trainer
"""

LESSONS_DATA = [
    {
        "order": 1,
        "title": "Introduction to Blackjack Basics",
        "category": "basic_strategy",
        "content": """
<h3>Welcome to Blackjack Training!</h3>

<p>Blackjack is a card game where the goal is to beat the dealer by getting a hand value as close to 21 as possible without going over.</p>

<h4>Card Values:</h4>
<ul>
    <li><strong>Number cards (2-10):</strong> Worth their face value</li>
    <li><strong>Face cards (J, Q, K):</strong> Worth 10 points</li>
    <li><strong>Aces:</strong> Worth 1 or 11, whichever is better for your hand</li>
</ul>

<h4>Hand Types:</h4>
<ul>
    <li><strong>Hard hand:</strong> A hand without an Ace, or where the Ace counts as 1</li>
    <li><strong>Soft hand:</strong> A hand with an Ace counting as 11</li>
    <li><strong>Blackjack:</strong> An Ace and a 10-value card (pays 3:2)</li>
</ul>

<h4>Basic Actions:</h4>
<ul>
    <li><strong>Hit:</strong> Take another card</li>
    <li><strong>Stand:</strong> Keep your current hand</li>
    <li><strong>Double Down:</strong> Double your bet and take exactly one more card</li>
    <li><strong>Split:</strong> If you have a pair, split into two separate hands</li>
</ul>

<p>The dealer must hit on 16 or less and stand on 17 or more. Your goal is to make better decisions than these fixed rules!</p>
""",
        "quiz": [
            {
                "question": "What is the value of a King in Blackjack?",
                "option_a": "11",
                "option_b": "10",
                "option_c": "13",
                "option_d": "1",
                "correct_answer": "B",
                "explanation": "All face cards (Jack, Queen, King) are worth 10 points."
            },
            {
                "question": "What is a 'soft' hand?",
                "option_a": "A hand with only number cards",
                "option_b": "A hand worth less than 12",
                "option_c": "A hand with an Ace counting as 11",
                "option_d": "A hand with two of the same card",
                "correct_answer": "C",
                "explanation": "A soft hand contains an Ace that can be counted as 11 without busting."
            },
            {
                "question": "What must the dealer do with a hand of 16?",
                "option_a": "Stand",
                "option_b": "Hit",
                "option_c": "Double down",
                "option_d": "Split",
                "correct_answer": "B",
                "explanation": "The dealer must hit on 16 or less and stand on 17 or more."
            }
        ]
    },
    {
        "order": 2,
        "title": "Hard Totals: 17 and Above",
        "category": "basic_strategy",
        "content": """
<h3>Strategy for Strong Hands</h3>

<p>When you have a hard total of 17 or higher, your hand is already strong. The basic strategy is straightforward:</p>

<h4>Always Stand on Hard 17+</h4>
<p>Whether you have 17, 18, 19, or 20, you should <strong>always stand</strong>, regardless of what the dealer is showing.</p>

<h4>Why?</h4>
<ul>
    <li>With 17+, you have a competitive hand</li>
    <li>Taking another card carries too much risk of busting</li>
    <li>Even against a dealer's strong upcard, standing is the mathematically correct play</li>
</ul>

<h4>Examples:</h4>
<ul>
    <li>You have 10-7 (hard 17), dealer shows A → <strong>Stand</strong></li>
    <li>You have K-Q (hard 20), dealer shows 6 → <strong>Stand</strong></li>
    <li>You have 9-8 (hard 17), dealer shows 10 → <strong>Stand</strong></li>
</ul>

<p><strong>Remember:</strong> Never hit on hard 17 or higher. This is one of the easiest rules in basic strategy!</p>
""",
        "quiz": [
            {
                "question": "You have a hard 18 and the dealer shows a 10. What should you do?",
                "option_a": "Hit",
                "option_b": "Stand",
                "option_c": "Double down",
                "option_d": "Surrender",
                "correct_answer": "B",
                "explanation": "Always stand on hard 17 or higher, regardless of dealer's upcard."
            },
            {
                "question": "You have K-7 (hard 17) and the dealer shows an Ace. What should you do?",
                "option_a": "Hit to try to improve",
                "option_b": "Stand",
                "option_c": "Double down",
                "option_d": "Split",
                "correct_answer": "B",
                "explanation": "Even against a dealer Ace, you must stand on hard 17+. Hitting risks busting."
            },
            {
                "question": "What is the minimum hard total where you should always stand?",
                "option_a": "16",
                "option_b": "17",
                "option_c": "18",
                "option_d": "19",
                "correct_answer": "B",
                "explanation": "Hard 17 is the threshold. Always stand on hard 17 or higher."
            }
        ]
    },
    {
        "order": 3,
        "title": "Hard Totals: 13-16 Strategy",
        "category": "basic_strategy",
        "content": """
<h3>Playing Stiff Hands</h3>

<p>Hands totaling 13-16 are called "stiff hands" because they can easily bust with one more card. Strategy depends heavily on the dealer's upcard.</p>

<h4>The Strategy:</h4>
<ul>
    <li><strong>Hard 13-16 vs Dealer 2-6:</strong> Stand (dealer is weak)</li>
    <li><strong>Hard 13-16 vs Dealer 7-A:</strong> Hit (dealer is strong)</li>
</ul>

<h4>Why This Works:</h4>
<p><strong>Against weak dealer cards (2-6):</strong> The dealer is likely to bust. Stand and let them take the risk.</p>

<p><strong>Against strong dealer cards (7-A):</strong> The dealer likely has a strong hand. You must improve your stiff hand, even though it's risky.</p>

<h4>Special Note on 12:</h4>
<p>Hard 12 is slightly different:</p>
<ul>
    <li><strong>Hard 12 vs Dealer 4-6:</strong> Stand</li>
    <li><strong>Hard 12 vs Dealer 2-3, 7-A:</strong> Hit</li>
</ul>

<h4>Examples:</h4>
<ul>
    <li>You have 10-5 (15), dealer shows 6 → <strong>Stand</strong></li>
    <li>You have 9-7 (16), dealer shows K → <strong>Hit</strong></li>
    <li>You have 10-3 (13), dealer shows 3 → <strong>Stand</strong></li>
    <li>You have 10-2 (12), dealer shows 3 → <strong>Hit</strong></li>
</ul>
""",
        "quiz": [
            {
                "question": "You have 10-5 (hard 15) and the dealer shows 5. What should you do?",
                "option_a": "Hit",
                "option_b": "Stand",
                "option_c": "Double down",
                "option_d": "Split",
                "correct_answer": "B",
                "explanation": "Stand on 13-16 when dealer shows 2-6. The dealer is likely to bust."
            },
            {
                "question": "You have 9-7 (hard 16) and the dealer shows 9. What should you do?",
                "option_a": "Hit",
                "option_b": "Stand",
                "option_c": "Double down",
                "option_d": "Surrender",
                "correct_answer": "A",
                "explanation": "Hit on 13-16 when dealer shows 7-A. You need to improve against strong dealer cards."
            },
            {
                "question": "You have 10-2 (hard 12) and the dealer shows 2. What should you do?",
                "option_a": "Stand",
                "option_b": "Hit",
                "option_c": "Double down",
                "option_d": "Split",
                "correct_answer": "B",
                "explanation": "Hard 12 vs 2-3 requires hitting. Only stand on hard 12 against dealer 4-6."
            }
        ]
    },
    {
        "order": 4,
        "title": "Doubling Down on Hard Totals",
        "category": "basic_strategy",
        "content": """
<h3>When to Double Your Bet</h3>

<p>Doubling down means doubling your bet in exchange for receiving exactly one more card. This is a powerful move when you have the advantage!</p>

<h4>Double Down Rules:</h4>
<ul>
    <li><strong>Hard 11:</strong> Double vs dealer 2-10, Hit vs Ace</li>
    <li><strong>Hard 10:</strong> Double vs dealer 2-9, Hit vs 10 or Ace</li>
    <li><strong>Hard 9:</strong> Double vs dealer 3-6, Hit otherwise</li>
</ul>

<h4>Why Double Down?</h4>
<p>When you have 9, 10, or 11, you have a great chance of getting a high-value card (10, J, Q, K, or A). If the dealer is weak (showing a bust card), doubling down maximizes your profit.</p>

<h4>Key Concepts:</h4>
<ul>
    <li><strong>11 is best:</strong> You can't bust with one card, and you have the highest chance of getting 21</li>
    <li><strong>10 is great:</strong> Very likely to make a strong hand (20)</li>
    <li><strong>9 is conditional:</strong> Only double when dealer is weak (3-6)</li>
</ul>

<h4>Examples:</h4>
<ul>
    <li>You have 6-5 (11), dealer shows 7 → <strong>Double down</strong></li>
    <li>You have 8-2 (10), dealer shows 8 → <strong>Double down</strong></li>
    <li>You have 5-4 (9), dealer shows 5 → <strong>Double down</strong></li>
    <li>You have 6-5 (11), dealer shows A → <strong>Hit</strong> (don't double)</li>
    <li>You have 5-4 (9), dealer shows 8 → <strong>Hit</strong> (don't double)</li>
</ul>
""",
        "quiz": [
            {
                "question": "You have 6-5 (11) and the dealer shows 9. What should you do?",
                "option_a": "Hit",
                "option_b": "Stand",
                "option_c": "Double down",
                "option_d": "Split",
                "correct_answer": "C",
                "explanation": "Always double down on 11 vs dealer 2-10. You can't bust and have excellent odds."
            },
            {
                "question": "You have 7-3 (10) and the dealer shows a King. What should you do?",
                "option_a": "Double down",
                "option_b": "Hit",
                "option_c": "Stand",
                "option_d": "Surrender",
                "correct_answer": "B",
                "explanation": "Double on hard 10 vs 2-9 only. Against 10 or Ace, just hit."
            },
            {
                "question": "You have 5-4 (9) and the dealer shows 7. What should you do?",
                "option_a": "Double down",
                "option_b": "Hit",
                "option_c": "Stand",
                "option_d": "Split",
                "correct_answer": "B",
                "explanation": "Only double on 9 vs dealer 3-6. Against 7 or higher, just hit."
            }
        ]
    },
    {
        "order": 5,
        "title": "Soft Hands: Introduction",
        "category": "basic_strategy",
        "content": """
<h3>Playing Hands with Aces</h3>

<p>Soft hands contain an Ace counted as 11. They're called "soft" because you can't bust with one hit - if you go over 21, the Ace converts to 1.</p>

<h4>Why Soft Hands Are Special:</h4>
<ul>
    <li>You have a "free" card - you can't bust on the next hit</li>
    <li>This allows for more aggressive play</li>
    <li>You can often double down for extra profit</li>
</ul>

<h4>Basic Soft Hand Strategy:</h4>
<ul>
    <li><strong>Soft 19-20 (A,8-A,9):</strong> Always stand - you already have a great hand</li>
    <li><strong>Soft 18 (A,7):</strong> More complex - depends on dealer's card</li>
    <li><strong>Soft 17 and below (A,2-A,6):</strong> Usually hit or double - your hand needs improvement</li>
</ul>

<h4>The Big Difference:</h4>
<p>Compare these scenarios:</p>
<ul>
    <li><strong>Hard 16:</strong> Very dangerous to hit (risk of busting)</li>
    <li><strong>Soft 16 (A,5):</strong> Safe to hit or double - no bust risk!</li>
</ul>

<h4>Examples:</h4>
<ul>
    <li>You have A-8 (soft 19), dealer shows 6 → <strong>Stand</strong></li>
    <li>You have A-5 (soft 16), dealer shows 5 → <strong>Double</strong> (or hit if can't double)</li>
    <li>You have A-3 (soft 14), dealer shows 9 → <strong>Hit</strong></li>
</ul>

<p>In the next lessons, we'll learn the detailed strategy for each soft hand!</p>
""",
        "quiz": [
            {
                "question": "Why are soft hands called 'soft'?",
                "option_a": "They're easy to play",
                "option_b": "You can't bust on the next hit",
                "option_c": "They always win",
                "option_d": "The Ace is soft to touch",
                "correct_answer": "B",
                "explanation": "Soft hands can't bust with one hit because the Ace can convert from 11 to 1."
            },
            {
                "question": "You have A-9 (soft 20). What should you do?",
                "option_a": "Hit to try for 21",
                "option_b": "Double down",
                "option_c": "Stand",
                "option_d": "Split",
                "correct_answer": "C",
                "explanation": "Always stand on soft 19 or 20. These are already excellent hands."
            },
            {
                "question": "Which hand allows for more aggressive play?",
                "option_a": "Hard 16",
                "option_b": "Soft 16",
                "option_c": "Both are the same",
                "option_d": "Neither should be played aggressively",
                "correct_answer": "B",
                "explanation": "Soft 16 (A,5) can't bust with one hit, allowing for aggressive doubling or hitting."
            }
        ]
    },
    {
        "order": 6,
        "title": "Introduction to Card Counting",
        "category": "card_counting",
        "content": """
<h3>What is Card Counting?</h3>

<p>Card counting is a strategy that helps you determine when the remaining deck favors the player or the dealer.</p>

<h4>The Hi-Lo System:</h4>
<p>The most popular counting system assigns values to cards:</p>
<ul>
    <li><strong>Low cards (2-6): +1</strong> - Bad for player, good when they're gone</li>
    <li><strong>Neutral cards (7-9): 0</strong> - No effect on count</li>
    <li><strong>High cards (10-K, A): -1</strong> - Good for player, bad when they're gone</li>
</ul>

<h4>The Running Count:</h4>
<p>Start at 0 when the shoe begins. Add or subtract as each card is dealt:</p>
<ul>
    <li>See a 5? Add +1</li>
    <li>See a King? Subtract -1</li>
    <li>See an 8? Count stays the same</li>
</ul>

<h4>Why It Works:</h4>
<ul>
    <li><strong>Positive count:</strong> More high cards left = player advantage
        <ul>
            <li>More blackjacks (paid 3:2)</li>
            <li>Better doubling down opportunities</li>
            <li>Dealer busts more often</li>
        </ul>
    </li>
    <li><strong>Negative count:</strong> More low cards left = dealer advantage
        <ul>
            <li>Fewer blackjacks</li>
            <li>Player busts more often</li>
            <li>Dealer makes more hands</li>
        </ul>
    </li>
</ul>

<h4>Practice Example:</h4>
<p>Cards dealt: 3, K, 7, 5, Q, 2</p>
<ul>
    <li>3: +1 (count = +1)</li>
    <li>K: -1 (count = 0)</li>
    <li>7: 0 (count = 0)</li>
    <li>5: +1 (count = +1)</li>
    <li>Q: -1 (count = 0)</li>
    <li>2: +1 (count = +1)</li>
</ul>
<p>Final running count: +1</p>

<p><strong>Note:</strong> Card counting is legal but casinos may ask you to leave if they suspect you're counting!</p>
""",
        "quiz": [
            {
                "question": "In the Hi-Lo system, what value do you assign to a 5?",
                "option_a": "-1",
                "option_b": "0",
                "option_c": "+1",
                "option_d": "+2",
                "correct_answer": "C",
                "explanation": "Low cards (2-6) are assigned +1 because they favor the dealer."
            },
            {
                "question": "You're counting and see: 4, K, 8, 3. Starting from 0, what's the count?",
                "option_a": "0",
                "option_b": "+1",
                "option_c": "+2",
                "option_d": "-1",
                "correct_answer": "B",
                "explanation": "4 (+1), K (-1), 8 (0), 3 (+1) = +1 total."
            },
            {
                "question": "When is the deck most favorable for the player?",
                "option_a": "When the count is negative",
                "option_b": "When the count is zero",
                "option_c": "When the count is positive",
                "option_d": "The count doesn't matter",
                "correct_answer": "C",
                "explanation": "A positive count means more high cards remain, which favors the player."
            }
        ]
    }
]
