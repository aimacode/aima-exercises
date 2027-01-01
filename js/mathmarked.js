// Renders markdown with TeX math: the math, and every \$ (a dollar sign), is
// taken out before marked (which would eat their backslashes and underscores),
// put back after, and typeset by MathJax, since the answers are loaded after
// the page. The node must already be in the page: MathJax cannot measure a
// detached node, and its aligned blocks then fail with a Math Processing Error.
// Anyone can submit an answer, and marked keeps raw HTML and javascript:
// links, so the HTML goes through DOMPurify; without it the answer shows as
// plain text.
function renderMarkdownMath(text, node) {
  if (!window.DOMPurify) {
    node.textContent = text;
    return;
  }
  var math = [];
  var escapeHtml = function (s) {
    return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  };
  var stash = function (m) {
    math.push(m);
    return "@@MATH" + (math.length - 1) + "@@";
  };
  text = text.replace(/\$\$[\s\S]+?\$\$/g, stash)
             .replace(/(^|[^\\$])(\$(?:\\.|[^$\\\n])+?\$)/g, function (all, pre, m) {
               return pre + stash(m);
             })
             // a \$ left (a dollar sign, not math) keeps its backslash for MathJax
             .replace(/\\\$/g, stash);
  var md = typeof marked === "function" ? marked : marked.parse;
  var html = md(text).replace(/@@MATH(\d+)@@/g, function (all, i) {
    return escapeHtml(math[Number(i)]);
  });
  node.innerHTML = DOMPurify.sanitize(html);
  if (window.MathJax && MathJax.Hub)
    MathJax.Hub.Queue(["Typeset", MathJax.Hub, node]);
}
