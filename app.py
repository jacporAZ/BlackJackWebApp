
from flask import Flask, render_template, request, jsonify
from typing import List

app = Flask(__name__)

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

@app.get("/")
def index():
    return render_template("index.html", ranks=RANKS)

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

# Hi-Lo count helper for client reference (optional API)
HI_LO = {
    "2": 1, "3": 1, "4": 1, "5": 1, "6": 1,
    "7": 0, "8": 0, "9": 0,
    "10": -1, "J": -1, "Q": -1, "K": -1, "A": -1
}

@app.get("/api/hi_lo_map")
def hi_lo_map():
    return jsonify(HI_LO)

if __name__ == "__main__":
    app.run(debug=True)
