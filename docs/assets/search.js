(function () {
  var root = document.body.getAttribute("data-root") || "";
  var input = document.getElementById("site-search");
  var results = document.getElementById("search-results");
  var indexData = [];

  fetch(root + "search-index.json")
    .then(function (r) { return r.json(); })
    .then(function (data) { indexData = data; })
    .catch(function () {});

  if (!input) return;
  input.addEventListener("input", function () {
    var q = input.value.trim().toLowerCase();
    results.innerHTML = "";
    if (q.length < 2) return;
    var matches = indexData.filter(function (item) {
      return item.title.toLowerCase().indexOf(q) !== -1 || item.text.toLowerCase().indexOf(q) !== -1;
    }).slice(0, 8);
    matches.forEach(function (m) {
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.href = root + m.url;
      a.textContent = m.title;
      li.appendChild(a);
      results.appendChild(li);
    });
  });
})();
