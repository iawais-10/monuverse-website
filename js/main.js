/* Monuverse site — small vanilla JS. No dependencies. */
(() => {
  const root = document.documentElement;
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  root.classList.add('js');

  /* ---------- Theme toggle (remembers choice, respects OS default) ---------- */
  const THEME_KEY = 'mv-theme';
  const osDark = window.matchMedia('(prefers-color-scheme: dark)');
  const currentTheme = () => root.dataset.theme || (osDark.matches ? 'dark' : 'light');
  const syncToggles = () => {
    const dark = currentTheme() === 'dark';
    document.querySelectorAll('.theme-toggle').forEach((b) => {
      b.setAttribute('aria-pressed', String(dark));
      b.setAttribute('aria-label', dark ? 'Switch to light theme' : 'Switch to dark theme');
    });
  };
  document.querySelectorAll('.theme-toggle').forEach((btn) => {
    btn.addEventListener('click', () => {
      const next = currentTheme() === 'dark' ? 'light' : 'dark';
      root.dataset.theme = next;
      try { localStorage.setItem(THEME_KEY, next); } catch (e) { /* storage unavailable */ }
      syncToggles();
    });
  });
  osDark.addEventListener?.('change', syncToggles);
  syncToggles();

  /* ---------- Sticky header: glass background after scrolling ---------- */
  const header = document.querySelector('.site-header');
  if (header) {
    const onScroll = () => header.classList.toggle('is-scrolled', window.scrollY > 12);
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* ---------- Mobile navigation ---------- */
  const navToggle = document.querySelector('.nav-toggle');
  const nav = document.getElementById('primary-nav');
  if (navToggle && nav) {
    const setOpen = (open) => {
      navToggle.setAttribute('aria-expanded', String(open));
      navToggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      nav.classList.toggle('is-open', open);
      document.body.classList.toggle('nav-open', open);
      header?.classList.toggle('is-scrolled', open || window.scrollY > 12);
    };
    navToggle.addEventListener('click', () => setOpen(navToggle.getAttribute('aria-expanded') !== 'true'));
    nav.addEventListener('click', (e) => { if (e.target.closest('a')) setOpen(false); });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && nav.classList.contains('is-open')) { setOpen(false); navToggle.focus(); }
    });
    window.matchMedia('(min-width: 1101px)').addEventListener?.('change', (m) => { if (m.matches) setOpen(false); });
  }

  /* ---------- Hero slider: 5 s per slide, dots, pause ---------- */
  document.querySelectorAll('[data-slider]').forEach((slider) => {
    const slides = [...slider.querySelectorAll('.hero__slide')];
    const dotsWrap = slider.querySelector('.dots');
    const caption = slider.querySelector('[data-caption]');
    const pauseBtn = slider.querySelector('.pause');
    if (slides.length < 2 || !dotsWrap) return;
    let index = 0;
    let timer = null;
    let userPaused = reduceMotion.matches;

    const dots = slides.map((s, i) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', `Show slide ${i + 1}: ${s.dataset.name}`);
      b.addEventListener('click', () => { go(i); restart(); });
      dotsWrap.insertBefore(b, pauseBtn);
      return b;
    });

    const go = (i) => {
      index = (i + slides.length) % slides.length;
      slides.forEach((s, n) => {
        s.classList.toggle('is-active', n === index);
        s.setAttribute('aria-hidden', String(n !== index));
        if (n === index) { const img = s.querySelector('img'); if (img && img.loading === 'lazy') img.loading = 'eager'; }
      });
      dots.forEach((d, n) => d.setAttribute('aria-current', String(n === index)));
      if (caption) caption.textContent = slides[index].dataset.name;
    };
    const stop = () => { clearInterval(timer); timer = null; };
    const start = () => { stop(); if (!userPaused) timer = setInterval(() => go(index + 1), 5000); };
    const restart = () => start();

    pauseBtn?.addEventListener('click', () => {
      userPaused = !userPaused;
      pauseBtn.setAttribute('aria-pressed', String(userPaused));
      pauseBtn.setAttribute('aria-label', userPaused ? 'Play slideshow' : 'Pause slideshow');
      start();
    });
    if (pauseBtn) {
      pauseBtn.setAttribute('aria-pressed', String(userPaused));
      pauseBtn.setAttribute('aria-label', userPaused ? 'Play slideshow' : 'Pause slideshow');
    }
    slider.addEventListener('focusin', stop);
    slider.addEventListener('focusout', start);
    document.addEventListener('visibilitychange', () => (document.hidden ? stop() : start()));

    go(0);
    // Warm the next images after the page has loaded
    window.addEventListener('load', () => slides.forEach((s) => { const img = s.querySelector('img'); if (img) img.loading = 'eager'; }));
    start();
  });

  /* ---------- Scroll reveals (staggered) ---------- */
  const reveals = document.querySelectorAll('.reveal');
  if (!reduceMotion.matches && 'IntersectionObserver' in window) {
    const revealObserver = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) { entry.target.classList.add('is-visible'); revealObserver.unobserve(entry.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach((el) => revealObserver.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add('is-visible'));
  }

  /* ---------- ChoiceChips (single select within a group) ---------- */
  document.querySelectorAll('[data-chip-group]').forEach((group) => {
    group.addEventListener('click', (e) => {
      const chip = e.target.closest('.chip');
      if (!chip) return;
      group.querySelectorAll('.chip').forEach((c) => c.setAttribute('aria-pressed', String(c === chip)));
    });
  });

  /* ---------- Horizontal scroller buttons + arrow keys ---------- */
  document.querySelectorAll('[data-scroller], [data-scroller-for]').forEach((wrap) => {
    const track = wrap.dataset.scrollerFor ? document.getElementById(wrap.dataset.scrollerFor) : wrap.querySelector('.scroller');
    if (!track) return;
    const step = () => (track.firstElementChild?.getBoundingClientRect().width || 260) + 16;
    const scrollBy = (dir) => track.scrollBy({ left: dir * step(), behavior: reduceMotion.matches ? 'auto' : 'smooth' });
    wrap.querySelector('[data-prev]')?.addEventListener('click', () => scrollBy(-1));
    wrap.querySelector('[data-next]')?.addEventListener('click', () => scrollBy(1));
    if (wrap.dataset.scrollerFor) return; // keyboard handled by the track's own wrapper
    track.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowRight') { e.preventDefault(); scrollBy(1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); scrollBy(-1); }
    });
  });

  /* ---------- Video: load the real file only when played ---------- */
  document.querySelectorAll('[data-video]').forEach((box) => {
    const btn = box.querySelector('.video__play');
    btn?.addEventListener('click', () => {
      const v = document.createElement('video');
      v.src = box.dataset.video;
      v.poster = box.dataset.poster || '';
      v.controls = true; v.playsInline = true; v.preload = 'auto';
      v.setAttribute('aria-label', box.dataset.label || 'Monuverse demo video');
      if (box.dataset.captions) {
        const tr = document.createElement('track');
        tr.kind = 'captions'; tr.srclang = 'en'; tr.label = 'English';
        tr.src = box.dataset.captions;
        v.append(tr);
      }
      box.replaceChildren(v);
      v.addEventListener('error', () => {
        const msg = document.createElement('p');
        msg.className = 'video__msg';
        msg.textContent = 'The demo video has not been added yet.';
        box.append(msg);
      }, { once: true });
      v.play().catch(() => {});
      v.focus();
    });
  });

  /* ---------- Copy buttons (checksum) ---------- */
  document.querySelectorAll('[data-copy]').forEach((btn) => {
    btn.addEventListener('click', async () => {
      const src = document.querySelector(btn.dataset.copy);
      if (!src) return;
      try {
        await navigator.clipboard.writeText(src.textContent.trim());
        btn.textContent = 'Copied';
      } catch (e) {
        btn.textContent = 'Select and copy';
      }
      setTimeout(() => { btn.textContent = 'Copy'; }, 2000);
    });
  });

  /* ---------- APK link not set yet: explain instead of jumping to the top ---------- */
  document.querySelectorAll('a.todo-link[href="#"]').forEach((a) => {
    a.addEventListener('click', (e) => {
      e.preventDefault();
      if (a.nextElementSibling?.classList.contains('todo-msg')) return;
      const msg = document.createElement('span');
      msg.className = 'todo-msg label';
      msg.setAttribute('role', 'status');
      msg.textContent = ' This link will be added soon.';
      a.after(msg);
    });
  });

  /* ---------- Footer year ---------- */
  document.querySelectorAll('[data-year]').forEach((el) => { el.textContent = String(new Date().getFullYear()); });
})();
