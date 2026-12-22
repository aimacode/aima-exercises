// The card "Authors' Solution" of an exercise page: the first click loads the
// answer of the book's authors (answers/authorsanswer.md, served with the
// site, so no GitHub API call) and renders it with its math; every click
// shows or hides the card body.
function toggleAuthorsSolution() {
  var body = document.getElementById("hideandviewauthorssolution");
  var node = document.getElementById("authorssolution");
  if (!body || !node) return;
  body.style.display = getComputedStyle(body).display === "none" ? "block" : "none";
  if (node.dataset.loaded) return;
  node.dataset.loaded = "1";
  node.textContent = "Loading...";
  var request = new XMLHttpRequest();
  request.open("GET", node.dataset.src);
  request.onload = function () {
    if (request.status !== 200) {
      node.textContent = "The authors' solution could not be loaded.";
      return;
    }
    node.textContent = "";
    var div = document.createElement("div");
    renderMarkdownMath(request.responseText, div);
    node.appendChild(div);
  };
  request.send();
}
