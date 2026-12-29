/* All essential links work without JavaScript, including from a local file. */
(() => {
  const one = (selector, root=document) => root.querySelector(selector);
  const all = (selector, root=document) => Array.from(root.querySelectorAll(selector));
  const pad = n => String(n).padStart(2, '0');
  const menu = one('.menu-toggle'), nav = one('#navigation'), languages = one('.language-switch');
  const setMenu = open => {
    menu.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('open', open);
    if (open) languages.open = false;
  };
  menu.addEventListener('click', () => setMenu(!nav.classList.contains('open')));
  document.addEventListener('click', e => {
    if (!languages.contains(e.target)) languages.open = false;
    if (!menu.contains(e.target)) setMenu(false);
  });
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    if (languages.open) { languages.open = false; one('summary', languages).focus(); }
    if (nav.classList.contains('open')) { setMenu(false); menu.focus(); }
  });
  matchMedia('(max-width: 970px)').addEventListener('change', () => setMenu(false));
  one('.header').classList.add('ready');
  menu.hidden = false;
  if (location.protocol === 'https:' || location.protocol === 'http:') {
    all('a[data-locale]').forEach(a => { a.href = new URL('./', a.href).href; });
  }
  const tabs = all('#navigation a');
  const sections = tabs.map(a => one(a.hash));
  let scheduled = false;
  function highlight() {
    scheduled = false;
    const pos = one('.header').offsetHeight + 70;
    tabs.forEach((a,i) => {
      const r = sections[i].getBoundingClientRect();
      if (r.top <= pos && r.bottom > pos) a.setAttribute('aria-current','location');
      else a.removeAttribute('aria-current');
    });
  }
  window.addEventListener('scroll', () => {
    if (!scheduled) { scheduled = true; requestAnimationFrame(highlight); }
  }, {passive:true});
  highlight();
  const hero = one('.hero'), controls = one('.scene-controls');
  const sceneButtons = all('.scene', controls), rotation = one('.rotation', controls);
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)');
  const delay = 10000;
  let feature = one('.feature', hero), active = 0, choice = 0, request = 0, timer;
  let enabled = !reduceMotion.matches && !navigator.connection?.saveData;
  let inView = !('IntersectionObserver' in window);
  function canRotate() {
    return enabled && inView && !document.hidden && !one('dialog[open]');
  }
  function schedule() {
    clearTimeout(timer);
    if (canRotate()) timer = setTimeout(() => choose(active + 1, true), delay);
  }
  function setRotation(play) {
    enabled = play;
    rotation.dataset.playing = String(enabled);
    const label = enabled ? rotation.dataset.pause : rotation.dataset.play;
    rotation.setAttribute('aria-label', label);
    rotation.title = label;
    schedule();
  }
  function choose(index, automatic = false) {
    clearTimeout(timer);
    const id = ++request;
    choice = (index + sceneButtons.length) % sceneButtons.length;
    if (choice === active) return schedule();
    const selected = sceneButtons[choice];
    const next = new Image(feature.width, feature.height);
    next.className = 'feature';
    next.width = 1600;
    next.height = 900;
    next.alt = selected.getAttribute('aria-label');
    next.onerror = () => {
      if (id !== request) return;
      choice = active;
      schedule();
    };
    next.onload = () => {
      if (id !== request) return;
      if (automatic && !canRotate()) {
        choice = active;
        return schedule();
      }
      active = choice;
      const previous = feature;
      previous.alt = '';
      previous.classList.add('outgoing');
      previous.after(next);
      feature = next;
      if (reduceMotion.matches || !next.animate) previous.remove();
      else {
        const fade = next.animate([{opacity: 0}, {opacity: 1}], {duration: 550, easing: 'ease-out'});
        fade.onfinish = fade.oncancel = () => previous.remove();
      }
      one('.pos strong', controls).textContent = pad(active + 1);
      if (!automatic) one('.sr-only', controls).textContent = next.alt;
      sceneButtons.forEach(b => b.setAttribute('aria-pressed', String(b === selected)));
      schedule();
    };
    next.src = selected.dataset.src;
  }
  sceneButtons.forEach((b, i) => b.addEventListener('click', () => choose(i)));
  rotation.addEventListener('click', () => setRotation(!enabled));
  reduceMotion.addEventListener('change', e => { if (e.matches) setRotation(false); });
  document.addEventListener('visibilitychange', schedule);
  window.addEventListener('pageshow', schedule);
  window.addEventListener('pagehide', () => clearTimeout(timer));
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => {
      inView = entry.isIntersecting;
      schedule();
    }).observe(hero);
  }
  const dialogs = new MutationObserver(schedule);
  all('dialog').forEach(el => dialogs.observe(el, {attributes: true, attributeFilter: ['open']}));
  setRotation(enabled);

  function browse(el,select,current) {
    one('.prev',el).addEventListener('click',()=>select(current()-1));
    one('.next',el).addEventListener('click',()=>select(current()+1));
    el.addEventListener('keydown', e => {
      if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
      e.preventDefault();
      select(current()+(e.key === 'ArrowLeft' ? -1 : 1));
    });
  }
  function swipe(el,select,current) {
    let point;
    el.addEventListener('touchstart', e => {point = e.touches.length===1 ? e.touches[0] : null;}, {passive:true});
    el.addEventListener('touchcancel', () => { point = null; });
    el.addEventListener('touchend', e => {
      if (!point) return;
      const dx = point.clientX-e.changedTouches[0].clientX;
      const dy = point.clientY-e.changedTouches[0].clientY;
      if (Math.abs(dx) > 54 && Math.abs(dx) > 1.6*Math.abs(dy)) select(current() + Math.sign(dx));
      point = null;
    }, {passive:true});
  }
  browse(controls,choose,()=>choice);
  swipe(hero,choose,()=>choice);
  controls.hidden = false;
  const toggle = one('.all'), photos = all('.photo'), viewer = one('#viewer');
  function showAll(open) {
    photos.forEach((a,i) => a.hidden = !open && i > 3);
    toggle.setAttribute('aria-expanded',String(open));
    one('span',toggle).textContent = open ? toggle.dataset.close : toggle.dataset.open;
  }
  toggle.addEventListener('click',()=>showAll(toggle.getAttribute('aria-expanded') !== 'true'));
  showAll(false);
  toggle.hidden = false;
  if (!viewer.showModal) return;
  let viewed = 0;
  function display(index) {
    viewed = (index + photos.length) % photos.length;
    const a = photos[viewed];
    one('.counter').textContent = pad(viewed+1)+' / '+photos.length;
    one('#view-title').textContent = a.dataset.title;
    one('img',viewer).alt = a.dataset.title;
    one('img',viewer).src = a.href;
    one('.original',viewer).href = a.href;
  }
  photos.forEach((a,i)=>a.addEventListener('click',e=>{
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    display(i);
    viewer.showModal();
    one('.dismiss').focus();
  }));
  browse(viewer,display,()=>viewed);
  swipe(one('.display',viewer),display,()=>viewed);
  one('.dismiss').addEventListener('click',()=>viewer.close());
  all('dialog').forEach(d => d.addEventListener('click',e=>{
    if (e.target !== d) return;
    const box = d.getBoundingClientRect();
    if (e.clientX < box.left || e.clientX > box.right || e.clientY < box.top || e.clientY > box.bottom) d.close();
  }));
  // file:// cannot supply a valid referrer for the embedded player.
  if (!['https:','http:'].includes(location.protocol)) return;
  const video = one('.video-dialog'), host = one('.video-player');
  one('.player-close').addEventListener('click',()=>video.close());
  video.addEventListener('close',()=>host.replaceChildren());
  all('.video-preview').forEach(a => a.addEventListener('click',e=>{
    const id = a.dataset.videoId;
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey || !/^[a-zA-Z0-9_-]{11}$/.test(id)) return;
    e.preventDefault();
    const iframe = document.createElement('iframe');
    iframe.title = one('h3',a.closest('article')).textContent;
    iframe.src = 'https://www.youtube-nocookie.com/embed/'+id+'?rel=0&autoplay=1';
    iframe.allow = 'autoplay; encrypted-media; picture-in-picture; web-share';
    iframe.allowFullscreen = true;
    iframe.referrerPolicy = 'strict-origin-when-cross-origin';
    one('#player-title').textContent = iframe.title;
    one('.player-fallback').href = a.href;
    host.replaceChildren(iframe);
    video.showModal();
  }));
})();

(() => {
  const panel = document.querySelector('#intro');
  const replay = document.querySelector('#replay-intro');
  if (!panel?.showModal || !replay) return;
  const film = panel.querySelector('video');
  const key = 'revcs.pages.intro.shown';
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const supportsMP4 = !!film.canPlayType('video/mp4; codecs="avc1.640028"');
  let guard, manual, closing = false, attempt = 0;
  let triedWebM = !supportsMP4;
  function play() {
    const id = ++attempt;
    try {
      film.currentTime = 0;
      film.play().catch(error => {
        if (id !== attempt || !panel.open || closing) return;
        if (error.name === 'NotSupportedError') fallback();
        else finish();
      });
    } catch { finish(); }
  }
  function fallback() {
    if (!panel.open || closing) return;
    if (triedWebM) { finish(); return; }
    triedWebM = true;
    film.src = film.dataset.webm;
    play();
  }
  function finish() {
    ++attempt;
    clearTimeout(guard);
    film.pause();
    panel.close();
    panel.classList.remove('leaving');
    closing = false;
  }
  function hide() {
    if (!panel.open || closing) return;
    closing = true;
    clearTimeout(guard);
    if (reduce.matches) finish();
    else {
      panel.classList.add('leaving');
      guard = setTimeout(finish, 420);
    }
  }
  function show(full) {
    if (panel.open) return;
    manual = full;
    panel.showModal();
    guard = setTimeout(finish, 3000);
    if (!film.src || film.error) film.src = triedWebM ? film.dataset.webm : film.dataset.mp4;
    film.muted = true;
    play();
  }
  film.onplaying = () => {
    if (!panel.open || closing) return;
    try { sessionStorage.setItem(key, '1'); } catch {}
    clearTimeout(guard);
    guard = setTimeout(hide, manual ? 5300 : 2100);
  };
  film.ontimeupdate = () => { if (!manual && film.currentTime >= 2.1) hide(); };
  film.onended = hide;
  film.onerror = () => { if (film.error) fallback(); };
  panel.onclick = hide;
  panel.oncancel = e => { e.preventDefault(); hide(); };
  window.addEventListener('pagehide', () => { if (panel.open) finish(); });
  replay.hidden = false;
  replay.onclick = () => show(true);
  if (location.hash || reduce.matches || navigator.connection?.saveData) return;
  try { if (sessionStorage.getItem(key)) return; } catch { return; }
  show(false);
})();
