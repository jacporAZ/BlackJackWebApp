
const RANKS = ["2","3","4","5","6","7","8","9","10","J","Q","K","A"];

function makeRankSelect() {
  const sel = document.createElement("select");
  for (const r of RANKS) {
    const o = document.createElement("option");
    o.value = r; o.textContent = r; sel.appendChild(o);
  }
  sel.className = "badge";
  return sel;
}

function getPlayerCards() {
  const selects = document.querySelectorAll("#player-cards select");
  return Array.from(selects).map(s => s.value);
}

function addCard() {
  document.querySelector("#player-cards").appendChild(makeRankSelect());
}

function initCards() {
  const pc = document.querySelector("#player-cards");
  pc.innerHTML = "";
  addCard(); addCard();
}

async function getAdvice() {
  const player = getPlayerCards();
  const dealer = document.querySelector("#dealer").value;
  const can_split = document.querySelector("#can-split").checked;
  const res = await fetch("/api/decision", {
    method: "POST",
    headers: {"Content-Type":"application/json"},
    body: JSON.stringify({player, dealer, can_split})
  });
  const data = await res.json();
  const adv = document.querySelector("#advice");
  if (data.error) {
    adv.textContent = data.error;
    adv.style.color = "tomato";
  } else {
    adv.style.color = "var(--text)";
    adv.innerHTML = `You have <b>${data.soft ? "soft" : "hard"} ${data.total}</b>. Recommended action: <b>${data.recommendation}</b>.`;
  }
}

/** Counting trainer **/
const HI_LO = {"2":1,"3":1,"4":1,"5":1,"6":1,"7":0,"8":0,"9":0,"10":-1,"J":-1,"Q":-1,"K":-1,"A":-1};
let running = 0;
function randomRank() { return RANKS[Math.floor(Math.random()*RANKS.length)]; }

function drawCard() {
  const r = randomRank();
  running += HI_LO[r];
  document.querySelector("#shown-card").textContent = r;
}

function checkCount() {
  const val = Number(document.querySelector("#user-count").value || 0);
  const fb = document.querySelector("#count-feedback");
  if (val === running) {
    fb.textContent = "Correct! Keep going.";
    fb.style.color = "limegreen";
  } else {
    fb.textContent = `Not quite. Current running count is ${running}.`;
    fb.style.color = "gold";
  }
}

document.addEventListener("DOMContentLoaded", () => {
  initCards();
  document.querySelector("#add-card").addEventListener("click", addCard);
  document.querySelector("#advise-btn").addEventListener("click", getAdvice);
  document.querySelector("#next-card").addEventListener("click", drawCard);
  document.querySelector("#check-count").addEventListener("click", checkCount);
});
