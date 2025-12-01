// Practice game JavaScript
let currentGame = null;
let gameActive = false;

document.addEventListener('DOMContentLoaded', () => {
  const btnNewHand = document.getElementById('btn-new-hand');
  const btnHit = document.getElementById('btn-hit');
  const btnStand = document.getElementById('btn-stand');
  const btnDouble = document.getElementById('btn-double');

  if (btnNewHand) btnNewHand.addEventListener('click', dealNewHand);
  if (btnHit) btnHit.addEventListener('click', () => makeAction('Hit'));
  if (btnStand) btnStand.addEventListener('click', () => makeAction('Stand'));
  if (btnDouble) btnDouble.addEventListener('click', () => makeAction('Double'));
});

async function dealNewHand() {
  try {
    const response = await fetch('/api/game/new', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ lesson_id: LESSON_ID })
    });
    
    const data = await response.json();
    currentGame = data;
    gameActive = true;
    
    displayGame(data);
    enableControls();
    showRecommendation(data.recommendation);
    clearFeedback();
    
  } catch (error) {
    console.error('Error dealing new hand:', error);
    showFeedback('Error dealing cards. Please try again.', 'error');
  }
}

async function makeAction(action) {
  if (!gameActive) return;
  
  disableControls();
  
  try {
    const response = await fetch('/api/game/action', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ 
        action: action,
        lesson_id: LESSON_ID 
      })
    });
    
    const data = await response.json();
    
    // Show feedback on decision
    if (data.was_correct) {
      showFeedback(`✓ Correct! ${action} was the right play.`, 'correct');
      handsCorrect++;
    } else {
      showFeedback(`✗ Not quite. The correct play was: ${data.correct_action}`, 'incorrect');
    }
    
    // Update display
    if (data.player_cards) {
      displayPlayerCards(data.player_cards);
      displayPlayerTotal(data.player_total, data.player_soft);
    }
    
    if (data.game_over) {
      gameActive = false;
      handsCompleted++;
      
      if (data.dealer_cards) {
        displayDealerCards(data.dealer_cards);
        displayDealerTotal(data.dealer_total);
      }
      
      showGameResult(data.outcome, data.message);
      updateStats();
      
      // Check if lesson is complete
      if (handsCompleted >= 10) {
        setTimeout(() => checkLessonComplete(), 1500);
      }
    } else if (data.new_recommendation) {
      showRecommendation(data.new_recommendation);
      enableControls();
    }
    
  } catch (error) {
    console.error('Error making action:', error);
    showFeedback('Error processing action. Please try again.', 'error');
    enableControls();
  }
}

function displayGame(data) {
  displayPlayerCards(data.player_cards);
  displayPlayerTotal(data.player_total, data.player_soft);
  displayDealerCards([data.dealer_upcard]);
  document.getElementById('dealer-total').textContent = '';
}

function displayPlayerCards(cards) {
  const container = document.getElementById('player-cards');
  container.innerHTML = cards.map(card => 
    `<div class="playing-card">${card}</div>`
  ).join('');
}

function displayDealerCards(cards) {
  const container = document.getElementById('dealer-cards');
  container.innerHTML = cards.map(card => 
    `<div class="playing-card">${card}</div>`
  ).join('');
}

function displayPlayerTotal(total, soft) {
  const label = soft ? 'Soft' : 'Hard';
  document.getElementById('player-total').textContent = `${label} ${total}`;
}

function displayDealerTotal(total) {
  document.getElementById('dealer-total').textContent = `Total: ${total}`;
}

function showRecommendation(action) {
  const recElement = document.getElementById('recommendation');
  recElement.innerHTML = `<strong>Hint:</strong> Basic strategy suggests: <span class="highlight">${action}</span>`;
  recElement.style.display = 'block';
}

function showFeedback(message, type) {
  const feedback = document.getElementById('game-feedback');
  feedback.textContent = message;
  feedback.className = `game-feedback ${type}`;
  feedback.style.display = 'block';
}

function showGameResult(outcome, message) {
  const feedback = document.getElementById('game-feedback');
  let className = 'neutral';
  
  if (outcome === 'win') className = 'correct';
  else if (outcome === 'loss') className = 'incorrect';
  
  feedback.innerHTML += `<br><strong>${message}</strong>`;
  feedback.className = `game-feedback ${className}`;
}

function clearFeedback() {
  document.getElementById('game-feedback').style.display = 'none';
  document.getElementById('recommendation').style.display = 'none';
}

function enableControls() {
  document.getElementById('btn-hit').disabled = false;
  document.getElementById('btn-stand').disabled = false;
  document.getElementById('btn-double').disabled = false;
}

function disableControls() {
  document.getElementById('btn-hit').disabled = true;
  document.getElementById('btn-stand').disabled = true;
  document.getElementById('btn-double').disabled = true;
}

function updateStats() {
  document.getElementById('hands-completed').textContent = handsCompleted;
  document.getElementById('hands-correct').textContent = handsCorrect;
  
  const accuracy = handsCompleted > 0 
    ? Math.round((handsCorrect / handsCompleted) * 100) 
    : 0;
  document.getElementById('accuracy').textContent = `${accuracy}%`;
}

async function checkLessonComplete() {
  try {
    const response = await fetch(`/practice/${LESSON_ID}/complete`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' }
    });
    
    const data = await response.json();
    
    if (data.success) {
      showFeedback('🎉 Congratulations! Lesson completed! Redirecting to dashboard...', 'correct');
      setTimeout(() => {
        window.location.href = '/dashboard';
      }, 2000);
    }
  } catch (error) {
    console.error('Error checking lesson completion:', error);
  }
}
