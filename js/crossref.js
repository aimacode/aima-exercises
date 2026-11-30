// Fill the cross references of the exercises (links whose class is one of the
// kinds below and whose text is a label of the book) from crossref.json.
// The JSON is the one built with this site, next to the js/ folder, so that
// edits to crossref.json reach the pages. An unknown label, or one with an
// empty value, keeps its text, so the sentence still reads.
(function () {
  var script = document.currentScript;
  var base = script ? script.src.replace(/js\/crossref\.js(\?.*)?$/, '') : '/aima-exercises/';

  // class used in the pages -> kind in crossref.json
  var kinds = {
    pageRef: 'pageRef',
    sectionRef: 'sectionRef',
    exerciseRef: 'exerciseRef',
    chapterRef: 'chapterRef',
    paperRef: 'paperRef',
    equationRef: 'equationRef',
    insideBookFigRef: 'insideBookFigRef',
    insideExerciseFigRef: 'insideExerciseFigRef',
    insideExercisesFigRef: 'insideExerciseFigRef'
  };

  // "Russell+Wefald:1989" -> "Russell and Wefald (1989)",
  // "Berlekamp+al:1982" -> "Berlekamp et al. (1982)"; inside parentheses,
  // as in "(<a>Pohl:1977</a>)", -> "Pohl, 1977"
  function citation(label, inParens) {
    var m = /^(.+):(\d{4}[a-z]?)$/.exec(label);
    if (!m) return label;
    var names = m[1].split('+');
    var who = names[names.length - 1] === 'al' ? names[0] + ' et al.'
            : names.length === 2 ? names[0] + ' and ' + names[1]
            : names.join(', ');
    return inParens ? who + ', ' + m[2] : who + ' (' + m[2] + ')';
  }

  function afterParen(a) {
    var prev = a.previousSibling;
    return !!prev && prev.nodeType === 3 && /\($/.test(prev.nodeValue);
  }

  function fill(refs) {
    Object.keys(kinds).forEach(function (cls) {
      var table = {};
      (refs[kinds[cls]] || []).forEach(function (e) { table[e.label] = e; });
      var links = document.getElementsByClassName(cls);
      for (var i = 0; i < links.length; i++) {
        var a = links[i];
        var label = a.textContent.trim();
        var e = table[label];
        a.title = label;
        if (cls === 'paperRef') {
          a.textContent = citation(label, afterParen(a));
          if (e && e.value) a.title = e.value;
          if (a.getAttribute('href') === '' || a.getAttribute('href') === '#')
            a.removeAttribute('href');
          continue;
        }
        if (!e || !e.value) {
          a.classList.add('unresolvedRef');
          continue;
        }
        a.textContent = e.value;
        if (e.link) a.href = e.link;
      }
    });
  }

  var request = new XMLHttpRequest();
  request.open('GET', base + 'crossref.json');
  request.responseType = 'json';
  request.onload = function () {
    if (request.status === 200 && request.response) fill(request.response);
  };
  request.send();
})();
