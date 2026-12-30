const abrir = document.getElementById('abrir');
if (abrir) {
  const capas = document.querySelectorAll('.capa');
  const mover = () => capas.forEach((c, i) => c.style.transform = `translateX(${(1.5 - i) * abrir.value * 0.75}px)`);
  abrir.addEventListener('input', mover);
  mover();
  const botones = [...document.querySelectorAll('.placas button')];
  const uso = document.getElementById('uso');
  const elegir = b => {
    botones.forEach(x => x.setAttribute('aria-pressed', x === b));
    document.getElementById('cara').setAttribute('fill', b.dataset.c);
    uso.textContent = b.dataset.t;
  };

  // Se abre y se cierra sola mientras está a la vista, y cambia de placa en cada vuelta.
  // Si el visitante la usa, se detiene; vuelve a moverse cuando regresa a la sección.
  const pared = abrir.closest('.pared'), VUELTA = 6000;
  let cuadro = 0, antes = 0, fase = 0;
  const animar = ahora => {
    fase += Math.min(ahora - antes, 50) / VUELTA;
    antes = ahora;
    if (fase >= 1) {
      fase -= 1;
      const i = botones.findIndex(b => b.getAttribute('aria-pressed') === 'true');
      elegir(botones[(i + 1) % botones.length]);
    }
    abrir.value = 50 - 50 * Math.cos(fase * 2 * Math.PI);
    mover();
    cuadro = requestAnimationFrame(animar);
  };
  const parar = () => {
    cancelAnimationFrame(cuadro);
    cuadro = 0;
    pared.classList.remove('sola');
    uso.setAttribute('aria-live', 'polite');
  };
  const arrancar = () => {
    if (cuadro) return;
    fase = Math.acos(1 - abrir.value / 50) / (2 * Math.PI);
    antes = performance.now();
    pared.classList.add('sola');
    uso.setAttribute('aria-live', 'off');
    cuadro = requestAnimationFrame(animar);
  };
  botones.forEach(b => b.addEventListener('click', () => { parar(); elegir(b); }));
  ['pointerdown', 'keydown', 'input'].forEach(n => abrir.addEventListener(n, parar));
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches && 'IntersectionObserver' in window) {
    new IntersectionObserver(([x]) => x.isIntersecting ? arrancar() : parar(), { threshold: 0.3 }).observe(pared);
  }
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
// Portada: la obra avanza de la estructura al acabado. Si el visitante elige una etapa, se queda en ella
const etapas = document.querySelector('.etapas');
if (etapas) {
  const fotos = [...etapas.querySelectorAll('img')], pasos = [...etapas.querySelectorAll('button')];
  const ultima = fotos.length - 1;
  let actual = ultima, reloj, sola = !quieto, visible = true;
  const dura = i => i === ultima ? 4200 : 2400;
  const mostrar = i => {
    fotos.forEach((f, n) => { f.className = n === i ? 'activa' + (i !== actual ? ' entra' : '') : n === actual ? 'previa' : ''; });
    pasos.forEach((b, n) => {
      b.setAttribute('aria-pressed', n === i);
      b.className = n < i ? 'hecha' : n === i && sola ? 'corre' : '';
      b.style.setProperty('--dura', dura(i) + 'ms');
    });
    actual = i;
  };
  const seguir = () => {
    clearTimeout(reloj);
    if (sola && visible) reloj = setTimeout(() => {
      const i = (actual + 1) % fotos.length;
      // espera a que la foto esté cargada para no mostrar un hueco
      fotos[i].decode().catch(() => {}).then(() => { if (sola && visible) { mostrar(i); seguir(); } });
    }, dura(actual));
  };
  let pedida;
  pasos.forEach((b, i) => b.addEventListener('click', () => {
    sola = false;
    clearTimeout(reloj);
    pedida = i;
    fotos[i].decode().catch(() => {}).then(() => pedida === i && mostrar(i));
  }));
  if (sola && 'IntersectionObserver' in window) new IntersectionObserver(([x]) => {
    visible = x.isIntersecting;
    visible ? seguir() : clearTimeout(reloj);
  }, { threshold: 0.2 }).observe(etapas);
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

// Informes de obra: en computadora se abren en una ventana dentro de la página; en celular, el PDF directo
const lector = document.getElementById('lector');
if (lector && navigator.pdfViewerEnabled && matchMedia('(pointer: fine) and (min-width: 800px)').matches) {
  const marco = lector.querySelector('iframe');
  document.addEventListener('click', e => {
    const a = e.target.closest('.informe');
    if (!a || e.ctrlKey || e.metaKey || e.shiftKey) return;
    e.preventDefault();
    lector.querySelector('b').textContent = a.dataset.titulo;
    lector.querySelector('a').href = a.href;
    marco.src = a.href;
    lector.showModal();
  });
  lector.querySelector('button').addEventListener('click', () => lector.close());
  lector.addEventListener('click', e => e.target === lector && lector.close());
  lector.addEventListener('close', () => { if (!lector.open) marco.removeAttribute('src'); });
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

document.querySelectorAll('.carrusel:not(.portafolio)').forEach(carrusel => {
  const pista = carrusel.querySelector('.pista');
  carrusel.querySelectorAll('.flechas button').forEach(boton => boton.addEventListener('click', () => {
    const paso = pista.firstElementChild.offsetWidth + 16;
    pista.scrollBy({ left: paso * Number(boton.dataset.dir), behavior: quieto ? 'auto' : 'smooth' });
  }));
});

// Obras: avanza sola con un paso largo, se detiene para que se vea y sigue, sin fin
const obras = document.querySelector('.portafolio');
if (obras) {
  const PASO = 1300, PAUSA = 3000;
  const pista = obras.querySelector('.pista'), originales = [...pista.children];
  for (let i = 0; i < 2; i++) originales.forEach(o => {
    const copia = o.cloneNode(true);
    copia.setAttribute('aria-hidden', 'true');
    copia.tabIndex = -1;
    pista.append(copia);
  });
  const boton = obras.querySelector('.pausa');
  let cuadro = 0, espera = 0, visible = false, pausado = quieto;
  const programar = (ms = PAUSA) => {
    clearTimeout(espera);
    if (visible && !pausado) espera = setTimeout(() => {
      if (document.hidden || document.querySelector('dialog[open]') || pista.contains(document.activeElement)) return programar();
      avanzarObras(1);
    }, ms);
  };
  const soltar = () => { cancelAnimationFrame(cuadro); cuadro = 0; pista.style.scrollSnapType = ''; };
  const avanzarObras = dir => {
    if (cuadro) return;
    clearTimeout(espera);
    const ancho = originales[1].offsetLeft - originales[0].offsetLeft, vuelta = ancho * originales.length;
    const salto = ancho * (innerWidth >= 1000 ? 2 : 1);
    let desde = Math.round(pista.scrollLeft / ancho) * ancho % vuelta;
    if (dir < 0 && desde < salto) desde += vuelta;
    pista.style.scrollSnapType = 'none';
    const t0 = performance.now();
    const mover = t => {
      const k = quieto ? 1 : Math.min(Math.max(t - t0, 0) / PASO, 1);
      const suave = k < .5 ? 4 * k ** 3 : 1 - (2 - 2 * k) ** 3 / 2;
      pista.scrollLeft = desde + dir * salto * suave;
      if (k < 1) cuadro = requestAnimationFrame(mover);
      else { soltar(); programar(); }
    };
    cuadro = requestAnimationFrame(mover);
  };
  obras.querySelectorAll('[data-dir]').forEach(b => b.addEventListener('click', () => avanzarObras(Number(b.dataset.dir))));
  boton.hidden = quieto;
  boton.addEventListener('click', () => {
    pausado = !pausado;
    boton.setAttribute('aria-label', pausado ? 'Reanudar movimiento' : 'Pausar movimiento');
    boton.classList.toggle('parado', pausado);
    programar(400);
  });
  // Si el visitante arrastra o desliza, se le deja el control unos segundos
  pista.addEventListener('pointerdown', () => { soltar(); programar(7000); });
  pista.addEventListener('wheel', e => { if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) { soltar(); programar(7000); } }, { passive: true });
  if ('IntersectionObserver' in window) new IntersectionObserver(([x]) => {
    visible = x.isIntersecting;
    visible ? programar(1500) : clearTimeout(espera);
  }, { threshold: 0.35 }).observe(pista);
}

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
