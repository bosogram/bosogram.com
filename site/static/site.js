// Живой пример: настоящая прокрутка, своя полоса. Без библиотек.
(() => {
  const win = document.querySelector('.win'), task = document.querySelector('.task'), code = document.getElementById('code');
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const talk = win.querySelector('.talk');
  const cat = document.querySelector('.cat');
  let touched = false, armed = false;

  for (const pane of win.querySelectorAll('.pane')) {
    const view = pane.querySelector('.scroll'), track = pane.querySelector('.track'), knob = pane.querySelector('.knob');
    let idle;
    const size = () => {
      const h = track.clientHeight, all = view.scrollHeight, part = view.clientHeight;
      track.hidden = all <= part + 1;      // всё помещается: полосы нет
      const k = Math.max(36, h * part / all);
      return { k, run: h - k, max: all - part };
    };
    const draw = () => { const { k, run, max } = size(); knob.style.height = k + 'px'; knob.style.transform = `translateY(${max > 0 ? run * view.scrollTop / max : 0}px)`; };
    view.addEventListener('scroll', () => { draw(); pane.classList.add('busy'); clearTimeout(idle); idle = setTimeout(() => pane.classList.remove('busy'), 700); if (view === talk) { look(); cat.style.setProperty('--look', (7 * view.scrollTop / Math.max(1, size().max) - 3.5).toFixed(2)); } }, { passive: true });
    new ResizeObserver(draw).observe(view);
    document.fonts?.ready.then(draw);

    let grab = null;
    track.addEventListener('pointerdown', ev => {
      if (ev.button) return;
      ev.preventDefault(); touched = true;
      const r = knob.getBoundingClientRect(), inside = ev.clientY >= r.top && ev.clientY <= r.bottom;
      grab = inside ? ev.clientY - r.top : r.height / 2;
      track.setPointerCapture(ev.pointerId); track.classList.add('drag'); move(ev);
    });
    const move = ev => { if (grab === null) return; const { run, max } = size(); view.scrollTop = max * (ev.clientY - track.getBoundingClientRect().top - grab) / run; };
    const stop = () => { grab = null; track.classList.remove('drag'); };
    track.addEventListener('pointermove', move);
    for (const n of ['pointerup', 'pointercancel', 'lostpointercapture']) track.addEventListener(n, stop);
    for (const n of ['wheel', 'touchstart', 'keydown']) view.addEventListener(n, () => { touched = true; }, { passive: true });
    draw();
  }

  // Код от двери: засчитываем, когда сообщение видно целиком и листал человек
  function look() {
    if (!armed || !touched || code.classList.contains('hit')) return;
    const a = code.getBoundingClientRect(), b = talk.getBoundingClientRect();
    if (a.top >= b.top && a.bottom <= b.bottom) { code.classList.add('hit'); task.textContent = task.dataset.found; }
  }

  // При открытии переписка сама доезжает до конца: видно, как идёт полоса
  const bottom = () => { talk.scrollTop = talk.scrollHeight; armed = true; };
  if (calm) bottom();
  else {
    const t0 = performance.now();
    const step = now => {
      if (touched) { armed = true; return; }
      const p = Math.min(1, (now - t0 - 350) / 1500);
      if (p > 0) talk.scrollTop = (talk.scrollHeight - talk.clientHeight) * (1 - (1 - p) ** 3);
      if (p < 1) requestAnimationFrame(step); else bottom();
    };
    requestAnimationFrame(step);
  }

  // Меню языков: закрыть щелчком мимо или клавишей Esc
  const langs = document.querySelector('.langs');
  addEventListener('click', ev => { if (!langs.contains(ev.target)) langs.open = false; });
  addEventListener('keydown', ev => { if (ev.key === 'Escape' && langs.open) { langs.open = false; langs.querySelector('summary').focus(); } });

  for (const b of document.querySelectorAll('.seg button')) b.addEventListener('click', () => {
    win.dataset.mode = b.dataset.set;
    for (const x of document.querySelectorAll('.seg button')) x.setAttribute('aria-pressed', x === b);
  });
})();
