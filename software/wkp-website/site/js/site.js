/* Menu toggle and click-to-play. No trackers, no network until the visitor presses play. */
(function () {
  document.documentElement.classList.add('js');
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.textContent = open ? 'Close' : 'Menu';
    });
  }
  document.querySelectorAll('.player').forEach(function (box) {
    var play = box.querySelector('.play');
    if (!play) return;
    play.addEventListener('click', function () {
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(box.dataset.yt) + '?autoplay=1&rel=0';
      f.title = box.dataset.title || 'Video';
      f.allow = 'autoplay; encrypted-media; picture-in-picture';
      f.setAttribute('allowfullscreen', '');
      box.textContent = '';
      box.appendChild(f);
      f.focus();
    });
  });
})();
