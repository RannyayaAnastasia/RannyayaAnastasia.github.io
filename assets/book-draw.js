"use strict";

const dialog = document.querySelector(".book-dialog");
const deck = JSON.parse(dialog.dataset.deck);
const card = dialog.querySelector(".flip-card");
const clue = dialog.querySelector("#book-clue");
let remaining = [];
let book;

function draw() {
  if (!remaining.length) remaining = deck.slice();
  const index = Math.floor(Math.random() * remaining.length);
  [book] = remaining.splice(index, 1);
  card.classList.remove("is-open");
  // Reset to the white back before replacing the previous inscription.
  card.querySelector(".card-rotor").getAnimations().forEach(animation => animation.finish());
  card.querySelector(".card-face strong").textContent = book.title;
  card.querySelector(".card-face span").textContent = book.author;
  card.setAttribute("aria-label", "Перевернуть карту");
  clue.textContent = book.clue;
}

document.querySelector("#start-draw").addEventListener("click", () => {
  draw();
  dialog.showModal();
  card.focus();
});

card.addEventListener("click", () => {
  const open = card.classList.toggle("is-open");
  card.setAttribute("aria-label", open
    ? book.title + ", " + book.author + ". Перевернуть обратно"
    : "Перевернуть карту");
});

dialog.querySelector(".another-card").addEventListener("click", () => {
  draw();
  card.focus();
});
