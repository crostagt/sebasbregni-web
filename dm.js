/* Botones flotantes de contacto: DM de Instagram y WhatsApp, con el mensaje ya escrito.
   Lo cargan index.html y todas las páginas SEO. Los textos se cambian aquí.
   WHATSAPP: solo dígitos, con 502. Vacío = no aparece ningún botón de WhatsApp (ni aquí ni en el formulario).
   ig.me no garantiza el texto pre escrito (Meta no lo documenta y en computadora se pierde),
   por eso el mensaje también se copia y un aviso dice que se puede pegar. */
(function () {
  var USER = "sebasbregni_photography", WHATSAPP = "";
  var TXT = {
    es: { ig: "Escribir por Instagram", wa: "Escribir por WhatsApp", msg: "Hola, Sebastián. Vi tu sitio y quiero cotizar un proyecto.",
          copied: "Mensaje copiado. Si el chat abre vacío, pégalo y envíalo." },
    en: { ig: "Message on Instagram", wa: "Message on WhatsApp", msg: "Hi Sebastián. I saw your website and I'd like a quote for a project.",
          copied: "Message copied. If the chat opens empty, paste it and send." }
  };
  var d = document, root = d.documentElement;
  var t = function () { return TXT[(root.lang || "es").slice(0, 2)] || TXT.es; };
  var link = function (text) { return "https://ig.me/m/" + USER + "?text=" + encodeURIComponent(text); };

  var waLink = function (text) { return "https://wa.me/" + WHATSAPP + "?text=" + encodeURIComponent(text); };

  var css = d.createElement("style");
  css.textContent =
    // --dm-w: ancho que ocupan los botones; la música y "Cotizar" se acomodan a su izquierda
    ":root{--dm-w:" + (WHATSAPP ? 114 : 52) + "px}" +
    ".dms{position:fixed;right:var(--dm-x,16px);bottom:14px;bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:55;display:flex;gap:10px}" +
    ".dm{box-sizing:border-box;display:flex;align-items:center;justify-content:center;width:52px;height:52px;border:1px solid #fff;border-radius:50%;background:#fff;color:#050505;box-shadow:0 8px 28px rgba(0,0,0,.45);transition:background .2s,color .2s}" +
    ".dm:hover{background:#050505;color:#fff}.dm:focus-visible{outline:2px solid #fff;outline-offset:3px}" +
    ".dm svg{width:24px;height:24px;flex:none}" +
    ".dm-note{position:fixed;right:var(--dm-x,16px);bottom:calc(78px + env(safe-area-inset-bottom,0px));z-index:56;box-sizing:border-box;max-width:min(300px,calc(100vw - 32px));padding:14px 16px;background:#181818;color:#fff;border:1px solid #525252;font:400 14px/1.45 Manrope,system-ui,sans-serif;visibility:hidden;opacity:0;transition:opacity .25s,visibility .25s}" +
    ".dm-note.on{visibility:visible;opacity:1}" +
    "@media (prefers-reduced-motion:reduce){.dm,.dm-note{transition:none}}@media print{.dms,.dm-note{display:none}}";
  d.head.appendChild(css);

  var note = d.createElement("div"); note.className = "dm-note"; note.setAttribute("role", "status");
  var timer = 0;
  // el aviso espera a que la persona regrese a esta pestaña antes de empezar a contar
  var arm = function () { clearTimeout(timer); if (!d.hidden && note.classList.contains("on")) timer = setTimeout(function () { note.classList.remove("on"); }, 12000); };
  d.addEventListener("visibilitychange", arm);
  var say = function () { note.textContent = t().copied; note.classList.add("on"); arm(); };

  var oldCopy = function (text) {
    var a = d.createElement("textarea"), f = d.activeElement, ok = false; a.value = text; a.readOnly = true;
    a.style.cssText = "position:fixed;top:0;left:0;opacity:0;font-size:16px"; d.body.appendChild(a); a.select(); a.setSelectionRange(0, text.length);
    try { ok = d.execCommand("copy"); } catch (e) {} a.remove(); if (f && f.focus) f.focus({ preventScroll: true }); return ok; };
  var copy = function (text) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text).then(function () { return true; }, function () { return oldCopy(text); });
    return Promise.resolve(oldCopy(text)); };

  // lo usa también el formulario del inicio: copia, abre el chat y dice si se pudo copiar
  window.DM = { wa: WHATSAPP, waLink: waLink, copy: copy, link: link, open: function (text) {
    var done = copy(text), a = d.createElement("a");
    a.href = link(text); a.target = "_blank"; a.rel = "noopener"; d.body.appendChild(a); a.click(); a.remove();
    return done; } };

  var ICON = {
    ig: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor" stroke="none"/></svg>',
    wa: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.2 20.8l1.3-4.6A9 9 0 1 1 8 19.6z"/><path d="M9 7.9c-.7.4-1 1.1-.8 2 .5 2.7 3.2 5.4 5.9 5.9.9.2 1.6-.1 2-.8l.2-.7-2.1-1.2-1 1c-1.3-.5-2.5-1.7-3-3l1-1L9.9 7.7z" fill="currentColor" stroke="none"/></svg>'
  };
  var box = d.createElement("div"); box.className = "dms";
  var make = function (k) { var a = d.createElement("a"); a.className = "dm dm-" + k; a.target = "_blank"; a.rel = "noopener"; a.innerHTML = ICON[k]; box.appendChild(a); return a; };
  var wa = WHATSAPP ? make("wa") : null, ig = make("ig");
  ig.addEventListener("click", function () { copy(t().msg).then(function (ok) { if (ok) say(); }); });
  var paint = function () { ig.href = link(t().msg); ig.setAttribute("aria-label", t().ig); if (wa) { wa.href = waLink(t().msg); wa.setAttribute("aria-label", t().wa); } };
  paint(); d.body.appendChild(box); d.body.appendChild(note);
  new MutationObserver(paint).observe(root, { attributes: true, attributeFilter: ["lang"] });
})();
