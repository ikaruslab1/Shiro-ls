/**
 * Shiro-ls — Interfaz Conversacional Minimalista (Vanilla JS)
 * Streaming SSE nativo (/preguntar/stream), menús desplegables accesibles,
 * historial multi-turno interactivo y transiciones suaves fade in-out.
 */
(() => {
  "use strict";

  const BADGE_CLASSES = {
    illustrator: "badge-ai",
    photoshop: "badge-ps",
    indesign: "badge-id",
    todos: "badge-all",
  };

  const PROGRAM_NAMES = {
    illustrator: "Illustrator",
    photoshop: "Photoshop",
    indesign: "InDesign",
    todos: "Todos",
  };

  const PROGRAM_BADGES = {
    illustrator: "Ai",
    photoshop: "Ps",
    indesign: "Id",
    todos: "All",
  };

  const PROGRAM_EMPTY_TITLES = {
    illustrator: "¿Qué necesitas hacer en Illustrator?",
    photoshop: "¿Qué necesitas hacer en Photoshop?",
    indesign: "¿Qué necesitas hacer en InDesign?",
    todos: "¿Qué necesitas hacer en Adobe?",
  };

  const PROGRAM_FAVICON_THEME = {
    illustrator: { stroke: "#c45500", earShade: "#fff4e8" },
    photoshop: { stroke: "#0072ce", earShade: "#ebf6ff" },
    indesign: { stroke: "#c81d52", earShade: "#fff0f4" },
    todos: { stroke: "#0b2f70", earShade: "#eef3fa" },
    neutral: { stroke: "#3c4350", earShade: "#e2e5ec" },
  };

  const FALLBACK_FAQS_BY_PROGRAM = {
    illustrator: [
      "cómo poner o quitar la cuadrícula de perspectiva en illustrator",
      "cómo mover solo una esquina o un punto de una figura",
      "cómo seleccionar todas las figuras del mismo color",
      "cómo vectorizar o calcar un dibujo con curvas",
      "cómo exportar mi proyecto en png o pdf",
    ],
    photoshop: [
      "cómo quitar el fondo de una imagen en photoshop",
      "cómo usar máscaras de capa sin borrar la foto",
      "cómo cambiar el tamaño de un lienzo sin deformar",
      "cómo corregir el color y brillo de una fotografía",
    ],
    indesign: [
      "cómo configurar márgenes y columnas en indesign",
      "cómo numerar páginas automáticamente con páginas maestras",
      "cómo ajustar texto alrededor de una imagen",
      "cómo exportar un archivo listo para imprenta en pdf",
    ],
  };

  const STORAGE_PROGRAM_KEY = "shiro_programa_activo";
  const VALID_PROGRAMS = new Set(["illustrator", "photoshop", "indesign", "todos"]);
  const MAX_PROFUNDIDAD_RESCATE = 4;
  const VIEW_FADEOUT_MS = 1000;
  const FAQ_INTERVAL_MS = 4000;

  // =========================================================================
  // 1. ESTADO GLOBAL
  // =========================================================================
  const appState = {
    programa: "illustrator",
    tieneProgramaGuardado: false,
    selectorAbierto: false,
    transicionandoVista: false,
    modoRapido: false,
    consultando: false,
    catalogo: [],
    turnos: [],
    dropdownActivo: null,
    toastTimer: null,
    faqLista: [],
    faqIndice: 0,
    faqTimer: null,
    faqPausado: false,
  };

  // =========================================================================
  // 2. REFERENCIAS DOM
  // =========================================================================
  const dom = {
    appFavicon: document.getElementById("app-favicon"),
    appShell: document.getElementById("app-shell"),
    programSelectorScreen: document.getElementById("program-selector-screen"),
    selectorCloseBtn: document.getElementById("selector-close-btn"),
    selectorColumns: Array.from(document.querySelectorAll(".selector-column")),

    brandHomeBtn: document.getElementById("brand-home-btn"),
    newChatBtn: document.getElementById("new-chat-btn"),

    catalogDropdown: document.getElementById("catalog-dropdown"),
    catalogTrigger: document.getElementById("catalog-trigger"),
    catalogMenu: document.getElementById("catalog-menu"),
    catalogCount: document.getElementById("catalog-count"),
    catalogFilterInput: document.getElementById("catalog-filter-input"),
    catalogList: document.getElementById("catalog-list"),

    statusDropdown: document.getElementById("status-dropdown"),
    statusTrigger: document.getElementById("status-trigger"),
    statusShortLabel: document.getElementById("status-short-label"),
    statusMenu: document.getElementById("status-menu"),
    statusDetailTitle: document.getElementById("status-detail-title"),
    statusDetailSub: document.getElementById("status-detail-sub"),
    fastModeToggle: document.getElementById("fast-mode-toggle"),
    reloadGuidesBtn: document.getElementById("reload-guides-btn"),

    chatViewport: document.getElementById("chat-viewport"),
    emptyState: document.getElementById("empty-state"),
    emptyTitle: document.getElementById("empty-title"),
    faqRotatorStage: document.getElementById("faq-rotator-stage"),
    chatThread: document.getElementById("chat-thread"),

    chatForm: document.getElementById("chat-form"),
    queryInput: document.getElementById("query-input"),
    composerFeedback: document.getElementById("composer-feedback"),
    submitBtn: document.getElementById("submit-btn"),

    programDropdown: document.getElementById("program-dropdown"),
    programTrigger: document.getElementById("program-trigger"),
    programBadge: document.getElementById("program-badge"),
    programLabel: document.getElementById("program-label"),
    programMenu: document.getElementById("program-menu"),
    programOptions: Array.from(document.querySelectorAll(".program-option")),

    toast: document.getElementById("toast"),
  };

  // =========================================================================
  // 3. UTILIDADES DOM, ANIMACIONES Y FORMATO SEGURO
  // =========================================================================
  const prefersReducedMotion = () =>
    window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function createEl(tag, opts = {}) {
    const el = document.createElement(tag);
    if (opts.className) el.className = opts.className;
    if (opts.text !== undefined) el.textContent = opts.text;
    if (opts.attrs) {
      for (const [k, v] of Object.entries(opts.attrs)) {
        if (v !== undefined && v !== null) el.setAttribute(k, String(v));
      }
    }
    return el;
  }

  function createShiroLogo(sizeClass = "shiro-logo-avatar") {
    const ns = "http://www.w3.org/2000/svg";
    const svg = document.createElementNS(ns, "svg");
    svg.setAttribute("viewBox", "0 0 128 128");
    svg.setAttribute("fill", "none");
    svg.setAttribute("aria-hidden", "true");
    svg.setAttribute("data-shiro-mood", "happy");
    svg.setAttribute("class", `shiro-logo shiro-logo-interactive ${sizeClass}`);
    svg.innerHTML =
      '<g data-part="head">' +
        '<path d="M 54.5 26.2 C 60.5 22.8 67.5 22.8 73.5 26.2 L 103.8 43.4 C 109.0 46.4 111.8 51.4 111.8 57.5 L 111.8 87.2 C 111.8 93.2 108.8 98.2 103.5 101.2 L 75.0 117.2 C 68.5 120.8 60.5 120.8 54.0 117.1 L 24.5 100.4 C 19.3 97.4 16.4 92.4 16.4 86.4 L 16.4 56.6 C 16.4 50.6 19.4 45.6 24.6 42.6 Z" class="shiro-head-fill shiro-stroke" stroke-width="3.6" stroke-linejoin="round"/>' +
      '</g>' +
      '<g data-part="ear-left">' +
        '<path d="M 35.6 8.5 L 29.0 39.2 L 52.0 44.2 Z" class="shiro-head-fill shiro-stroke" stroke-width="3.5" stroke-linejoin="round"/>' +
        '<path d="M 35.6 8.5 L 52.0 44.2 L 64.9 27.2 Z" class="shiro-ear-shade shiro-stroke" stroke-width="3.5" stroke-linejoin="round"/>' +
      '</g>' +
      '<g data-part="ear-right">' +
        '<path d="M 86.8 24.8 L 69.2 48.1 L 94.3 63.6 Z" class="shiro-head-fill shiro-stroke" stroke-width="3.5" stroke-linejoin="round"/>' +
        '<path d="M 86.8 24.8 L 94.3 63.6 L 105.5 47.6 Z" class="shiro-ear-shade shiro-stroke" stroke-width="3.5" stroke-linejoin="round"/>' +
      '</g>' +
      '<g data-part="face">' +
        '<path data-part="eye-left" d="M 22.5 77.8 Q 30.0 73.0 33.4 86.5" class="shiro-stroke" stroke-width="3.2" stroke-linecap="round"/>' +
        '<path data-part="eye-right" d="M 52.4 96.2 Q 59.9 88.3 67.4 97.3" class="shiro-stroke" stroke-width="3.2" stroke-linecap="round"/>' +
        '<g data-part="nose-mouth">' +
          '<path d="M 39.4 93.2 L 44.8 95.6 L 41.2 97.7 Z" class="shiro-stroke shiro-ink-fill" stroke-width="1.4" stroke-linejoin="round"/>' +
          '<path d="M 41.2 96.9 C 40.2 100.8 36.2 101.0 35.4 95.8 M 41.2 96.9 C 41.5 101.6 45.2 104.0 47.8 101.4" class="shiro-stroke" stroke-width="2.9" stroke-linecap="round" stroke-linejoin="round"/>' +
        '</g>' +
        '<g data-part="whiskers-left" class="shiro-stroke" stroke-width="2.8" stroke-linecap="round">' +
          '<path d="M 16.8 79.0 L 20.3 81.6"/>' +
          '<path d="M 16.8 84.9 L 19.7 85.7"/>' +
          '<path d="M 16.8 90.8 L 20.5 89.8"/>' +
        '</g>' +
        '<g data-part="whiskers-right" class="shiro-stroke" stroke-width="2.8" stroke-linecap="round">' +
          '<path d="M 74.6 99.2 L 80.8 96.4"/>' +
          '<path d="M 75.2 103.1 L 82.3 103.1"/>' +
          '<path d="M 74.2 106.8 L 80.0 109.5"/>' +
        '</g>' +
      '</g>';
    return svg;
  }

  function createIcon(name) {
    const ns = "http://www.w3.org/2000/svg";
    const svg = document.createElementNS(ns, "svg");
    svg.setAttribute("viewBox", "0 0 24 24");
    svg.setAttribute("fill", "none");
    svg.setAttribute("aria-hidden", "true");

    const paths = {
      check: [16, '<path d="M5 12.5L9.5 17L19 7.5" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'],
      arrow: [14, '<path d="M5 12H19M13 6L19 12L13 18" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'],
      chevron: [13, '<path d="M6 9L12 15L18 9" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'],
      film: [15, '<rect x="3" y="5" width="18" height="14" rx="2" stroke="currentColor" stroke-width="1.6"/><polygon points="10.5,9.5 14.8,12 10.5,14.5" fill="currentColor"/>'],
      help: [14, '<circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.7"/><path d="M9.6 9.4A2.5 2.5 0 0 1 14.4 10.2C14.4 11.7 12.6 12.2 12 13.2" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/><circle cx="12" cy="16.4" r="1" fill="currentColor"/>'],
      kbd: [13, '<rect x="3" y="6" width="18" height="12" rx="2" stroke="currentColor" stroke-width="1.7"/><path d="M7 10H9M11 10H13M15 10H17M8 14H16" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>'],
    };

    const [size, markup] = paths[name] || [14, ""];
    svg.setAttribute("width", String(size));
    svg.setAttribute("height", String(size));
    svg.innerHTML = markup;
    return svg;
  }

  /** Renderiza texto con negritas (**...**) y saltos de línea sin innerHTML inseguro. */
  function renderFormattedProse(container, rawText, showCursor = false) {
    container.textContent = "";
    const text = String(rawText || "");
    if (!text && !showCursor) return;

    const bloques = text.split(/\n{2,}/);
    bloques.forEach((bloque, idxBloque) => {
      const p = document.createElement("p");
      const lineas = bloque.split("\n");
      lineas.forEach((linea, idxLinea) => {
        if (idxLinea > 0) p.appendChild(document.createElement("br"));
        const partes = linea.split(/(\*\*[^*]+\*\*)/g);
        partes.forEach((parte) => {
          if (parte.startsWith("**") && parte.endsWith("**") && parte.length > 4) {
            const strong = document.createElement("strong");
            strong.textContent = parte.slice(2, -2);
            p.appendChild(strong);
          } else if (parte) {
            p.appendChild(document.createTextNode(parte));
          }
        });
      });

      if (showCursor && idxBloque === bloques.length - 1) {
        p.appendChild(createEl("span", { className: "stream-cursor", attrs: { "aria-hidden": "true" } }));
      }
      container.appendChild(p);
    });
  }

  /** Fade-out suave antes de ocultar un elemento. */
  function fadeOutAndHide(el, callback) {
    if (!el || el.hidden) {
      if (callback) callback();
      return;
    }
    if (prefersReducedMotion()) {
      el.hidden = true;
      el.classList.remove("is-fading-out");
      if (callback) callback();
      return;
    }
    el.classList.add("is-fading-out");
    window.setTimeout(() => {
      el.hidden = true;
      el.classList.remove("is-fading-out");
      if (callback) callback();
    }, 160);
  }

  /** Fade-out -> swap -> fade-in para transiciones limpias entre pasos de una guía. */
  function swapWithFade(container, renderFn) {
    if (!container) return;
    if (prefersReducedMotion()) {
      renderFn();
      return;
    }
    container.classList.add("is-swapping");
    window.setTimeout(() => {
      renderFn();
      requestAnimationFrame(() => {
        container.classList.remove("is-swapping");
      });
    }, 125);
  }

  function showToast(mensaje) {
    window.clearTimeout(appState.toastTimer);
    dom.toast.textContent = mensaje;
    dom.toast.hidden = false;
    dom.toast.classList.remove("is-fading-out");
    appState.toastTimer = window.setTimeout(() => {
      fadeOutAndHide(dom.toast);
    }, 2600);
  }

  function scrollChatToBottom() {
    requestAnimationFrame(() => {
      dom.chatViewport.scrollTo({
        top: dom.chatViewport.scrollHeight,
        behavior: prefersReducedMotion() ? "auto" : "smooth",
      });
    });
  }

  // =========================================================================
  // 4. GESTOR DE MENÚS DESPLEGABLES (Ahorro de espacio + accesibilidad)
  // =========================================================================
  function cerrarDropdowns() {
    if (!appState.dropdownActivo) return;
    const { trigger, menu } = appState.dropdownActivo;
    trigger.setAttribute("aria-expanded", "false");
    menu.classList.remove("is-open");
    window.setTimeout(() => {
      if (!menu.classList.contains("is-open")) {
        menu.hidden = true;
      }
    }, prefersReducedMotion() ? 0 : 150);
    appState.dropdownActivo = null;
  }

  function toggleDropdown(trigger, menu, onOpen) {
    const yaAbierto = appState.dropdownActivo && appState.dropdownActivo.menu === menu;
    cerrarDropdowns();
    if (yaAbierto) return;

    menu.hidden = false;
    trigger.setAttribute("aria-expanded", "true");
    requestAnimationFrame(() => {
      menu.classList.add("is-open");
    });
    appState.dropdownActivo = { trigger, menu };
    if (onOpen) onOpen();
  }

  function leerProgramaGuardado() {
    try {
      const guardado = window.localStorage.getItem(STORAGE_PROGRAM_KEY);
      if (guardado && VALID_PROGRAMS.has(guardado)) {
        return guardado;
      }
    } catch (_err) {
      // Ignorar si localStorage no está disponible
    }
    return null;
  }

  function guardarPrograma(programa) {
    try {
      window.localStorage.setItem(STORAGE_PROGRAM_KEY, programa);
    } catch (_err) {
      // Ignorar si localStorage no está disponible
    }
  }

  function actualizarIndicadoresSelector() {
    if (dom.selectorCloseBtn) {
      dom.selectorCloseBtn.hidden = !appState.tieneProgramaGuardado;
    }
    dom.selectorColumns.forEach((col) => {
      const esActual =
        appState.tieneProgramaGuardado && col.dataset.selectProgram === appState.programa;
      const pill = col.querySelector(".selector-current-pill");
      if (pill) pill.hidden = !esActual;
      col.setAttribute("aria-pressed", String(esActual));
    });
  }

  function animarEntradaElemento(el, className = "is-view-entering", duracionMs = 720) {
    if (!el || prefersReducedMotion()) return;
    el.classList.remove(className);
    void el.offsetWidth;
    el.classList.add(className);
    window.setTimeout(() => {
      el.classList.remove(className);
    }, duracionMs);
  }

  // =========================================================================
  // 4B. CARRUSEL 3D VERTICAL DE PREGUNTAS FRECUENTES (CADA 4 SEGUNDOS)
  // =========================================================================
  function barajarLista(lista) {
    const copia = lista.slice();
    for (let i = copia.length - 1; i > 0; i -= 1) {
      const j = Math.floor(Math.random() * (i + 1));
      [copia[i], copia[j]] = [copia[j], copia[i]];
    }
    return copia;
  }

  function formatearPreguntaVisible(texto) {
    const limpio = String(texto || "").trim();
    if (!limpio) return "";
    return limpio.charAt(0).toUpperCase() + limpio.slice(1);
  }

  function construirListaFaq(programa) {
    const unicas = new Set();
    appState.catalogo.forEach((item) => {
      if (programa !== "todos" && item.programa !== programa) return;
      const faqs = Array.isArray(item.preguntas_frecuentes) ? item.preguntas_frecuentes : [];
      faqs.forEach((q) => {
        const limpia = String(q || "").trim();
        if (limpia.length >= 10 && limpia.length <= 82) {
          unicas.add(limpia);
        }
      });
    });

    if (unicas.size > 0) {
      return barajarLista(Array.from(unicas));
    }

    const respaldo =
      FALLBACK_FAQS_BY_PROGRAM[programa] || [
        ...FALLBACK_FAQS_BY_PROGRAM.illustrator,
        ...FALLBACK_FAQS_BY_PROGRAM.photoshop,
        ...FALLBACK_FAQS_BY_PROGRAM.indesign,
      ];
    return barajarLista(respaldo);
  }

  function crearBotonFaq(preguntaRaw, claseAnimacion) {
    const btn = createEl("button", {
      className: `faq-cube-pill ${claseAnimacion}`.trim(),
      text: formatearPreguntaVisible(preguntaRaw),
      attrs: {
        type: "button",
        "data-query": preguntaRaw,
      },
    });
    btn.addEventListener("click", () => {
      enviarConsulta(preguntaRaw);
    });
    btn.addEventListener("mouseenter", () => {
      appState.faqPausado = true;
    });
    btn.addEventListener("mouseleave", () => {
      appState.faqPausado = false;
    });
    btn.addEventListener("focus", () => {
      appState.faqPausado = true;
    });
    btn.addEventListener("blur", () => {
      appState.faqPausado = false;
    });
    return btn;
  }

  function detenerRotadorFaq() {
    if (appState.faqTimer) {
      window.clearInterval(appState.faqTimer);
      appState.faqTimer = null;
    }
  }

  function rotarSiguienteFaq() {
    if (!dom.faqRotatorStage || appState.faqLista.length < 2) return;
    if (appState.faqPausado || appState.selectorAbierto || dom.emptyState.hidden || document.hidden) {
      return;
    }

    appState.faqIndice = (appState.faqIndice + 1) % appState.faqLista.length;
    const siguientePregunta = appState.faqLista[appState.faqIndice];
    const actualBtn = dom.faqRotatorStage.querySelector(".faq-cube-pill:not(.is-cube-out)");

    if (prefersReducedMotion() || !actualBtn) {
      dom.faqRotatorStage.textContent = "";
      dom.faqRotatorStage.appendChild(crearBotonFaq(siguientePregunta, "is-cube-initial"));
      return;
    }

    actualBtn.classList.remove("is-cube-initial", "is-cube-in");
    actualBtn.classList.add("is-cube-out");
    actualBtn.setAttribute("aria-hidden", "true");
    actualBtn.tabIndex = -1;

    const nuevoBtn = crearBotonFaq(siguientePregunta, "is-cube-in");
    dom.faqRotatorStage.appendChild(nuevoBtn);

    window.setTimeout(() => {
      if (actualBtn.parentNode) actualBtn.parentNode.removeChild(actualBtn);
    }, 660);
  }

  function iniciarRotadorFaq({ reiniciarLista = false } = {}) {
    if (!dom.faqRotatorStage) return;
    detenerRotadorFaq();

    if (reiniciarLista || appState.faqLista.length === 0) {
      appState.faqLista = construirListaFaq(appState.programa);
      appState.faqIndice = 0;
    }

    if (appState.faqLista.length === 0) {
      dom.faqRotatorStage.textContent = "";
      return;
    }

    dom.faqRotatorStage.textContent = "";
    dom.faqRotatorStage.appendChild(
      crearBotonFaq(appState.faqLista[appState.faqIndice], "is-cube-initial")
    );

    if (appState.faqLista.length > 1) {
      appState.faqTimer = window.setInterval(rotarSiguienteFaq, FAQ_INTERVAL_MS);
    }
  }

  function abrirPanelSeleccion({ animar = true } = {}) {
    if (!dom.programSelectorScreen || appState.transicionandoVista) return;
    cerrarDropdowns();
    detenerRotadorFaq();

    const mostrarSelector = () => {
      appState.selectorAbierto = true;
      actualizarIndicadoresSelector();
      dom.programSelectorScreen.classList.remove("is-view-leaving");
      dom.programSelectorScreen.hidden = false;
      document.documentElement.setAttribute("data-selector-open", "true");

      if (dom.appShell) {
        dom.appShell.classList.remove("is-view-leaving", "is-view-entering");
      }

      animarEntradaElemento(dom.programSelectorScreen, "is-view-entering", 720);
      appState.transicionandoVista = false;

      window.setTimeout(() => {
        if (appState.selectorAbierto && dom.programSelectorScreen) {
          dom.programSelectorScreen.focus({ preventScroll: true });
        }
      }, 60);
    };

    if (!animar || prefersReducedMotion() || !dom.appShell) {
      mostrarSelector();
      return;
    }

    // Fade-out completo de 1 segundo de la vista de conversación antes de mostrar el selector
    appState.transicionandoVista = true;
    dom.appShell.classList.remove("is-view-entering");
    dom.appShell.classList.add("is-view-leaving");

    window.setTimeout(() => {
      mostrarSelector();
    }, VIEW_FADEOUT_MS);
  }

  function cerrarPanelSeleccion({
    enfocarComposer = true,
    nuevoPrograma = null,
    nuevoBadge = null,
  } = {}) {
    if (!dom.programSelectorScreen || appState.transicionandoVista) return;
    if (!nuevoPrograma && !appState.tieneProgramaGuardado) return;

    const finalizarEntradaChat = () => {
      if (nuevoPrograma) {
        seleccionarPrograma(nuevoPrograma, nuevoBadge, {
          persistir: true,
          enfocarInput: false,
        });
      }

      appState.selectorAbierto = false;
      dom.programSelectorScreen.hidden = true;
      dom.programSelectorScreen.classList.remove("is-view-leaving", "is-view-entering");
      document.documentElement.removeAttribute("data-selector-open");

      if (dom.appShell) {
        dom.appShell.classList.remove("is-view-leaving");
        animarEntradaElemento(dom.appShell, "is-view-entering", 720);
      }

      if (!dom.emptyState.hidden) {
        const emptyInner = dom.emptyState.querySelector(".empty-inner");
        animarEntradaElemento(emptyInner, "fade-in", 620);
        iniciarRotadorFaq({ reiniciarLista: Boolean(nuevoPrograma) });
      }

      appState.transicionandoVista = false;
      if (enfocarComposer) {
        window.setTimeout(() => dom.queryInput.focus(), 80);
      }
    };

    if (prefersReducedMotion()) {
      finalizarEntradaChat();
      return;
    }

    // Fade-out completo de 1 segundo del selector antes de revelar la conversación
    appState.transicionandoVista = true;
    dom.programSelectorScreen.classList.remove("is-view-entering");
    dom.programSelectorScreen.classList.add("is-view-leaving");

    window.setTimeout(() => {
      finalizarEntradaChat();
    }, VIEW_FADEOUT_MS);
  }

  function actualizarFaviconYTitle(programa) {
    const tema = PROGRAM_FAVICON_THEME[programa] || PROGRAM_FAVICON_THEME.neutral;
    if (dom.appFavicon) {
      const svg =
        `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" fill="none">` +
          `<path d="M 54.5 26.2 C 60.5 22.8 67.5 22.8 73.5 26.2 L 103.8 43.4 C 109.0 46.4 111.8 51.4 111.8 57.5 L 111.8 87.2 C 111.8 93.2 108.8 98.2 103.5 101.2 L 75.0 117.2 C 68.5 120.8 60.5 120.8 54.0 117.1 L 24.5 100.4 C 19.3 97.4 16.4 92.4 16.4 86.4 L 16.4 56.6 C 16.4 50.6 19.4 45.6 24.6 42.6 Z" fill="#FFFFFF" stroke="${tema.stroke}" stroke-width="4.4" stroke-linejoin="round"/>` +
          `<path d="M 35.6 8.5 L 29.0 39.2 L 52.0 44.2 Z" fill="#FFFFFF" stroke="${tema.stroke}" stroke-width="4.2" stroke-linejoin="round"/>` +
          `<path d="M 35.6 8.5 L 52.0 44.2 L 64.9 27.2 Z" fill="${tema.earShade}" stroke="${tema.stroke}" stroke-width="4.2" stroke-linejoin="round"/>` +
          `<path d="M 86.8 24.8 L 69.2 48.1 L 94.3 63.6 Z" fill="#FFFFFF" stroke="${tema.stroke}" stroke-width="4.2" stroke-linejoin="round"/>` +
          `<path d="M 86.8 24.8 L 94.3 63.6 L 105.5 47.6 Z" fill="${tema.earShade}" stroke="${tema.stroke}" stroke-width="4.2" stroke-linejoin="round"/>` +
          `<path d="M 22.5 77.8 Q 30.0 73.0 33.4 86.5" stroke="${tema.stroke}" stroke-width="3.8" stroke-linecap="round"/>` +
          `<path d="M 52.4 96.2 Q 59.9 88.3 67.4 97.3" stroke="${tema.stroke}" stroke-width="3.8" stroke-linecap="round"/>` +
          `<path d="M 39.4 93.2 L 44.8 95.6 L 41.2 97.7 Z" fill="${tema.stroke}" stroke="${tema.stroke}" stroke-width="1.6" stroke-linejoin="round"/>` +
          `<path d="M 41.2 96.9 C 40.2 100.8 36.2 101.0 35.4 95.8 M 41.2 96.9 C 41.5 101.6 45.2 104.0 47.8 101.4" stroke="${tema.stroke}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>` +
          `<g stroke="${tema.stroke}" stroke-width="3.2" stroke-linecap="round">` +
            `<path d="M 16.8 79.0 L 20.3 81.6"/><path d="M 16.8 84.9 L 19.7 85.7"/><path d="M 16.8 90.8 L 20.5 89.8"/>` +
            `<path d="M 74.6 99.2 L 80.8 96.4"/><path d="M 75.2 103.1 L 82.3 103.1"/><path d="M 74.2 106.8 L 80.0 109.5"/>` +
          `</g>` +
        `</svg>`;
      dom.appFavicon.setAttribute("href", `data:image/svg+xml,${encodeURIComponent(svg)}`);
    }

    if (programa && programa !== "todos" && PROGRAM_NAMES[programa]) {
      document.title = `Shiro-ls · ${PROGRAM_NAMES[programa]}`;
    } else {
      document.title = "Shiro-ls";
    }
  }

  function seleccionarPrograma(
    programa,
    badgeText,
    { persistir = true, enfocarInput = true } = {}
  ) {
    const programaValido = VALID_PROGRAMS.has(programa) ? programa : "illustrator";
    appState.programa = programaValido;

    document.documentElement.setAttribute("data-program", programaValido);
    actualizarFaviconYTitle(programaValido);

    dom.programLabel.textContent = PROGRAM_NAMES[programaValido] || programaValido;
    dom.programBadge.textContent = badgeText || PROGRAM_BADGES[programaValido] || "Ai";
    dom.programBadge.className = `program-badge ${BADGE_CLASSES[programaValido] || "badge-all"}`;

    if (dom.emptyTitle) {
      dom.emptyTitle.textContent =
        PROGRAM_EMPTY_TITLES[programaValido] || "¿Qué necesitas hacer en Adobe?";
    }

    dom.programOptions.forEach((opt) => {
      const activo = opt.dataset.programa === programaValido;
      opt.classList.toggle("is-selected", activo);
      opt.setAttribute("aria-selected", String(activo));
    });

    if (persistir) {
      appState.tieneProgramaGuardado = true;
      guardarPrograma(programaValido);
    }

    actualizarIndicadoresSelector();
    cerrarDropdowns();
    if (!appState.selectorAbierto && !dom.emptyState.hidden) {
      iniciarRotadorFaq({ reiniciarLista: true });
    }
    if (enfocarInput && !appState.selectorAbierto) {
      dom.queryInput.focus();
    }
  }

  // =========================================================================
  // 5. COMUNICACIÓN CON LA API (/salud, /guias, /preguntar/stream, /guia/:id)
  // =========================================================================
  async function verificarSaludServidor() {
    dom.statusTrigger.className = "status-trigger status-checking";
    dom.statusShortLabel.textContent = "Conectando";

    try {
      const resp = await fetch("/salud", { cache: "no-store" });
      if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
      const data = await resp.json();

      const guias = Number(data.guias_indexadas || 0);
      const iaOk = Boolean(data.modelo_chat_disponible);
      const embOk = Boolean(data.embeddings_disponible);

      if (embOk && iaOk) {
        dom.statusTrigger.className = "status-trigger status-ok";
        dom.statusShortLabel.textContent = "En línea";
        dom.statusDetailTitle.textContent = `Activo · ${guias} guías listas`;
        dom.statusDetailSub.textContent = `IA local: ${data.modelo_chat || "qwen2.5:3b"}`;
      } else if (embOk) {
        dom.statusTrigger.className = "status-trigger status-warn";
        dom.statusShortLabel.textContent = "Modo rápido";
        dom.statusDetailTitle.textContent = `${guias} guías (sin modelo de chat)`;
        dom.statusDetailSub.textContent = "Las guías interactivas funcionan al instante.";
      } else {
        dom.statusTrigger.className = "status-trigger status-warn";
        dom.statusShortLabel.textContent = "Limitado";
        dom.statusDetailTitle.textContent = "Ollama no detectado";
        dom.statusDetailSub.textContent = "Enciende Ollama y pulsa Recargar guías.";
      }
    } catch (_err) {
      dom.statusTrigger.className = "status-trigger status-offline";
      dom.statusShortLabel.textContent = "Sin conexión";
      dom.statusDetailTitle.textContent = "Servidor no disponible";
      dom.statusDetailSub.textContent = "Verifica que servidor_tutor.py esté activo.";
    }
  }

  async function cargarCatalogoGuias() {
    try {
      const resp = await fetch("/guias?programa=todos", { cache: "no-store" });
      if (!resp.ok) return;
      const data = await resp.json();
      appState.catalogo = Array.isArray(data.guias) ? data.guias : [];
      dom.catalogCount.textContent = String(appState.catalogo.length);
      renderCatalogoDropdown(dom.catalogFilterInput.value);
      if (!appState.selectorAbierto && !dom.emptyState.hidden) {
        iniciarRotadorFaq({ reiniciarLista: true });
      }
    } catch (_err) {
      dom.catalogList.textContent = "";
      dom.catalogList.appendChild(
        createEl("div", { className: "catalog-empty", text: "No se pudo cargar el catálogo." })
      );
    }
  }

  function renderCatalogoDropdown(filtroTexto = "") {
    dom.catalogList.textContent = "";
    const q = filtroTexto.trim().toLowerCase();

    const filtradas = appState.catalogo.filter((item) => {
      if (!q) return true;
      return (
        item.titulo.toLowerCase().includes(q) ||
        item.categoria.toLowerCase().includes(q) ||
        item.programa.toLowerCase().includes(q)
      );
    });

    if (filtradas.length === 0) {
      dom.catalogList.appendChild(
        createEl("div", { className: "catalog-empty", text: "Sin coincidencias en el catálogo." })
      );
      return;
    }

    // Agrupar por categoría
    const grupos = new Map();
    filtradas.forEach((item) => {
      const cat = item.categoria || "General";
      if (!grupos.has(cat)) grupos.set(cat, []);
      grupos.get(cat).push(item);
    });

    grupos.forEach((items, categoria) => {
      dom.catalogList.appendChild(
        createEl("div", { className: "catalog-group-label", text: categoria })
      );
      items.forEach((item) => {
        const btn = createEl("button", {
          className: "catalog-item-btn",
          attrs: { type: "button", role: "menuitem" },
        });
        btn.appendChild(createEl("span", { className: "catalog-item-title", text: item.titulo }));

        if (item.es_rescate) {
          btn.appendChild(createEl("span", { className: "catalog-item-rescue", text: "Rescate" }));
        }

        if (item.atajo_win && !item.atajo_win.toLowerCase().includes("sin atajo")) {
          const corto = item.atajo_win.split("/")[0].split("(")[0].trim();
          if (corto && corto.length <= 12) {
            btn.appendChild(createEl("span", { className: "catalog-item-kbd", text: corto }));
          }
        }

        btn.addEventListener("click", () => {
          cerrarDropdowns();
          abrirGuiaDirectaComoTurno(item.id, item.titulo);
        });
        dom.catalogList.appendChild(btn);
      });
    });
  }

  async function recargarGuiasServidor() {
    cerrarDropdowns();
    showToast("Recargando guías...");
    try {
      const resp = await fetch("/recargar", { method: "POST" });
      if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
      const data = await resp.json();
      await Promise.all([verificarSaludServidor(), cargarCatalogoGuias()]);
      showToast(`${data.guias_indexadas} guías actualizadas`);
    } catch (_err) {
      showToast("No se pudieron recargar las guías");
    }
  }

  // =========================================================================
  // 6. FLUJO CONVERSACIONAL CON STREAMING SSE Y FADE IN-OUT
  // =========================================================================
  function activarVistaHilo() {
    detenerRotadorFaq();
    if (!dom.emptyState.hidden) {
      fadeOutAndHide(dom.emptyState, () => {
        dom.chatThread.hidden = false;
        scrollChatToBottom();
      });
    } else {
      dom.chatThread.hidden = false;
    }
    if (dom.newChatBtn.hidden) {
      dom.newChatBtn.hidden = false;
      dom.newChatBtn.classList.add("fade-in-soft");
    }
  }

  function crearEstadoGuia(guia, ramaSugerida = null) {
    return {
      guia,
      ramaSugerida,
      idxBloque: 0,
      ramaActiva: null,
      idxSubpaso: 0,
      completado: !Array.isArray(guia.pasos) || guia.pasos.length === 0,
      historial: [],
      vista: "pasos", // "pasos" | "ruta_completa"
      atajosAbiertos: false,
      rescateAbierto: false,
      rescateError: "",
      cargandoRescate: false,
      pilaRetorno: [],
    };
  }

  function crearNodoTurno(textoUsuario, programa) {
    const turnEl = createEl("article", { className: "turn" });

    // Burbuja del estudiante
    const userRow = createEl("div", { className: "user-row" });
    const bubble = createEl("div", { className: "user-bubble" });
    bubble.appendChild(document.createTextNode(textoUsuario));
    if (programa && programa !== "illustrator") {
      bubble.appendChild(
        createEl("span", {
          className: "user-program-tag",
          text: PROGRAM_NAMES[programa] || programa,
        })
      );
    }
    userRow.appendChild(bubble);

    // Respuesta del asistente
    const aiRow = createEl("div", { className: "assistant-row" });
    const avatar = createEl("div", { className: "assistant-avatar" });
    avatar.appendChild(createShiroLogo("shiro-logo-avatar"));

    const content = createEl("div", { className: "assistant-content" });

    // Indicador pensando (fade in-out)
    const thinking = createEl("div", { className: "thinking-indicator" });
    const dots = createEl("span", { className: "thinking-dots", attrs: { "aria-hidden": "true" } });
    dots.append(createEl("span"), createEl("span"), createEl("span"));
    const thinkingText = createEl("span", { text: "Buscando la guía exacta..." });
    thinking.append(dots, thinkingText);

    const prose = createEl("div", { className: "assistant-prose", attrs: { hidden: "" } });
    const guideSlot = createEl("div", { className: "guide-slot" });
    const altSlot = createEl("div", { className: "alt-slot" });

    content.append(thinking, prose, guideSlot, altSlot);
    aiRow.append(avatar, content);
    turnEl.append(userRow, aiRow);

    dom.chatThread.appendChild(turnEl);
    scrollChatToBottom();

    return { turnEl, thinking, thinkingText, prose, guideSlot, altSlot };
  }

  async function enviarConsulta(textoCrudo) {
    const pregunta = textoCrudo.trim();
    ocultarFeedbackComposer();

    if (pregunta.length < 2) {
      mostrarFeedbackComposer("Escribe al menos 2 caracteres.");
      dom.queryInput.focus();
      return;
    }
    if (appState.consultando) return;

    appState.consultando = true;
    actualizarEstadoBotonEnviar();
    dom.queryInput.value = "";
    autoajustarTextarea();

    activarVistaHilo();
    const refs = crearNodoTurno(pregunta, appState.programa);

    let textoAcumulado = "";
    let thinkingOculto = false;
    let encontroGuia = false;

    const ocultarThinking = () => {
      if (thinkingOculto) return;
      thinkingOculto = true;
      fadeOutAndHide(refs.thinking);
    };

    try {
      const resp = await fetch("/preguntar/stream", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          pregunta,
          programa: appState.programa,
          usar_ia: !appState.modoRapido,
        }),
      });

      if (!resp.ok || !resp.body) {
        const errData = await resp.json().catch(() => null);
        throw new Error((errData && errData.detail) || `Error del servidor (${resp.status})`);
      }

      const reader = resp.body.getReader();
      const decoder = new TextDecoder("utf-8");
      let buffer = "";

      const procesarBloqueSSE = (bloque) => {
        let eventName = "message";
        const dataLines = [];

        bloque.split(/\r?\n/).forEach((linea) => {
          if (linea.startsWith("event:")) {
            eventName = linea.slice(6).trim();
          } else if (linea.startsWith("data:")) {
            dataLines.push(linea.slice(5).trim());
          }
        });

        if (dataLines.length === 0) return;
        let payload;
        try {
          payload = JSON.parse(dataLines.join("\n"));
        } catch (_e) {
          return;
        }

        if (eventName === "meta") {
          encontroGuia = Boolean(payload.encontrado);

          if (encontroGuia && !payload.desde_cache && !appState.modoRapido) {
            refs.thinkingText.textContent = "Redactando orientación...";
          } else {
            ocultarThinking();
          }

          if (encontroGuia && payload.guia) {
            const gState = crearEstadoGuia(payload.guia, payload.rama_sugerida || null);
            renderGuideWidget(refs.guideSlot, gState);
          }

          const alts = Array.isArray(payload.alternativas) ? payload.alternativas : [];
          if (alts.length > 0) {
            renderAlternativasWidget(
              refs.altSlot,
              alts,
              payload.guia ? payload.guia.id : null,
              !encontroGuia // Si no encontró guía principal, desplegar alternativas automáticamente
            );
          }
          scrollChatToBottom();
        } else if (eventName === "token") {
          if (!thinkingOculto) {
            thinkingOculto = true;
            refs.thinking.hidden = true;
          }
          textoAcumulado += payload.texto || "";
          refs.prose.hidden = false;
          refs.prose.classList.toggle("is-not-found", !encontroGuia);
          renderFormattedProse(refs.prose, textoAcumulado, true);
        } else if (eventName === "done") {
          if (!thinkingOculto) {
            thinkingOculto = true;
            refs.thinking.hidden = true;
          }
          const finalTxt = payload.mensaje_ia || textoAcumulado;
          refs.prose.hidden = false;
          refs.prose.classList.toggle("is-not-found", !encontroGuia);
          renderFormattedProse(refs.prose, finalTxt, false);
          scrollChatToBottom();
        }
      };

      while (true) {
        const { value, done } = await reader.read();
        if (done) break;
        buffer += decoder.decode(value, { stream: true });

        const bloques = buffer.split(/\r?\n\r?\n/);
        buffer = bloques.pop() || "";
        bloques.forEach((b) => {
          if (b.trim()) procesarBloqueSSE(b);
        });
      }

      if (buffer.trim()) {
        procesarBloqueSSE(buffer);
      }
    } catch (err) {
      ocultarThinking();
      refs.prose.hidden = false;
      refs.prose.classList.add("is-error");
      refs.prose.textContent =
        err.message || "No se pudo conectar con el servidor. Verifica que esté encendido.";
    } finally {
      appState.consultando = false;
      actualizarEstadoBotonEnviar();
      dom.queryInput.focus();
    }
  }

  async function abrirGuiaDirectaComoTurno(guiaId, tituloVisible) {
    if (appState.consultando) return;
    activarVistaHilo();
    const refs = crearNodoTurno(tituloVisible || guiaId, appState.programa);

    try {
      const resp = await fetch(`/guia/${encodeURIComponent(guiaId)}`);
      const data = await resp.json().catch(() => null);
      if (!resp.ok || !data || !data.guia) {
        throw new Error((data && data.detail) || "No se pudo abrir la guía.");
      }

      fadeOutAndHide(refs.thinking);
      refs.prose.hidden = false;
      renderFormattedProse(
        refs.prose,
        `Aquí tienes la guía interactiva de **${data.guia.titulo}**.`,
        false
      );

      const gState = crearEstadoGuia(data.guia, null);
      renderGuideWidget(refs.guideSlot, gState);
      scrollChatToBottom();
    } catch (err) {
      fadeOutAndHide(refs.thinking);
      refs.prose.hidden = false;
      refs.prose.classList.add("is-error");
      refs.prose.textContent = err.message || "No se pudo abrir la guía solicitada.";
    }
  }

  function reiniciarConversacion() {
    if (dom.chatThread.hidden) return;
    fadeOutAndHide(dom.chatThread, () => {
      dom.chatThread.textContent = "";
      dom.emptyState.hidden = false;
      dom.emptyState.classList.remove("is-fading-out");
      animarEntradaElemento(dom.emptyState, "fade-in", 620);
      iniciarRotadorFaq({ reiniciarLista: false });
    });
    fadeOutAndHide(dom.newChatBtn);
    dom.queryInput.focus();
  }

  // =========================================================================
  // 7. VISOR INTERACTIVO DE GUÍA (Independiente por turno + fade in-out)
  // =========================================================================
  function calcularProgresoGuia(gState) {
    if (!gState.guia) return 0;
    if (gState.completado) return 100;

    const pasos = gState.guia.pasos || [];
    if (pasos.length === 0) return 100;

    let total = 0;
    let actual = 0;
    pasos.forEach((bloque, idx) => {
      let peso = 1;
      if (bloque.tipo === "bifurcacion") {
        const ramas = bloque.ramas || [];
        const nRama =
          gState.ramaActiva && idx === gState.idxBloque
            ? Math.max(1, (gState.ramaActiva.pasos || []).length)
            : Math.max(1, (ramas[0] && ramas[0].pasos ? ramas[0].pasos.length : 1));
        peso = 1 + nRama;
      }
      if (idx < gState.idxBloque) {
        actual += peso;
      } else if (idx === gState.idxBloque) {
        actual += bloque.tipo === "bifurcacion" && gState.ramaActiva ? 2 + gState.idxSubpaso : 1;
      }
      total += peso;
    });

    return Math.min(95, Math.max(12, Math.round((actual / (total + 1)) * 100)));
  }

  function renderGuideWidget(slot, gState) {
    slot.textContent = "";
    const guia = gState.guia;
    if (!guia) return;

    const card = createEl("section", { className: "guide-card" });

    // Barra fina de progreso
    const track = createEl("div", {
      className: "guide-progress-track",
      attrs: { role: "progressbar", "aria-valuemin": "0", "aria-valuemax": "100" },
    });
    const fill = createEl("div", { className: "guide-progress-fill" });
    track.appendChild(fill);
    card.appendChild(track);

    // Banner de retorno si se entró a una guía de rescate
    const rescueBannerSlot = createEl("div");
    card.appendChild(rescueBannerSlot);

    // Cabecera compacta de la guía
    const head = createEl("header", { className: "guide-card-head" });
    const headLeft = createEl("div", { className: "guide-head-left" });
    const metaEl = createEl("div", { className: "guide-head-meta" });
    const titleEl = createEl("h2", { className: "guide-head-title" });
    headLeft.append(metaEl, titleEl);

    const headTools = createEl("div", { className: "guide-head-tools" });
    const shortcutsBtn = createEl("button", {
      className: "pill-btn",
      attrs: { type: "button", "aria-expanded": "false" },
    });
    shortcutsBtn.append(createIcon("kbd"), document.createTextNode("Atajos"));

    const routeBtn = createEl("button", {
      className: "pill-btn",
      text: "Ruta completa",
      attrs: { type: "button", "aria-pressed": "false" },
    });

    headTools.append(shortcutsBtn, routeBtn);
    head.append(headLeft, headTools);
    card.appendChild(head);

    // Drawer desplegable de atajos
    const shortcutsDrawer = createEl("div", { className: "shortcuts-drawer", attrs: { hidden: "" } });
    card.appendChild(shortcutsDrawer);

    // Cuerpo dinámico con transición fade in-out
    const bodyEl = createEl("div", { className: "guide-card-body" });
    card.appendChild(bodyEl);

    slot.appendChild(card);

    const actualizarCabeceraYProgreso = () => {
      const g = gState.guia;
      const pct = calcularProgresoGuia(gState);
      fill.style.transform = `scaleX(${Math.max(0, Math.min(1, pct / 100))})`;
      fill.classList.toggle("is-complete", gState.completado);
      track.setAttribute("aria-valuenow", String(pct));

      metaEl.textContent = [
        PROGRAM_NAMES[String(g.programa || "").toLowerCase()] || g.programa,
        g.categoria,
      ]
        .filter(Boolean)
        .join(" / ");
      titleEl.textContent = g.titulo || "Guía interactiva";

      const atajos = g.atajo_teclado;
      const tieneAtajos = Boolean(
        atajos &&
          ((atajos.windows && !atajos.windows.toLowerCase().includes("sin atajo")) ||
            (atajos.mac && !atajos.mac.toLowerCase().includes("sin atajo")))
      );
      shortcutsBtn.hidden = !tieneAtajos;
      shortcutsBtn.classList.toggle("is-active", gState.atajosAbiertos);
      shortcutsBtn.setAttribute("aria-expanded", String(gState.atajosAbiertos));

      if (tieneAtajos && gState.atajosAbiertos) {
        shortcutsDrawer.textContent = "";
        const winPair = createEl("span", { className: "shortcut-pair" });
        winPair.append(
          document.createTextNode("Win"),
          createEl("kbd", { className: "kbd", text: atajos.windows || "—" })
        );
        const macPair = createEl("span", { className: "shortcut-pair" });
        macPair.append(
          document.createTextNode("Mac"),
          createEl("kbd", { className: "kbd", text: atajos.mac || "—" })
        );
        shortcutsDrawer.append(winPair, macPair);
        shortcutsDrawer.hidden = false;
      } else {
        shortcutsDrawer.hidden = true;
      }

      const enRuta = gState.vista === "ruta_completa";
      routeBtn.textContent = enRuta ? "Paso a paso" : "Ruta completa";
      routeBtn.classList.toggle("is-active", enRuta);
      routeBtn.setAttribute("aria-pressed", String(enRuta));

      // Banner retorno desde rescate
      rescueBannerSlot.textContent = "";
      if (gState.pilaRetorno.length > 0) {
        const prev = gState.pilaRetorno[gState.pilaRetorno.length - 1];
        const bar = createEl("div", { className: "rescue-return-bar" });
        bar.appendChild(
          createEl("span", {
            className: "rescue-return-copy",
            text: `Rescate activo · Volverás a: ${prev.guia.titulo}`,
          })
        );
        const backGuiaBtn = createEl("button", {
          className: "btn btn-amber btn-sm",
          text: "Volver a mi guía",
          attrs: { type: "button" },
        });
        backGuiaBtn.addEventListener("click", () => {
          const snap = gState.pilaRetorno.pop();
          Object.assign(gState, snap, { rescateAbierto: false, rescateError: "" });
          refrescarConFade();
        });
        bar.appendChild(backGuiaBtn);
        rescueBannerSlot.appendChild(bar);
      }
    };

    const abrirRescateEnTarjeta = async (guiaRescateId) => {
      if (!guiaRescateId || gState.cargandoRescate) return;

      // Evitar bucle sobre la misma guía activa
      if (gState.guia && gState.guia.id === guiaRescateId) {
        gState.rescateError = "Ya te encuentras en esta guía.";
        pintarCuerpo();
        return;
      }

      // Evitar bucles circulares (ej. ai_001 -> ai_124 -> ai_001): volver limpiamente al snapshot previo
      const idxExistente = gState.pilaRetorno.findIndex(
        (snap) => snap && snap.guia && snap.guia.id === guiaRescateId
      );
      if (idxExistente !== -1) {
        const snap = gState.pilaRetorno[idxExistente];
        gState.pilaRetorno = gState.pilaRetorno.slice(0, idxExistente);
        Object.assign(gState, snap, {
          rescateAbierto: false,
          rescateError: "",
          cargandoRescate: false,
        });
        refrescarConFade();
        showToast(`Volviste a: ${snap.guia.titulo}`);
        return;
      }

      // Acotar profundidad máxima del stack de rescates
      if (gState.pilaRetorno.length >= MAX_PROFUNDIDAD_RESCATE) {
        gState.rescateError =
          "Ya tienes varias guías de rescate abiertas. Vuelve a tu guía anterior antes de abrir otra.";
        pintarCuerpo();
        return;
      }

      gState.cargandoRescate = true;
      try {
        const resp = await fetch(`/guia/${encodeURIComponent(guiaRescateId)}`);
        const data = await resp.json().catch(() => null);
        if (!resp.ok || !data || !data.guia) {
          throw new Error((data && data.detail) || "Guía de rescate no disponible.");
        }
        gState.pilaRetorno.push({
          guia: gState.guia,
          ramaSugerida: gState.ramaSugerida,
          idxBloque: gState.idxBloque,
          ramaActiva: gState.ramaActiva,
          idxSubpaso: gState.idxSubpaso,
          completado: gState.completado,
          historial: gState.historial.slice(),
          vista: gState.vista,
          atajosAbiertos: gState.atajosAbiertos,
        });
        Object.assign(gState, crearEstadoGuia(data.guia, null), {
          pilaRetorno: gState.pilaRetorno,
        });
        refrescarConFade();
      } catch (err) {
        gState.rescateError = err.message || "No se pudo cargar la guía de rescate.";
        pintarCuerpo();
      } finally {
        gState.cargandoRescate = false;
      }
    };

    const pintarCuerpo = () => {
      actualizarCabeceraYProgreso();
      bodyEl.textContent = "";

      if (gState.vista === "ruta_completa") {
        bodyEl.appendChild(buildRutaCompleta(gState, () => {
          gState.vista = "pasos";
          refrescarConFade();
        }));
        return;
      }

      if (gState.completado) {
        bodyEl.appendChild(
          buildCompletado(gState, () => {
            Object.assign(gState, crearEstadoGuia(gState.guia, gState.ramaSugerida), {
              pilaRetorno: gState.pilaRetorno,
            });
            refrescarConFade();
          }, () => {
            if (gState.pilaRetorno.length > 0) {
              const snap = gState.pilaRetorno.pop();
              Object.assign(gState, snap, { rescateAbierto: false, rescateError: "" });
              refrescarConFade();
            }
          })
        );
        return;
      }

      const pasos = gState.guia.pasos || [];
      const bloque = pasos[gState.idxBloque];
      if (!bloque) {
        gState.completado = true;
        pintarCuerpo();
        return;
      }

      if (bloque.tipo === "bifurcacion" && !gState.ramaActiva) {
        bodyEl.appendChild(
          buildBifurcacion(gState, bloque, pasos.length, (rama) => {
            gState.historial.push({
              idxBloque: gState.idxBloque,
              ramaActiva: null,
              idxSubpaso: 0,
            });
            const pasosRama = Array.isArray(rama.pasos) ? rama.pasos : [];
            if (pasosRama.length > 0) {
              gState.ramaActiva = rama;
              gState.idxSubpaso = 0;
            } else {
              gState.idxBloque += 1;
              if (gState.idxBloque >= pasos.length) gState.completado = true;
            }
            refrescarConFade();
          }, () => {
            if (gState.historial.length === 0) return;
            const prev = gState.historial.pop();
            Object.assign(gState, prev, { completado: false, rescateAbierto: false, rescateError: "" });
            refrescarConFade();
          })
        );
        return;
      }

      const paso = gState.ramaActiva
        ? (gState.ramaActiva.pasos || [])[gState.idxSubpaso]
        : bloque;

      if (!paso) {
        gState.completado = true;
        pintarCuerpo();
        return;
      }

      bodyEl.appendChild(
        buildPasoNormal(
          gState,
          paso,
          pasos.length,
          () => {
            gState.historial.push({
              idxBloque: gState.idxBloque,
              ramaActiva: gState.ramaActiva,
              idxSubpaso: gState.idxSubpaso,
            });
            gState.rescateAbierto = false;
            gState.rescateError = "";
            if (gState.ramaActiva) {
              if (gState.idxSubpaso + 1 < (gState.ramaActiva.pasos || []).length) {
                gState.idxSubpaso += 1;
              } else {
                gState.idxBloque += 1;
                gState.ramaActiva = null;
                gState.idxSubpaso = 0;
              }
            } else {
              gState.idxBloque += 1;
            }
            if (gState.idxBloque >= pasos.length) gState.completado = true;
            refrescarConFade();
          },
          () => {
            if (gState.historial.length === 0) return;
            const prev = gState.historial.pop();
            Object.assign(gState, prev, { completado: false, rescateAbierto: false, rescateError: "" });
            refrescarConFade();
          },
          () => {
            gState.rescateAbierto = !gState.rescateAbierto;
            gState.rescateError = "";
            pintarCuerpo();
          },
          abrirRescateEnTarjeta
        )
      );
    };

    const refrescarConFade = () => swapWithFade(bodyEl, pintarCuerpo);

    shortcutsBtn.addEventListener("click", () => {
      gState.atajosAbiertos = !gState.atajosAbiertos;
      actualizarCabeceraYProgreso();
    });

    routeBtn.addEventListener("click", () => {
      gState.vista = gState.vista === "ruta_completa" ? "pasos" : "ruta_completa";
      refrescarConFade();
    });

    pintarCuerpo();
  }

  function buildMediaElement(paso) {
    if (paso.media_existe && paso.media_url) {
      const frame = createEl("div", { className: "step-media-frame" });
      const img = createEl("img", {
        className: "step-media-img",
        attrs: {
          src: paso.media_url,
          alt: paso.titulo_corto || "Demostración visual del paso",
          loading: "lazy",
        },
      });
      img.addEventListener("error", () => {
        if (frame.parentNode) frame.parentNode.replaceChild(buildQuietMediaNote(paso.media), frame);
      });
      frame.appendChild(img);
      return frame;
    }
    return buildQuietMediaNote(paso.media);
  }

  function buildQuietMediaNote(mediaPath) {
    const note = createEl("div", {
      className: "media-quiet-note",
      attrs: mediaPath ? { title: `Archivo visual esperado: ${mediaPath}` } : {},
    });
    note.append(
      createIcon("film"),
      createEl("span", { text: "Animación visual en preparación" })
    );
    return note;
  }

  function buildPasoNormal(gState, paso, totalBloques, onNext, onBack, onToggleRescue, onOpenRescue) {
    const frag = document.createDocumentFragment();

    const topLine = createEl("div", { className: "step-top-line" });
    const contador = gState.ramaActiva
      ? `Paso ${gState.idxSubpaso + 1} de ${(gState.ramaActiva.pasos || []).length}`
      : `Paso ${gState.idxBloque + 1} de ${totalBloques}`;
    topLine.appendChild(createEl("span", { className: "step-counter", text: contador }));

    if (gState.ramaActiva && gState.ramaActiva.etiqueta_boton) {
      topLine.appendChild(
        createEl("span", { className: "branch-tag", text: gState.ramaActiva.etiqueta_boton })
      );
    }
    frag.appendChild(topLine);

    frag.appendChild(createEl("h3", { className: "step-heading", text: paso.titulo_corto || "Instrucción" }));
    frag.appendChild(createEl("p", { className: "step-copy", text: paso.texto || "" }));
    frag.appendChild(buildMediaElement(paso));

    const actions = createEl("div", { className: "step-actions" });

    const nextBtn = createEl("button", {
      className: "btn btn-primary",
      text: paso.confirmacion || "Siguiente",
      attrs: { type: "button" },
    });
    nextBtn.addEventListener("click", onNext);
    actions.appendChild(nextBtn);

    if (gState.historial.length > 0) {
      const backBtn = createEl("button", {
        className: "btn btn-ghost",
        text: "Atrás",
        attrs: { type: "button" },
      });
      backBtn.addEventListener("click", onBack);
      actions.appendChild(backBtn);
    }

    const rescate = paso.rescate;
    if (rescate && (rescate.aviso || rescate.guia_rescate_id)) {
      const rescueBtn = createEl("button", {
        className: `btn btn-rescue${gState.rescateAbierto ? " is-open" : ""}`,
        attrs: { type: "button", "aria-expanded": String(gState.rescateAbierto) },
      });
      rescueBtn.append(
        createIcon("help"),
        document.createTextNode(rescate.etiqueta || "No lo encuentro")
      );
      rescueBtn.addEventListener("click", onToggleRescue);
      actions.appendChild(rescueBtn);
    }

    frag.appendChild(actions);

    if (rescate && gState.rescateAbierto) {
      const drawer = createEl("div", { className: "rescue-drawer", attrs: { role: "region" } });
      drawer.appendChild(
        createEl("p", {
          className: "rescue-drawer-text",
          text: rescate.aviso || "Abre la guía de rescate para resolver este paso.",
        })
      );
      if (rescate.guia_rescate_id && (!gState.guia || gState.guia.id !== rescate.guia_rescate_id)) {
        const snapEnPila = gState.pilaRetorno.find(
          (snap) => snap && snap.guia && snap.guia.id === rescate.guia_rescate_id
        );
        const rActions = createEl("div", { className: "rescue-drawer-actions" });
        const openBtn = createEl("button", {
          className: "btn btn-amber",
          attrs: { type: "button" },
        });
        const labelAccion = snapEnPila
          ? `Volver a ${snapEnPila.guia.titulo}`
          : "Abrir guía de rescate";
        openBtn.append(document.createTextNode(labelAccion), createIcon("arrow"));
        openBtn.addEventListener("click", () => onOpenRescue(rescate.guia_rescate_id));
        rActions.appendChild(openBtn);
        drawer.appendChild(rActions);
      }
      if (gState.rescateError) {
        drawer.appendChild(
          createEl("p", {
            className: "composer-feedback",
            text: gState.rescateError,
          })
        );
      }
      frag.appendChild(drawer);
    }

    return frag;
  }

  function buildBifurcacion(gState, bloque, totalBloques, onChoose, onBack) {
    const frag = document.createDocumentFragment();

    const topLine = createEl("div", { className: "step-top-line" });
    topLine.appendChild(
      createEl("span", {
        className: "step-counter",
        text: `Paso ${gState.idxBloque + 1} de ${totalBloques} · Elige una opción`,
      })
    );
    frag.appendChild(topLine);

    frag.appendChild(
      createEl("h3", {
        className: "step-heading",
        text: bloque.pregunta || "¿Qué necesitas hacer?",
      })
    );

    const list = createEl("div", { className: "branch-list" });
    (bloque.ramas || []).forEach((rama) => {
      const esSugerida =
        gState.ramaSugerida &&
        rama.etiqueta_boton &&
        rama.etiqueta_boton === gState.ramaSugerida;

      const btn = createEl("button", {
        className: `branch-card-btn${esSugerida ? " is-suggested" : ""}`,
        attrs: { type: "button" },
      });
      btn.appendChild(createEl("span", { text: rama.etiqueta_boton || "Opción" }));

      if (esSugerida) {
        btn.appendChild(createEl("span", { className: "branch-suggested-pill", text: "Sugerida" }));
      } else {
        btn.appendChild(createIcon("arrow"));
      }

      btn.addEventListener("click", () => onChoose(rama));
      list.appendChild(btn);
    });
    frag.appendChild(list);

    if (gState.historial.length > 0) {
      const backBtn = createEl("button", {
        className: "btn btn-ghost",
        text: "Atrás",
        attrs: { type: "button" },
      });
      backBtn.addEventListener("click", onBack);
      frag.appendChild(backBtn);
    }

    return frag;
  }

  function buildCompletado(gState, onRepeat, onReturnPrevious) {
    const box = createEl("div", { className: "completion-box" });

    const header = createEl("div", { className: "completion-header" });
    const icon = createEl("div", { className: "completion-check" });
    icon.appendChild(createIcon("check"));
    header.append(icon, createEl("h3", { className: "completion-title", text: "¡Listo! Guía completada" }));
    box.appendChild(header);

    if (gState.guia.consejo_profe) {
      const tip = createEl("div", { className: "tip-card" });
      const label = createEl("strong", { text: "Consejo: " });
      tip.append(label, document.createTextNode(gState.guia.consejo_profe));
      box.appendChild(tip);
    }

    const actions = createEl("div", { className: "step-actions" });
    if (gState.pilaRetorno.length > 0) {
      const retBtn = createEl("button", {
        className: "btn btn-primary",
        text: "Volver a mi guía anterior",
        attrs: { type: "button" },
      });
      retBtn.addEventListener("click", onReturnPrevious);
      actions.appendChild(retBtn);
    }

    const repeatBtn = createEl("button", {
      className: gState.pilaRetorno.length > 0 ? "btn btn-ghost" : "btn btn-primary",
      text: "Repetir pasos",
      attrs: { type: "button" },
    });
    repeatBtn.addEventListener("click", onRepeat);
    actions.appendChild(repeatBtn);

    box.appendChild(actions);
    return box;
  }

  function buildRutaCompleta(gState, onBackToSteps) {
    const wrap = createEl("div");
    const guia = gState.guia;

    if (guia.ruta_resumen) {
      wrap.appendChild(createEl("div", { className: "route-summary", text: guia.ruta_resumen }));
    }

    const list = createEl("div", { className: "route-steps" });
    let num = 1;
    (guia.pasos || []).forEach((bloque) => {
      if (bloque.tipo === "bifurcacion") {
        const item = createEl("div", { className: "route-item" });
        item.appendChild(
          createEl("p", { className: "route-item-title", text: bloque.pregunta || "Opciones" })
        );
        const bWrap = createEl("div", { className: "route-branch-block" });
        (bloque.ramas || []).forEach((rama) => {
          const rDiv = createEl("div");
          rDiv.appendChild(
            createEl("p", { className: "route-item-title", text: rama.etiqueta_boton || "Opción" })
          );
          (rama.pasos || []).forEach((sp) => {
            rDiv.appendChild(createEl("p", { className: "route-item-text", text: sp.texto || "" }));
          });
          bWrap.appendChild(rDiv);
        });
        item.appendChild(bWrap);
        list.appendChild(item);
      } else {
        const item = createEl("div", { className: "route-item" });
        item.append(
          createEl("p", {
            className: "route-item-title",
            text: `${num}. ${bloque.titulo_corto || `Paso ${num}`}`,
          }),
          createEl("p", { className: "route-item-text", text: bloque.texto || "" })
        );
        list.appendChild(item);
        num += 1;
      }
    });
    wrap.appendChild(list);

    if (guia.consejo_profe) {
      const tip = createEl("div", { className: "tip-card", attrs: { style: "margin-bottom: 14px" } });
      tip.append(createEl("strong", { text: "Consejo: " }), document.createTextNode(guia.consejo_profe));
      wrap.appendChild(tip);
    }

    const backBtn = createEl("button", {
      className: "btn btn-ghost",
      text: "Volver a paso a paso",
      attrs: { type: "button" },
    });
    backBtn.addEventListener("click", onBackToSteps);
    wrap.appendChild(backBtn);

    return wrap;
  }

  function renderAlternativasWidget(slot, alternativas, guiaActualId, abrirPorDefecto) {
    slot.textContent = "";
    const visibles = alternativas.filter((a) => a && a.id && a.id !== guiaActualId);
    if (visibles.length === 0) return;

    const wrap = createEl("div", { className: "alternatives-disclosure" });
    let abierto = Boolean(abrirPorDefecto);

    const toggleBtn = createEl("button", {
      className: "alternatives-toggle",
      attrs: { type: "button", "aria-expanded": String(abierto) },
    });
    const labelText = abrirPorDefecto
      ? `Quizás buscabas (${visibles.length})`
      : `Otras guías relacionadas (${visibles.length})`;
    const chev = createIcon("chevron");
    chev.classList.add("chevron-icon");
    toggleBtn.append(document.createTextNode(labelText), chev);

    const itemsBox = createEl("div", {
      className: "alternatives-items",
      attrs: abierto ? {} : { hidden: "" },
    });

    visibles.forEach((alt) => {
      const chip = createEl("button", {
        className: "alt-chip",
        text: alt.titulo || alt.id,
        attrs: { type: "button" },
      });
      chip.addEventListener("click", () => abrirGuiaDirectaComoTurno(alt.id, alt.titulo));
      itemsBox.appendChild(chip);
    });

    toggleBtn.addEventListener("click", () => {
      abierto = !abierto;
      toggleBtn.setAttribute("aria-expanded", String(abierto));
      if (abierto) {
        itemsBox.hidden = false;
      } else {
        fadeOutAndHide(itemsBox);
      }
    });

    wrap.append(toggleBtn, itemsBox);
    slot.appendChild(wrap);
  }

  // =========================================================================
  // 8. COMPOSER INTERACTIVO Y EVENTOS
  // =========================================================================
  function autoajustarTextarea() {
    const ta = dom.queryInput;
    ta.style.height = "auto";
    ta.style.height = `${Math.min(ta.scrollHeight, 132)}px`;
  }

  function actualizarEstadoBotonEnviar() {
    dom.submitBtn.disabled = appState.consultando || dom.queryInput.value.trim().length < 2;
  }

  function mostrarFeedbackComposer(texto) {
    dom.composerFeedback.textContent = texto;
    dom.composerFeedback.hidden = false;
  }

  function ocultarFeedbackComposer() {
    dom.composerFeedback.hidden = true;
    dom.composerFeedback.textContent = "";
  }

  function inicializarEventos() {
    // Menús desplegables superiores
    dom.catalogTrigger.addEventListener("click", (e) => {
      e.stopPropagation();
      toggleDropdown(dom.catalogTrigger, dom.catalogMenu, () => {
        dom.catalogFilterInput.value = "";
        renderCatalogoDropdown("");
        window.setTimeout(() => dom.catalogFilterInput.focus(), 40);
      });
    });

    dom.catalogFilterInput.addEventListener("input", () => {
      renderCatalogoDropdown(dom.catalogFilterInput.value);
    });

    dom.statusTrigger.addEventListener("click", (e) => {
      e.stopPropagation();
      toggleDropdown(dom.statusTrigger, dom.statusMenu, verificarSaludServidor);
    });

    dom.fastModeToggle.addEventListener("change", () => {
      appState.modoRapido = dom.fastModeToggle.checked;
      showToast(appState.modoRapido ? "Modo instantáneo activado" : "Orientación con IA activada");
    });

    dom.reloadGuidesBtn.addEventListener("click", recargarGuiasServidor);

    // Menú desplegable de programa en el composer
    dom.programTrigger.addEventListener("click", (e) => {
      e.stopPropagation();
      toggleDropdown(dom.programTrigger, dom.programMenu);
    });

    dom.programOptions.forEach((opt) => {
      opt.addEventListener("click", () => {
        seleccionarPrograma(opt.dataset.programa || "illustrator", opt.dataset.badge || "Ai");
      });
    });

    // Panel de selección inicial / cambio de programa
    dom.selectorColumns.forEach((col) => {
      col.addEventListener("click", () => {
        const programa = col.dataset.selectProgram || "illustrator";
        const badge = col.dataset.badge || PROGRAM_BADGES[programa] || "Ai";
        cerrarPanelSeleccion({
          enfocarComposer: true,
          nuevoPrograma: programa,
          nuevoBadge: badge,
        });
      });
    });

    if (dom.selectorCloseBtn) {
      dom.selectorCloseBtn.addEventListener("click", () => {
        cerrarPanelSeleccion({ enfocarComposer: true });
      });
    }

    // Cerrar dropdowns o volver desde el selector al pulsar Escape
    document.addEventListener("click", (e) => {
      if (!appState.dropdownActivo) return;
      const { trigger, menu } = appState.dropdownActivo;
      if (!menu.contains(e.target) && !trigger.contains(e.target)) {
        cerrarDropdowns();
      }
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") {
        if (appState.selectorAbierto && appState.tieneProgramaGuardado) {
          cerrarPanelSeleccion({ enfocarComposer: true });
        } else {
          cerrarDropdowns();
        }
      }
    });

    // Nueva conversación / Abrir panel de selección desde "Shiro-ls"
    dom.newChatBtn.addEventListener("click", reiniciarConversacion);
    dom.brandHomeBtn.addEventListener("click", () => {
      abrirPanelSeleccion({ animar: true });
    });

    // Composer textarea (Enter envía, Shift+Enter salto de línea)
    dom.queryInput.addEventListener("input", () => {
      autoajustarTextarea();
      actualizarEstadoBotonEnviar();
      ocultarFeedbackComposer();
    });

    dom.queryInput.addEventListener("keydown", (e) => {
      if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        if (!dom.submitBtn.disabled) {
          enviarConsulta(dom.queryInput.value);
        }
      }
    });

    dom.chatForm.addEventListener("submit", (e) => {
      e.preventDefault();
      enviarConsulta(dom.queryInput.value);
    });
  }

  // Arranque inicial
  inicializarEventos();
  const programaPersistido = leerProgramaGuardado();
  if (programaPersistido) {
    appState.tieneProgramaGuardado = true;
    document.documentElement.removeAttribute("data-selector-open");
    if (dom.programSelectorScreen) dom.programSelectorScreen.hidden = true;
    seleccionarPrograma(programaPersistido, PROGRAM_BADGES[programaPersistido], {
      persistir: false,
      enfocarInput: true,
    });
    animarEntradaElemento(dom.appShell, "is-view-entering", 720);
  } else {
    appState.tieneProgramaGuardado = false;
    abrirPanelSeleccion({ animar: false });
  }
  actualizarEstadoBotonEnviar();
  verificarSaludServidor();
  cargarCatalogoGuias();
})();
