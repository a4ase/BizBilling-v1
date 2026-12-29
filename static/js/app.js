/**
 * Kuvio — core application script
 * ---------------------------------------------------------------------------
 * 1. Settings store (theme, accent, sidebar, direction) — persisted in localStorage
 * 2. Toast store
 * 3. Reusable Alpine components (dataTable, copyBox, countUp ...)
 * 4. Chart helper (ApexCharts wrapper that follows the active theme)
 *
 * Requires Alpine.js. This file must be loaded BEFORE alpine.min.js.
 */
(function () {
  'use strict';

  var STORAGE_KEY = 'kuvio-settings';
  var DEFAULTS = { theme: 'light', accent: 'cobalt', sidebar: 'light', rail: false, width: 'fluid', dir: 'ltr' };

  function load() {
    var s = Object.assign({}, DEFAULTS);
    try { Object.assign(s, JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}')); } catch (e) { /* ignore */ }
    // Demo helper: ?theme=dark&accent=violet&sidebar=dark&dir=rtl overrides saved settings
    new URLSearchParams(location.search).forEach(function (v, k) {
      if (k in DEFAULTS) s[k] = v === 'true' ? true : v === 'false' ? false : v;
    });
    return s;
  }

  function isDark(theme) {
    return theme === 'dark' || (theme === 'system' && window.matchMedia('(prefers-color-scheme: dark)').matches);
  }

  /** Apply settings to <html>. Also called inline in <head> to avoid a flash of the wrong theme. */
  function apply(s) {
    var el = document.documentElement;
    el.classList.toggle('dark', isDark(s.theme));
    el.dataset.accent = s.accent;
    el.dataset.sidebar = s.sidebar;
    el.dataset.sidebarState = s.rail ? 'rail' : 'full';
    el.dataset.width = s.width;
    el.setAttribute('dir', s.dir);
  }

  var Kuvio = (window.Kuvio = window.Kuvio || {});
  Kuvio.defaults = DEFAULTS;
  Kuvio.load = load;
  Kuvio.apply = apply;

  /** Read a CSS custom property from :root, e.g. Kuvio.css('--kv-primary') */
  Kuvio.css = function (name) {
    return getComputedStyle(document.documentElement).getPropertyValue(name).trim();
  };

  /** Chart palette resolved from CSS variables (follows theme + accent). */
  Kuvio.palette = function () {
    return [1, 2, 3, 4, 5, 6].map(function (i) {
      var v = Kuvio.css('--kv-chart-' + i);
      return v.indexOf('var(') === 0 ? Kuvio.css('--kv-primary') : v;
    });
  };

  /** Copy text to the clipboard (with a fallback for non-secure contexts). Calls cb() when done. */
  Kuvio.copy = function (text, cb) {
    function fallback() {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.cssText = 'position:fixed;opacity:0;top:0';
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand('copy'); } catch (e) { /* ignore */ }
      document.body.removeChild(ta);
      if (cb) cb();
    }
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(function () { if (cb) cb(); }, fallback);
    } else {
      fallback();
    }
  };

  /* 4. Chart helper ------------------------------------------------------ */
  var charts = [];

  function baseOptions() {
    var muted = Kuvio.css('--kv-muted');
    var line = Kuvio.css('--kv-line');
    var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    return {
      chart: {
        fontFamily: 'inherit',
        toolbar: { show: false },
        zoom: { enabled: false },
        background: 'transparent',
        animations: { enabled: !reduced, speed: 500 },
      },
      colors: Kuvio.palette(),
      theme: { mode: document.documentElement.classList.contains('dark') ? 'dark' : 'light' },
      grid: { borderColor: line, strokeDashArray: 4, padding: { left: 8, right: 8 } },
      dataLabels: { enabled: false },
      markers: { strokeColors: Kuvio.css('--kv-surface') },
      stroke: { curve: 'smooth', width: 2.5, lineCap: 'round' },
      legend: { fontSize: '12px', labels: { colors: muted }, markers: { size: 5 }, itemMargin: { horizontal: 10 } },
      xaxis: {
        axisBorder: { show: false },
        axisTicks: { show: false },
        labels: { style: { colors: muted, fontSize: '12px' } },
      },
      yaxis: { labels: { style: { colors: muted, fontSize: '12px' } } },
      tooltip: { theme: document.documentElement.classList.contains('dark') ? 'dark' : 'light' },
    };
  }

  function merge(a, b) {
    var out = Array.isArray(a) ? a.slice() : Object.assign({}, a);
    Object.keys(b || {}).forEach(function (k) {
      var v = b[k];
      out[k] = v && typeof v === 'object' && !Array.isArray(v) && typeof out[k] === 'object' && !Array.isArray(out[k]) ? merge(out[k], v) : v;
    });
    return out;
  }

  /**
   * Create a theme-aware chart.
   * @param {string|Element} target  CSS selector or element
   * @param {Function|Object} options ApexCharts options, or a function (palette) => options so
   *                                  colours are re-resolved whenever the theme changes.
   */
  Kuvio.chart = function (target, options) {
    var el = typeof target === 'string' ? document.querySelector(target) : target;
    if (!el || typeof ApexCharts === 'undefined') return null;
    var entry = { el: el, options: options, instance: null };
    function build() {
      var opts = typeof entry.options === 'function' ? entry.options(Kuvio.palette()) : entry.options;
      return merge(baseOptions(), opts);
    }
    entry.render = function () {
      if (entry.instance) entry.instance.destroy();
      entry.instance = new ApexCharts(el, build());
      entry.instance.render();
    };
    entry.render();
    charts.push(entry);
    return entry;
  };

  window.addEventListener('kuvio:change', function () {
    charts.forEach(function (c) { c.render(); });
  });

  /* 1–3. Alpine ---------------------------------------------------------- */
  document.addEventListener('alpine:init', function () {
    var Alpine = window.Alpine;

    Alpine.store('kuvio', Object.assign(load(), {
      mobileNav: false,
      customizer: false,
      search: false,
      set: function (key, value) {
        this[key] = value;
        this.save();
      },
      toggleTheme: function () {
        this.set('theme', document.documentElement.classList.contains('dark') ? 'light' : 'dark');
      },
      toggleRail: function () {
        if (window.innerWidth < 1024) this.mobileNav = !this.mobileNav;
        else this.set('rail', !this.rail);
      },
      reset: function () {
        Object.assign(this, DEFAULTS);
        this.save();
      },
      save: function () {
        var s = {};
        var self = this;
        Object.keys(DEFAULTS).forEach(function (k) { s[k] = self[k]; });
        try { localStorage.setItem(STORAGE_KEY, JSON.stringify(s)); } catch (e) { /* storage unavailable */ }
        apply(s);
        requestAnimationFrame(function () { window.dispatchEvent(new CustomEvent('kuvio:change', { detail: s })); });
      },
    }));

    Alpine.store('toasts', {
      items: [],
      /** $store.toasts.push({ title, text, type: 'success' | 'danger' | 'warning' | 'info', timeout }) */
      push: function (toast) {
        var self = this;
        var item = Object.assign({ id: Date.now() + Math.random(), type: 'info', timeout: 4000 }, toast);
        this.items.push(item);
        if (item.timeout) setTimeout(function () { self.dismiss(item.id); }, item.timeout);
      },
      dismiss: function (id) {
        this.items = this.items.filter(function (t) { return t.id !== id; });
      },
    });

    /**
     * Client-side table: search, sort, pagination, row selection.
     * <div x-data="dataTable({ rows: [...], perPage: 8, searchKeys: ['name', 'email'] })">
     */
    Alpine.data('dataTable', function (config) {
      return {
        rows: config.rows || [],
        perPage: config.perPage || 10,
        searchKeys: config.searchKeys || null,
        query: '',
        filters: {},
        sortKey: config.sortKey || null,
        sortDir: config.sortDir || 'asc',
        page: 1,
        selected: [],
        get filtered() {
          var q = this.query.toLowerCase().trim();
          var keys = this.searchKeys;
          var filters = this.filters;
          var out = this.rows.filter(function (r) {
            var okQuery = !q || (keys || Object.keys(r)).some(function (k) { return String(r[k]).toLowerCase().indexOf(q) !== -1; });
            var okFilters = Object.keys(filters).every(function (k) { return !filters[k] || String(r[k]) === String(filters[k]); });
            return okQuery && okFilters;
          });
          var key = this.sortKey;
          if (key) {
            var dir = this.sortDir === 'asc' ? 1 : -1;
            out = out.slice().sort(function (a, b) {
              var x = a[key], y = b[key];
              if (typeof x === 'number' && typeof y === 'number') return (x - y) * dir;
              return String(x).localeCompare(String(y), undefined, { numeric: true }) * dir;
            });
          }
          return out;
        },
        get pages() { return Math.max(1, Math.ceil(this.filtered.length / this.perPage)); },
        get paged() {
          if (this.page > this.pages) this.page = this.pages;
          var start = (this.page - 1) * this.perPage;
          return this.filtered.slice(start, start + this.perPage);
        },
        get from() { return this.filtered.length ? (this.page - 1) * this.perPage + 1 : 0; },
        get to() { return Math.min(this.page * this.perPage, this.filtered.length); },
        get allSelected() {
          var sel = this.selected;
          return this.paged.length > 0 && this.paged.every(function (r) { return sel.indexOf(r.id) !== -1; });
        },
        sort: function (key) {
          if (this.sortKey === key) this.sortDir = this.sortDir === 'asc' ? 'desc' : 'asc';
          else { this.sortKey = key; this.sortDir = 'asc'; }
        },
        sortIcon: function (key) {
          if (this.sortKey !== key) return 'icon-chevrons-up-down';
          return this.sortDir === 'asc' ? 'icon-chevron-up' : 'icon-chevron-down';
        },
        toggleAll: function () {
          var sel = this.selected;
          if (this.allSelected) {
            var ids = this.paged.map(function (r) { return r.id; });
            this.selected = sel.filter(function (id) { return ids.indexOf(id) === -1; });
          } else {
            this.paged.forEach(function (r) { if (sel.indexOf(r.id) === -1) sel.push(r.id); });
          }
        },
        remove: function (id) {
          this.rows = this.rows.filter(function (r) { return r.id !== id; });
          this.selected = this.selected.filter(function (x) { return x !== id; });
        },
      };
    });

    /** Copyable code sample: <div x-data="copyBox"> <code x-ref="src">…</code> <button @click="copy()"> */
    Alpine.data('copyBox', function () {
      return {
        copied: false,
        copy: function () {
          var self = this;
          Kuvio.copy(this.$refs.src.textContent, function () {
            self.copied = true;
            setTimeout(function () { self.copied = false; }, 1600);
          });
        },
      };
    });

    /** Animated number: <span x-data="countUp(12840, { prefix: '$' })" x-text="display"></span> */
    Alpine.data('countUp', function (target, opts) {
      opts = opts || {};
      return {
        display: (opts.prefix || '') + '0' + (opts.suffix || ''),
        init: function () {
          var self = this;
          var decimals = opts.decimals || 0;
          var duration = opts.duration || 900;
          var start = null;
          var format = function (n) {
            return (opts.prefix || '') + n.toLocaleString('en-US', { minimumFractionDigits: decimals, maximumFractionDigits: decimals }) + (opts.suffix || '');
          };
          if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { self.display = format(target); return; }
          function step(ts) {
            if (!start) start = ts;
            var p = Math.min((ts - start) / duration, 1);
            self.display = format(target * (1 - Math.pow(1 - p, 3)));
            if (p < 1) requestAnimationFrame(step);
          }
          requestAnimationFrame(step);
        },
      };
    });
  });

  /* Global shortcuts: Ctrl/⌘ + K opens search */
  document.addEventListener('keydown', function (e) {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k' && window.Alpine && Alpine.store('kuvio')) {
      e.preventDefault();
      Alpine.store('kuvio').search = true;
    }
  });

  window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', function () {
    var s = load();
    if (s.theme === 'system') { apply(s); window.dispatchEvent(new CustomEvent('kuvio:change', { detail: s })); }
  });
})();
