const abrir = document.getElementById('abrir');
if (abrir) {
  const capas = document.querySelectorAll('.capa');
  const mover = () => capas.forEach((c, i) => c.style.transform = `translateX(${(1.5 - i) * abrir.value * 0.75}px)`);
  abrir.addEventListener('input', mover);
  mover();
  const botones = document.querySelectorAll('.placas button');
  botones.forEach(b => b.addEventListener('click', () => {
    botones.forEach(x => x.setAttribute('aria-pressed', x === b));
    document.getElementById('cara').setAttribute('fill', b.dataset.c);
    document.getElementById('uso').textContent = b.dataset.t;
  }));
}
document.getElementById('cotizar')?.addEventListener('submit', event => {
  event.preventDefault();
  const d = new FormData(event.target);
  const texto = `Hola, soy ${d.get('nombre')}, de ${d.get('distrito')}.\nServicio: ${d.get('servicio')}.\n${d.get('detalle')}`;
  location.href = 'https://wa.me/51993114884?text=' + encodeURIComponent(texto.trim());
});

const quieto = matchMedia('(prefers-reduced-motion: reduce)').matches;
if (!quieto && 'IntersectionObserver' in window) {
  document.documentElement.classList.add('js');
  const ver = new IntersectionObserver(items => items.forEach(item => {
    if (!item.isIntersecting) return;
    item.target.classList.add('visto');
    item.target.querySelectorAll('[data-n]').forEach(el => {
      const fin = Number(el.dataset.n), mas = el.textContent.includes('+') ? '+' : '', t0 = performance.now();
      const paso = t => {
        const k = Math.max(0, Math.min((t - t0) / 1200, 1));
        el.textContent = Math.round(fin * k) + mas;
        if (k < 1) requestAnimationFrame(paso);
      };
      requestAnimationFrame(paso);
    });
    ver.unobserve(item.target);
  }), { threshold: 0.15 });
  document.querySelectorAll('.sube').forEach(el => ver.observe(el));
}
const visor = document.getElementById('visor');
if (visor) {
  document.querySelectorAll('.toma').forEach(b => b.addEventListener('click', () => {
    const origen = b.querySelector('img'), destino = visor.querySelector('img');
    destino.src = origen.src;
    destino.alt = origen.alt;
    visor.showModal();
  }));
  visor.querySelector('button').addEventListener('click', () => visor.close());
}

const pases = document.querySelectorAll('.pase');
if (pases.length) {
  const puntos = document.querySelectorAll('.puntos button');
  let actual = 0, reloj;
  const ver = n => {
    actual = n % pases.length;
    pases.forEach((p, i) => p.classList.toggle('activo', i === actual));
    puntos.forEach((b, i) => b.setAttribute('aria-pressed', i === actual));
  };
  const girar = () => { if (!quieto) reloj = setInterval(() => ver(actual + 1), 4500); };
  puntos.forEach((b, i) => b.addEventListener('click', () => { clearInterval(reloj); ver(i); }));
  girar();
}

document.querySelectorAll('.carrusel').forEach(carrusel => {
  const pista = carrusel.querySelector('.pista');
  carrusel.querySelectorAll('.flechas button').forEach(boton => boton.addEventListener('click', () => {
    const paso = pista.firstElementChild.offsetWidth + 16;
    pista.scrollBy({ left: paso * Number(boton.dataset.dir), behavior: quieto ? 'auto' : 'smooth' });
  }));
});

document.addEventListener('click', e => {
  const a = e.target.closest('a[href^="tel:"], a[href*="wa.me"]');
  if (a && window.gtag) gtag('event', a.protocol === 'tel:' ? 'llamada' : 'whatsapp');
});
document.getElementById('cotizar')?.addEventListener('submit', () => window.gtag && gtag('event', 'generate_lead'));

const barra = document.createElement('div');
barra.className = 'avance';
document.body.append(barra);
const avanzar = () => {
  const total = document.documentElement.scrollHeight - innerHeight;
  barra.style.transform = `scaleX(${total > 0 ? scrollY / total : 0})`;
};
addEventListener('scroll', avanzar, { passive: true });
avanzar();

const rota = document.querySelector('.rota');
if (rota && !quieto) {
  const palabras = rota.dataset.palabras.split(',');
  let n = 0;
  setInterval(() => {
    rota.classList.add('fuera');
    setTimeout(() => { rota.textContent = palabras[n++ % palabras.length]; rota.classList.remove('fuera'); }, 350);
  }, 2600);
}

const menu = document.querySelector('.menu');
const navPrincipal = document.getElementById('nav');
if (menu && navPrincipal) {
  document.body.classList.add('js-menu');
  const abrirMenu = abierto => {
    navPrincipal.classList.toggle('abierto', abierto);
    menu.setAttribute('aria-expanded', abierto);
  };
  menu.addEventListener('click', () => abrirMenu(menu.getAttribute('aria-expanded') !== 'true'));
  addEventListener('keydown', e => e.key === 'Escape' && abrirMenu(false));
}

// Desplazamiento suave con la rueda del mouse (no en táctil ni con movimiento reducido)
if (!quieto && window.Lenis && matchMedia('(pointer: fine)').matches) {
  new Lenis({
    autoRaf: true, lerp: 0.09, anchors: { offset: -90 }, allowNestedScroll: true,
    prevent: nodo => nodo.tagName === 'DIALOG' || nodo.tagName === 'TEXTAREA'
  });
}

// Arrastrar los carruseles con el mouse
document.querySelectorAll('.pista, .carril').forEach(pista => {
  let inicio = null, movido = false;
  pista.addEventListener('pointerdown', e => {
    if (e.pointerType !== 'mouse' || e.button !== 0) return;
    inicio = { x: e.clientX, scroll: pista.scrollLeft };
    movido = false;
  });
  addEventListener('pointermove', e => {
    if (!inicio) return;
    const delta = e.clientX - inicio.x;
    if (Math.abs(delta) > 6) { movido = true; pista.classList.add('arrastrando'); }
    if (movido) pista.scrollLeft = inicio.scroll - delta;
  });
  addEventListener('pointerup', () => { inicio = null; pista.classList.remove('arrastrando'); });
  pista.addEventListener('click', e => { if (movido) { e.preventDefault(); e.stopPropagation(); movido = false; } }, true);
  pista.addEventListener('dragstart', e => e.preventDefault());
});
