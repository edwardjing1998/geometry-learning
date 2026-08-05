let step = 1;
const diagram = document.querySelector("#diagram");
const previous = document.querySelector("#previous");
const next = document.querySelector("#next");
const progress = document.querySelector("#progress");

function renderStep() {
  diagram.src = `/diagram/${step}.png`;
  progress.textContent = `Step ${step} of 5`;
  previous.disabled = step === 1;
  next.disabled = step === 5;
}
previous.addEventListener("click", () => { step -= 1; renderStep(); });
next.addEventListener("click", () => { step += 1; renderStep(); });

document.querySelector("#check").addEventListener("click", async () => {
  const feedback = document.querySelector("#feedback");
  const response = await fetch("/api/check-answer", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({answer: document.querySelector("#answer").value})
  });
  const result = await response.json();
  feedback.textContent = result.message;
  feedback.style.color = result.correct ? "#16a34a" : "#dc2626";
  if (result.correct) { step = 5; renderStep(); }
});
