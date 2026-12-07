(function () {
  "use strict";
  var form = document.getElementById("contact-form");
  if (!form) return;
  var cfg = window.SITE_CONFIG || {}, t = window.siteT;
  var status = document.getElementById("form-status"), button = form.querySelector("[type=submit]");
  var wa = String(cfg.whatsapp || "").replace(/\D/g, "");
  /* Sending goes to the mail backend . Localhost is accepted only for local testing. */
  var endpoint = /^(https:\/\/|http:\/\/(localhost|127\.0\.0\.1)[:\/])/.test(cfg.formEndpoint || "") ? cfg.formEndpoint : "";
  var api = ""; try { api = endpoint ? new URL(endpoint).origin : ""; } catch (err) { api = ""; }
  var awake = false;
  /* The backend can be idle: wake it up as soon as the page opens so that sending is instant later. */
  function wake() { if (!api || awake) return; awake = true; try { fetch(api + "/api/forms/ping", { mode: "cors", cache: "no-store" }).catch(function () {}); } catch (err) { /* ignore */ } }
  wake();
  form.addEventListener("focusin", function () { awake = false; wake(); }, { once: true });
  function wait(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }
  function payload() {
    /* Same contract as the Studio INDPNS contact endpoint: name, email, country, phone, method_pref, service, budget, timeline, description, consent, website, lang, page.
       The topic and company are written at the top of the description, so the Studio inbox shows where the message comes from. */
    function val(n) { return form.elements[n].value.trim(); }
    var topic = form.service.selectedOptions.length ? form.service.selectedOptions[0].textContent.trim() : "";
    var head = "[indpns.com] Topic: " + topic + (val("company") ? " | Company: " + val("company") : "");
    return {
      name: val("name"), email: val("email"), country: val("country"), phone: "", method_pref: "Email",
      service: "Something else", budget: "Not sure yet", timeline: "Flexible",
      description: (head + "\n\n" + val("description")).slice(0, 3000),
      consent: form.consent.checked, website: "", lang: (document.documentElement.lang || "en").slice(0, 2), page: location.pathname
    };
  }
  /* One automatic retry on network errors and 5xx (backend waking up). 4xx answers are final. */
  function send(body, retry) {
    var ctl = "AbortController" in window ? new AbortController() : null;
    var timer = setTimeout(function () { if (ctl) ctl.abort(); }, 25000);
    return fetch(endpoint, { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(body), signal: ctl ? ctl.signal : undefined })
      .then(function (r) {
        clearTimeout(timer);
        if (r.ok) return;
        return r.json().catch(function () { return {}; }).then(function (d) {
          if (r.status >= 500 && retry) return wait(3500).then(function () { return send(body, false); });
          var e = new Error(String(r.status)); e.status = r.status; e.fields = d && d.fields; throw e;
        });
      }, function (err) {
        clearTimeout(timer);
        if (retry) return wait(3500).then(function () { return send(body, false); });
        throw err;
      });
  }

  var qs = new URLSearchParams(location.search), wanted = qs.get("topic"), em = qs.get("email");
  if (wanted && form.service.querySelector('option[value="' + CSS.escape(wanted) + '"]')) form.service.value = wanted;
  if (em && /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em)) form.email.value = em;

  function check(field) {
    var v = field.type === "checkbox" ? field.checked : field.value.trim(), key = "";
    if (field.required && !v) key = field.type === "checkbox" ? "msg.consent" : "msg.required";
    else if (field.type === "email" && v && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) key = "msg.email";
    else if (field.name === "description" && v.length < 30) key = "msg.short";
    var out = document.getElementById(field.id + "-err");
    if (out) { out.dataset.key = key; out.textContent = key ? t(key) : ""; }
    field.setAttribute("aria-invalid", String(!!key));
    return !key;
  }
  var fields = Array.prototype.filter.call(form.elements, function (f) { return f.id && f.type !== "submit" && f.name !== "website"; });
  fields.forEach(function (f) {
    f.addEventListener("input", function () { if (f.getAttribute("aria-invalid") === "true") check(f); });
    f.addEventListener("change", function () { if (f.getAttribute("aria-invalid") === "true") check(f); });
  });

  var state = null;
  function render() {
    form.querySelectorAll(".err[data-key]").forEach(function (e) { e.textContent = e.dataset.key ? t(e.dataset.key) : ""; });
    status.textContent = ""; status.classList.remove("bad");
    if (!state) return;
    var p = document.createElement("p"); p.textContent = t(state.key); status.appendChild(p);
    if (state.bad) status.classList.add("bad");
    if (!state.text) return;
    var row = document.createElement("div"); row.className = "actions";
    function add(label, href, fn) {
      var el = document.createElement(href ? "a" : "button");
      el.className = "btn btn-line"; el.textContent = t(label);
      if (href) { el.href = href; if (/^https/.test(href)) { el.target = "_blank"; el.rel = "noopener"; } }
      else { el.type = "button"; el.addEventListener("click", fn); }
      row.appendChild(el);
    }
    var area = document.createElement("textarea");
    area.readOnly = true; area.value = state.text; area.setAttribute("aria-label", t("msg.yours"));
    if (cfg.email) add("msg.openmail", mailto(state.text));
    if (wa) add("msg.openwa", "https://wa.me/" + wa + "?text=" + encodeURIComponent(state.text.slice(0, 1500)));
    add("msg.copy", null, function () {
      area.select();
      if (navigator.clipboard) navigator.clipboard.writeText(state.text);
      else document.execCommand("copy");
      this.textContent = t("msg.copied");
    });
    status.appendChild(area); status.appendChild(row);
  }
  function mailto(text) {
    return "mailto:" + cfg.email + "?subject=" + encodeURIComponent("INDPNS contact: " + form.service.value) + "&body=" + encodeURIComponent(text.slice(0, 1800));
  }
  function summary() {
    return ["name", "email", "company", "country", "service", "description"].map(function (n) {
      var label = { service: "topic", description: "message" }[n] || n;
      return label.charAt(0).toUpperCase() + label.slice(1) + ": " + (form.elements[n].value.trim() || "-");
    }).join("\n");
  }
  function show(s) { state = s; render(); status.focus(); }
  /* The backend validates again: show its complaints on the matching fields. */
  function serverErrors(names) {
    var first = null;
    names.forEach(function (n) {
      var f = form.elements[n];
      if (!f || !f.id) return;
      if (check(f)) {
        var out = document.getElementById(f.id + "-err");
        if (out) { out.dataset.key = "msg.required"; out.textContent = t("msg.required"); }
        f.setAttribute("aria-invalid", "true");
      }
      if (!first) first = f;
    });
    show({ key: "msg.fix", bad: true });
    if (first) first.focus();
  }
  document.addEventListener("site:lang", render);

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var bad = fields.filter(function (f) { return !check(f); });
    if (bad.length) { state = { key: "msg.fix", bad: true }; render(); bad[0].focus(); return; }
    if (form.website.value) return; /* spam trap */
    var text = summary();
    if (endpoint) {
      button.disabled = true; button.setAttribute("aria-busy", "true");
      show({ key: "msg.sending" });
      send(payload(), true)
        .then(function () { form.reset(); show({ key: "msg.sent" }); })
        .catch(function (err) {
          if (err && err.status === 400 && err.fields && err.fields.length) { serverErrors(err.fields); return; }
          show({ key: err && err.status === 429 ? "msg.rate" : "msg.failed", bad: true, text: text });
        })
        .then(function () { button.disabled = false; button.removeAttribute("aria-busy"); });
    } else if (cfg.email) {
      show({ key: "msg.mailto", text: text });
      window.location.href = mailto(text);
    } else if (wa) {
      show({ key: "msg.wa", text: text });
    } else {
      show({ key: "msg.noconfig", bad: true, text: text });
    }
  });
})();
