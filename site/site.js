// Human / Machine switch, and the copy button. The page works without this file.
const $ = s => document.querySelector(s);
const buttons = document.querySelectorAll(".view button");
$("#out").textContent = $("#ld").textContent.trim();
function show(v) {
  $("#human").hidden = v === "machine";
  $("#machine").hidden = v !== "machine";
  buttons.forEach(b => b.setAttribute("aria-pressed", b.dataset.v === v));
}
buttons.forEach(b => b.addEventListener("click", () => {
  show(b.dataset.v);
  history.replaceState(null, "", b.dataset.v === "machine" ? "#machine" : location.pathname);
  scrollTo(0, 0);
}));
$(".view").hidden = false;
const sync = () => show(location.hash === "#machine" ? "machine" : "human");
addEventListener("hashchange", sync);
sync();

const copy = $("#copy");
if (navigator.clipboard) {
  copy.hidden = false;
  copy.addEventListener("click", async () => {
    const text = [...document.querySelectorAll("#facts tr")]
      .map(r => r.cells[0].textContent + ": " + r.cells[1].textContent).join("\n");
    try { await navigator.clipboard.writeText(text); copy.textContent = "Copied"; }
    catch { copy.textContent = "Copying was blocked, please select the text"; }
    setTimeout(() => { copy.textContent = "Copy company details"; }, 2500);
  });
}
