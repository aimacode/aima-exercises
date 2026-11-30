
function myFunction() {
var x = document.getElementById("hideandviewanswers");
if (x.style.display === "none") {
  x.style.display = "block";
} else {
  x.style.display = "none";
}
};

function myFunction2() {
var y = document.getElementById("hideandviewcommunitysolution");
if (getComputedStyle(y).display === "none") {
  y.style.display = "block";
} else {
  y.style.display = "none";
}
};
function myFunction4()  {
  var z = document.getElementById("hideandviewusersolution");
  if (getComputedStyle(z).display === "none") {
    z.style.display = "block";
  } else {
    z.style.display = "none";
  }
};

