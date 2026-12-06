// Program page: one program as one business function sees it. Renders the payload in the page's
// <script id="data"> block: painted source, rules and requirements by disposition, and a switcher
// to the same program's page in its other business functions.
(function () {
  "use strict";
  var D = JSON.parse(document.getElementById('data').textContent);
  // Disposition labels, definitions and behaviour are shared by every page (dispositions.js);
  // their colours are in dispositions.css.
  var LABEL = {}, TIP = {}, GROUPED = {}, GROUPS_OQ = {}, EXPANDED = {}, SHARE_KEY = null, COUNT_KEY = null;
  window.DISPOSITIONS.forEach(function (d) {
    LABEL[d.key] = d.label; TIP[d.key] = d.tip; EXPANDED[d.key] = d.expandLines;
    if (d.groupHeading) GROUPED[d.key] = d.groupHeading;   // rules listed under their requirement
    if (d.groupsOpenQuestions) GROUPS_OQ[d.key] = true;     // ...or under their open question
    if (d.switcherShare) SHARE_KEY = d.key;
    if (d.switcherCount) COUNT_KEY = d.key;
  });
  // Per-line dispositions and notes arrive run-length encoded.
  function expand(runs, map) {
    var out = [];
    runs.forEach(function (run) { for (var i = 0; i < run[1]; i++) out.push(map ? map(run[0]) : run[0]); });
    return out;
  }
  D.disp = expand(D.dispRuns);
  D.lineNote = expand(D.noteRuns, function (index) { return D.noteTable[index]; });
  // The analysis dispositions always show; any other only when this page has it.
  var present = {};
  D.disp.forEach(function (k) { present[k] = true; });
  D.rules.forEach(function (r) { present[r.disp] = true; });
  var KEYS = window.DISPOSITIONS.filter(function (d) { return d.analysis || present[d.key]; })
    .map(function (d) { return d.key; });
  var N = D.lines.length;
  var state = { filter:null, q:'' };

  function $(id) { return document.getElementById(id); }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]; }); }
  function md(s) { return esc(s).replace(/`([^`]+)`/g, '<code>$1</code>'); }
  function fmt(n) { return n.toLocaleString('en-US'); }
  function pct(n, d) { return d ? (100 * n / d).toFixed(1) + '%' : '0.0%'; }
  function cvar(k) { return 'var(--' + k + ')'; }
  function plural(n, word) { return n + ' ' + word + (n === 1 ? '' : 's'); }
  function ranges(lines) {
    var out = [], s = null, p = null;
    lines.forEach(function (l) {
      if (s === null) { s = p = l; return; }
      if (l === p + 1) { p = l; return; }
      out.push([s, p]); s = p = l;
    });
    if (s !== null) out.push([s, p]);
    return out;
  }
  function reqId(key) { return (D.requirements[key] || {}).id || key; }
  function ruleName(r) { return r.name || 'Business rule'; }

  // ---- derived data ----
  var lineRules = new Array(N + 1);
  D.rules.forEach(function (r, i) {
    r.idx = i;
    r.lines = r.lines.filter(function (l) { return l >= 1 && l <= N; });
    r.first = r.lines.length ? r.lines[0] : 1e9;
    r.req = r.reqs.length ? r.reqs[0] : '';
    r.lines.forEach(function (l) { (lineRules[l] = lineRules[l] || []).push(i); });
  });
  var lineCt = {}, ruleCt = {};
  KEYS.forEach(function (k) { lineCt[k] = 0; ruleCt[k] = 0; });
  D.disp.forEach(function (d) { lineCt[d]++; });
  D.rules.forEach(function (r) { ruleCt[r.disp]++; });

  // The Traced section groups rules under requirements and the open question section under open
  // questions, so each requirement or open question has one box, in its own section.
  function groupKeys(r) {
    return r.reqs.filter(function (key) { return !!(D.requirements[key] || {}).openQuestion === !!GROUPS_OQ[r.disp]; });
  }
  // One item per requirement (or open question); a rule backing several is in each.
  var reqItems = {}, reqItemList = [];
  D.rules.forEach(function (r) {
    if (!GROUPED[r.disp]) return;
    groupKeys(r).forEach(function (key) {
      var q = reqItems[key];
      if (!q) {
        q = reqItems[key] = { isReq:true, req:key, disp:r.disp, idx:reqItemList.length, rules:[], lines:[] };
        reqItemList.push(q);
      }
      q.rules.push(r);
    });
  });
  Object.keys(reqItems).forEach(function (k) {
    var q = reqItems[k], u = {};
    q.rules.sort(function (a, b) { return a.first - b.first || a.id.localeCompare(b.id); });
    q.rules.forEach(function (r) { r.lines.forEach(function (l) { u[l] = 1; }); });
    q.lines = Object.keys(u).map(Number).sort(function (a, b) { return a - b; });
  });

  // Lines no rule cites still have a disposition: one card per disposition and sub-reason, holding
  // every such line wherever it falls in the file.
  var blocks = [], blockOf = new Array(N + 1);
  (function () {
    var byReason = {};
    for (var l = 1; l <= N; l++) {
      if (lineRules[l]) continue;
      var k = D.disp[l - 1], note = D.lineNote[l - 1] || '', key = k + '\u0000' + note;
      var b = byReason[key];
      if (!b) {
        b = byReason[key] = { idx:blocks.length, disp:k, note:note, block:true, lines:[] };
        blocks.push(b);
      }
      b.lines.push(l); blockOf[l] = b.idx;
    }
  })();

  // ---- header ----
  $('crumbs').innerHTML = '<a href="' + esc(D.reportHref) + '">Coverage report</a><span class="bc-sep" aria-hidden="true"></span>' +
    '<a href="' + esc(D.backHref) + '">' + esc(D.function) + '</a><span class="bc-sep" aria-hidden="true"></span>' +
    '<span aria-current="page">' + esc(D.program) + '</span>';
  $('title').innerHTML = esc(D.program) + (D.programType ? '<span class="type-pill">' + esc(D.programType) + '</span>' : '');
  $('sub').innerHTML = 'Source: <code>' + esc(D.sourcePath) + '</code>';
  (function () {
    var fns = D.functions, multi = fns.length > 1;
    if (!fns.length) {
      $('fnSwitch').innerHTML = '<div class="c-header"><h2>Business function</h2><p>This file is not in any selected business function: ' +
        'no business rules were fetched for it. Its lines show how the whole run classified them.</p></div>';
      return;
    }
    $('fnSwitch').innerHTML = '<div class="c-header"><h2>Business function</h2><p>' +
      (multi ? 'This file is in ' + fns.length + ' business functions. Dispositions are scoped to the selected one.' : 'This file is only in this business function.') + '</p></div>' +
      '<div class="fn-tabs">' + fns.map(function (f) {
        var cur = f.name === D.function, tot = 0;
        Object.keys(f.lines).forEach(function (k) { tot += f.lines[k]; });
        // Each function's own dispositions, which can include ones this page does not have.
        var fnKeys = window.DISPOSITIONS.map(function (d) { return d.key; })
          .filter(function (k) { return f.lines[k]; });
        var bar = fnKeys.map(function (k) {
          return '<span style="width:' + (100 * f.lines[k] / tot) + '%;background:' + cvar(k) + '" title="' + LABEL[k] + ' ' + fmt(f.lines[k]) + ' lines"></span>';
        }).join('');
        var inner = '<div class="nm"><span class="radio"></span>' + esc(f.name) +
          (cur ? '<span class="viewing">Viewing</span>' : '<span class="go">Switch &rsaquo;</span>') + '</div>' +
          '<div class="mbar">' + bar + '</div>' +
          '<div class="st"><b>' + pct(f.lines[SHARE_KEY] || 0, tot) + '</b> ' + esc(LABEL[SHARE_KEY]).toLowerCase() + ' &middot; <b>' + fmt(f.rules) + '</b> rules &middot; <b>' +
          fmt(f.requirements) + '</b> requirements &middot; <b>' + fmt(f.lines[COUNT_KEY] || 0) + '</b> ' + esc(LABEL[COUNT_KEY]).toLowerCase() + ' lines</div>';
        return cur ? '<div class="fn-tab cur" aria-current="page">' + inner + '</div>'
                   : '<a class="fn-tab" href="' + esc(f.href) + '" title="View ' + esc(D.program) + ' scoped to ' + esc(f.name) + '">' + inner + '</a>';
      }).join('') + '</div>';
  })();

  var reqCount = Object.keys(D.requirements).length;
  $('tiles').innerHTML = [
    ['', fmt(N), 'Lines of code'],
    ['', fmt(D.rules.length), 'Business Rules'],
    ['', fmt(reqCount), 'Requirements'],
    ['analyzed', pct(D.disp.filter(function (d) { return !!d; }).length, N), 'Lines Accounted For']
  ].map(function (t) { return '<div class="chip ' + t[0] + '"><span class="n">' + t[1] + '</span><span class="l">' + t[2] + '</span></div>'; }).join('');

  function bar(el, ct, total) {
    el.innerHTML = KEYS.filter(function (k) { return ct[k]; }).map(function (k) {
      return '<span data-k="' + k + '" style="width:' + (100 * ct[k] / total) + '%;background:' + cvar(k) + '" title="' +
        LABEL[k] + ' ' + fmt(ct[k]) + ' (' + pct(ct[k], total) + ')"></span>';
    }).join('');
  }
  bar($('barLines'), lineCt, N || 1);
  bar($('barRules'), ruleCt, D.rules.length || 1);
  $('legend').innerHTML = KEYS.map(function (k) {
    return '<span class="lg-item" style="--c:' + cvar(k) + '" title="' + esc(TIP[k]) + '"><span class="dot"></span>' + LABEL[k] +
      ' <span class="ct">' + fmt(ruleCt[k]) + '</span> rules <span class="pc">&middot; ' + fmt(lineCt[k]) + ' lines (' + pct(lineCt[k], N) + ')</span></span>';
  }).join('');

  $('dispFilter').innerHTML = '<button class="fbtn all on" data-k="" title="Show all dispositions"><span class="dot"></span>All</button>' +
    KEYS.map(function (k) {
      return '<button class="fbtn" data-k="' + k + '" style="--c:' + cvar(k) + '" title="' + esc(TIP[k]) + ' ' + fmt(ruleCt[k]) + ' rules, ' + fmt(lineCt[k]) + ' lines.">' +
        '<span class="dot"></span>' + LABEL[k] + ' <span class="ct">' + fmt(ruleCt[k]) + '</span> rules' +
        '<span class="pc">&middot; ' + fmt(lineCt[k]) + ' lines</span></button>';
    }).join('');
  $('dispFilter').onclick = function (e) {
    var b = e.target.closest('.fbtn'); if (!b) return;
    var k = b.getAttribute('data-k');
    setFilter(k && state.filter !== k ? k : null);
  };

  // ---- source ----
  $('srcTitle').textContent = D.sourcePath.split('/').pop();
  $('srcSub').textContent = ' · ' + fmt(N) + ' lines';
  var code = $('code'), html = [];
  for (var i = 1; i <= N; i++) {
    html.push('<div class="ln d-' + D.disp[i - 1] + '" id="L' + i + '" data-l="' + i + '"><span class="no">' + i +
      '</span><span class="tx">' + (esc(D.lines[i - 1]) || ' ') + '</span></div>');
  }
  code.innerHTML = html.join('');
  var lineEls = code.children;
  code.onclick = function (e) { var el = e.target.closest('.ln'); if (el) onLine(+el.getAttribute('data-l')); };

  // minimap
  var mm = $('minimap');
  (function () {
    var segs = [], s = 1;
    for (var i = 2; i <= N + 1; i++) {
      if (i > N || D.disp[i - 1] !== D.disp[s - 1]) { segs.push([s, i - 1, D.disp[s - 1]]); s = i; }
    }
    mm.innerHTML = segs.map(function (g) {
      return '<div class="seg" data-k="' + g[2] + '" style="top:' + (100 * (g[0] - 1) / N) + '%;height:' + Math.max(100 * (g[1] - g[0] + 1) / N, 0.25) +
        '%;background:' + cvar(g[2]) + '"></div>';
    }).join('') + '<div class="view" id="mmView"></div>';
  })();
  mm.onclick = function (e) {
    var r = mm.getBoundingClientRect();
    scrollToLine(Math.max(1, Math.min(N, Math.round((e.clientY - r.top) / r.height * N))));
  };
  function syncView() {
    var v = $('mmView'), h = code.scrollHeight || 1;
    v.style.top = (100 * code.scrollTop / h) + '%';
    v.style.height = (100 * code.clientHeight / h) + '%';
  }
  code.addEventListener('scroll', syncView);
  window.addEventListener('resize', syncView);

  function setMarks(lines) {
    mm.querySelectorAll('.mark').forEach(function (m) { m.remove(); });
    ranges(lines).forEach(function (rg) {
      var m = document.createElement('div');
      m.className = 'mark'; m.style.top = (100 * (rg[0] - 1) / N) + '%';
      mm.appendChild(m);
    });
  }
  function scrollToLine(l) {
    var el = lineEls[l - 1]; if (!el) return;
    code.scrollTo({ top:Math.max(0, el.offsetTop - code.clientHeight / 2 + 9), behavior:'smooth' });
  }

  // ---- highlight / selection ----
  function clearHl() {
    document.querySelectorAll('.hl').forEach(function (x) { x.classList.remove('hl'); });
    setMarks([]);
  }
  function hlLines(lines) {
    lines.forEach(function (l) { if (lineEls[l - 1]) lineEls[l - 1].classList.add('hl'); });
    setMarks(lines);
  }
  // a selection must stay visible: drop a filter or search that would hide it
  function ensureVisible(lines, items) {
    var hidden = state.filter && (lines.some(function (l) { return D.disp[l - 1] !== state.filter; }) ||
      items.some(function (it) { return it.disp !== state.filter; }));
    if (hidden) setFilter(null);
    if (state.q && items.some(function (it) { return !itemEls(it).length; })) {
      state.q = ''; $('q').value = ''; renderList();
    }
  }
  // A rule's card is repeated under each requirement it backs, so a rule can have several cards.
  function itemEls(it) {
    var sel = it.isReq ? '#Q' + it.idx : it.block ? '#B' + it.idx : '.card[data-r="' + it.idx + '"]';
    return Array.prototype.slice.call($('list').querySelectorAll(sel));
  }
  // scroll only the right-hand list (scrollIntoView would also move the window)
  function revealCard(el) {
    for (var d = el.closest('details'); d; d = d.parentElement.closest('details')) d.open = true;
    var list = $('list'), a = el.getBoundingClientRect(), b = list.getBoundingClientRect();
    if (a.top < b.top || a.bottom > b.bottom) list.scrollTop += a.top - b.top - 12;
  }
  function select(items, lines, scrollSrc) {
    ensureVisible(lines, items);
    clearHl(); hlLines(lines);
    var first = null;
    items.forEach(function (it) {
      itemEls(it).forEach(function (c) { c.classList.add('hl'); first = first || c; });
    });
    if (first) revealCard(first);
    if (scrollSrc && lines.length) scrollToLine(lines[0]);
  }
  function pill(d) { return '<span class="badge" style="--c:' + cvar(d) + '">' + LABEL[d] + '</span>'; }

  function onLine(l) {
    var rs = (lineRules[l] || []).map(function (i) { return D.rules[i]; }), d = D.disp[l - 1], note = D.lineNote[l - 1];
    var items = rs.length ? rs : [blocks[blockOf[l]]];
    select(items, [l], false);
    $('status').innerHTML = '<b>Line ' + l + '</b> ' + pill(d) +
      (rs.length ? ' cited by ' + plural(rs.length, 'rule')
                 : ' no rule cites this line' + (note ? ' · ' + esc(note) : ''));
  }
  function onItem(it, sub) {
    var lines = sub || it.lines;
    select([it], lines, true);
    var name = it.isReq ? esc(reqId(it.req)) + ' · ' + plural(it.rules.length, 'rule')
      : it.block ? 'Lines with no rule'
      : esc(it.id) + ' · ' + esc(ruleName(it));
    $('status').innerHTML = '<b>' + name + '</b> ' + pill(it.disp) + ' ' +
      (lines.length ? ranges(lines).length + ' range(s), ' + lines.length + ' lines' : 'no line citations');
  }

  // ---- filter bar ----
  function setFilter(k) {
    state.filter = k || null;
    document.querySelectorAll('#dispFilter .fbtn').forEach(function (b) { b.classList.toggle('on', (b.getAttribute('data-k') || null) === state.filter); });
    ['barLines', 'barRules'].forEach(function (id) {
      var el = $(id); el.classList.toggle('dimmed', !!state.filter);
      el.querySelectorAll('span').forEach(function (s) { s.classList.toggle('on', s.getAttribute('data-k') === state.filter); });
    });
    for (var i = 0; i < N; i++) lineEls[i].classList.toggle('fade', !!state.filter && D.disp[i] !== state.filter);
    mm.querySelectorAll('.seg').forEach(function (s) { s.classList.toggle('fade', !!state.filter && s.getAttribute('data-k') !== state.filter); });
    renderList();
  }
  $('q').oninput = function () { state.q = this.value.trim().toLowerCase(); renderList(); };
  $('resetF').onclick = function () { state.q = ''; $('q').value = ''; setFilter(null); };
  $('expandAll').onclick = function () { $('list').querySelectorAll('details').forEach(function (d) { d.open = true; }); };
  $('collapseAll').onclick = function () { $('list').querySelectorAll('details').forEach(function (d) { d.open = false; }); };

  // ---- right pane: one section per disposition ----
  function hit(parts) { return !state.q || parts.join(' ').toLowerCase().indexOf(state.q) !== -1; }
  function sourceOf(lines) { return lines.map(function (l) { return D.lines[l - 1]; }); }
  // A rule also matches on the code of the lines it cites in this file.
  function ruleMatches(r) {
    var reqText = r.reqs.map(function (k) { var q = D.requirements[k]; return q ? q.id + ' ' + q.text : k; });
    var files = r.elsewhere.map(function (f) { return f.path; }).concat(r.home ? [r.home.path] : []);
    return hit([r.id, r.name, r.text, r.reason].concat(reqText, files, sourceOf(r.lines)));
  }
  function blockMatches(b) {
    return hit([b.note].concat(sourceOf(b.lines)));
  }
  function rangeLinks(lines) {
    return ranges(lines).map(function (x) {
      return '<span class="rg" data-a="' + x[0] + '" data-b="' + x[1] + '">' + (x[0] === x[1] ? x[0] : x[0] + '–' + x[1]) + '</span>';
    }).join('');
  }
  function requirementText(key) {
    var q = D.requirements[key];
    return q ? (q.kind ? '<span class="k">' + esc(q.kind) + '</span>' : '') + md(q.text) : '';
  }
  function ruleCard(r, inReq) {
    var reason = r.reason ? r.reason.replace(/^\[([^\]]+)\]\s*/, function (_, s) { return '\u0000' + s + '\u0001'; }) : '';
    reason = md(reason).replace(/\u0000([^\u0001]*)\u0001/, '<span class="src">$1</span>');
    // Inside a requirement group the group shows its requirement; the card shows only the rule.
    var shown = inReq ? [] : r.reqs, rg = rangeLinks(r.lines);
    var reqs = shown.length ? '<div class="c-reqs">' + shown.map(function (k) { return '<span class="c-req" title="' + esc((D.requirements[k] || {}).text || '') + '">' + esc(reqId(k)) + '</span>'; }).join('') + '</div>' : '';
    var reqText = !inReq && r.req ? '<div class="c-reqtext">' + requirementText(r.req) + '</div>' : '';
    return '<div class="card" data-r="' + r.idx + '" style="--c:' + cvar(r.disp) + ';--bg:var(--' + r.disp + '-bg)">' +
      '<div class="c-head"><span class="badge">' + LABEL[r.disp] + '</span><span class="c-name">' + esc(ruleName(r)) + '</span>' +
      '<span class="c-id" title="Rule ID">' + esc(r.id) + '</span></div>' + reqs + reqText +
      (r.text ? '<div class="c-text">' + md(r.text) + '</div>' : '') +
      (reason ? '<div class="c-reason">' + reason + '</div>' : '') +
      '<div class="c-lines">' + (rg ? 'Lines ' + rg : 'No line citations in this file') + '</div>' +
      otherFiles(r) + '</div>';
  }
  // The other files a rule touches: the program it belongs to, and the files it cites lines in.
  function fileLink(f, text) {
    return f.href ? '<a href="' + esc(f.href) + '" title="' + esc(f.path) + '">' + text + '</a>' : '<span title="' + esc(f.path) + '">' + text + '</span>';
  }
  function lineSpans(lines) {
    return ranges(lines).map(function (x) { return x[0] === x[1] ? x[0] : x[0] + '–' + x[1]; }).join(', ');
  }
  function otherFiles(r) {
    var parts = [], homeLines = null;
    r.elsewhere.forEach(function (f) {
      if (r.home && f.path === r.home.path) { homeLines = f; return; }   // shown on the "Belongs to" line
      parts.push('In ' + fileLink(f, '<code>' + esc(f.file) + '</code>') + ': lines ' + lineSpans(f.lines));
    });
    if (r.home) {
      var link = homeLines || r.home;
      parts.unshift('Belongs to ' + fileLink(link, '<code>' + esc(r.home.file) + '</code>') +
        (homeLines ? ': lines ' + lineSpans(homeLines.lines) : ''));
    }
    return parts.length ? '<div class="c-files">' + parts.join('<br>') + '</div>' : '';
  }
  function blockCard(b) {
    return '<div class="card blk" id="B' + b.idx + '" data-b="' + b.idx + '" style="--c:' + cvar(b.disp) + ';--bg:var(--' + b.disp + '-bg)">' +
      '<div class="c-head"><span class="badge">' + plural(b.lines.length, 'line') + '</span>' +
      (b.note ? '<span class="c-name">' + esc(b.note) + '</span>' : '') + '</div>' +
      '<div class="c-lines">Lines ' + rangeLinks(b.lines) + '</div></div>';
  }
  // Rules grouped under each requirement (or open question) they cite, so a rule backing several
  // is listed under each. The header shows it once plus totals for ALL of its rules; when search
  // hides some, the header says so.
  function reqGroupsHtml(rs, noun) {
    var byReq = {}, order = [], loose = [];
    rs.forEach(function (r) {
      var keys = groupKeys(r);
      if (!keys.length) { loose.push(r); return; }
      keys.forEach(function (key) {
        if (!byReq[key]) { byReq[key] = []; order.push(key); }
        byReq[key].push(r);
      });
    });
    order.sort(function (a, b) { return reqId(a).localeCompare(reqId(b), 'en', { numeric:true }); });
    return order.length + ' ' + noun.toLowerCase() + ' &middot; ' + plural(rs.length, 'rule') + '</span></div>' + order.map(function (k) {
      var q = reqItems[k], req = D.requirements[k], shown = byReq[k];
      shown.sort(function (a, b) { return a.first - b.first || a.id.localeCompare(b.id); });
      var tip = reqId(k) + ' is implemented by ' + plural(q.rules.length, 'rule') + ':\n' +
        q.rules.map(function (r) { return '• ' + r.id + '  ' + ruleName(r); }).join('\n');
      var n = q.rules.length;
      var count = shown.length < n ? '<span class="part">' + shown.length + ' of ' + n + ' rules match</span>' : plural(n, 'rule');
      return '<div class="reqgrp" id="Q' + q.idx + '" data-q="' + q.idx + '">' +
        '<div class="rq-head" title="Click to highlight every line this covers"><div class="rq-title">' +
        '<span class="rq-id" title="' + esc(tip) + '">' + esc(reqId(k)) + '</span>' + (req && req.kind ? '<span class="g-kind">' + esc(req.kind) + '</span>' : '') +
        '<span class="rq-count">' + count + ' &middot; ' + q.lines.length + ' lines</span></div>' +
        '<div class="rq-text">' + (req ? md(req.text) : '(text not found)') + '</div></div>' +
        '<div class="rq-body">' + shown.map(function (r) { return ruleCard(r, true); }).join('') + '</div></div>';
    }).join('') + loose.map(function (r) { return ruleCard(r); }).join('');
  }
  var openState = {};   // remembers which disposition sections the user collapsed
  function renderList() {
    var list = $('list'), out = '', shownR = 0, shownB = 0;
    KEYS.forEach(function (k) {
      if (state.filter && state.filter !== k) return;
      var rs = D.rules.filter(function (r) { return r.disp === k && ruleMatches(r); })
        .sort(function (a, b) { return a.first - b.first || a.id.localeCompare(b.id); });
      var bs = blocks.filter(function (b) { return b.disp === k && blockMatches(b); })
        .sort(function (a, b) { return b.lines.length - a.lines.length || a.lines[0] - b.lines[0]; });
      if (state.q && !rs.length && !bs.length) return;
      shownR += rs.length; shownB += bs.length;
      var noRuleLoc = bs.reduce(function (s, b) { return s + b.lines.length; }, 0);
      var open = openState[k] !== undefined ? openState[k] : true;
      out += '<details class="group bucket" data-k="' + k + '" style="--c:' + cvar(k) + '"' + (open ? ' open' : '') + '><summary><span class="chev">&#9654;</span><div class="g-main">' +
        '<div class="g-title"><span class="b-name">' + LABEL[k] + '</span>' +
        '<span class="b-stats"><b>' + fmt(ruleCt[k]) + '</b> rules &middot; <b>' + fmt(lineCt[k]) + '</b> lines (' + pct(lineCt[k], N) + ')</span></div>' +
        '<div class="g-text">' + esc(TIP[k]) + '</div></div></summary><div class="g-body">' +
        (rs.length ? '<div class="sub-head">' + (GROUPED[k] || 'Rules') + ' <span class="n">' +
          (GROUPED[k] ? reqGroupsHtml(rs, GROUPED[k]) : rs.length + '</span></div>' + rs.map(function (r) { return ruleCard(r); }).join('')) : '') +
        (bs.length ? '<details class="sub"' + (EXPANDED[k] || state.q ? ' open' : '') + '><summary class="sub-head" style="cursor:pointer">&#9656; Lines with no rule <span class="n">' +
          fmt(noRuleLoc) + ' lines, ' + plural(bs.length, 'reason') + ', largest first</span></summary>' + bs.map(blockCard).join('') + '</details>' : '') +
        (!rs.length && !bs.length ? '<div class="empty">Nothing in this disposition.</div>' : '') +
        '</div></details>';
    });
    $('fbCount').innerHTML = '<b>' + shownR + '</b> rules &middot; <b>' + shownB + '</b> reasons for lines with no rule';
    $('fbCount').title = 'Showing ' + shownR + ' of ' + D.rules.length + ' rules and ' + shownB + ' of ' + blocks.length + ' reasons for lines with no rule';
    $('resetF').disabled = !state.filter && !state.q;
    list.innerHTML = out || '<div class="empty">Nothing matches the current filter. <a href="#" id="resetLink">Reset</a></div>';
    var reset = $('resetLink');
    if (reset) reset.onclick = function (e) { e.preventDefault(); $('resetF').click(); };
  }
  $('list').addEventListener('toggle', function (e) {
    var d = e.target; if (d.classList && d.classList.contains('bucket')) openState[d.getAttribute('data-k')] = d.open;
  }, true);
  $('list').onclick = function (e) {
    if (e.target.closest('a')) return;   // a link to another file's page navigates
    var qh = e.target.closest('.rq-head');
    if (qh) {
      var q = reqItemList[+qh.parentElement.getAttribute('data-q')];
      select([q].concat(q.rules), q.lines, true);
      $('status').innerHTML = '<b>' + esc(reqId(q.req)) + '</b> ' + pill(q.disp) + ' ' + plural(q.rules.length, 'rule') +
        ', ' + ranges(q.lines).length + ' range(s), ' + q.lines.length + ' lines';
      return;
    }
    var c = e.target.closest('.card'); if (!c) return;
    var it = c.hasAttribute('data-r') ? D.rules[+c.getAttribute('data-r')] : blocks[+c.getAttribute('data-b')];
    var rg = e.target.closest('.rg');
    if (!rg) return onItem(it);
    var a = +rg.getAttribute('data-a'), b = +rg.getAttribute('data-b');
    onItem(it, it.lines.filter(function (l) { return l >= a && l <= b; }));
  };

  renderList();
  syncView();
  var m = location.hash.match(/^#line=(\d+)$/);  // deep link: page.html#line=560
  if (m && +m[1] >= 1 && +m[1] <= N) setTimeout(function () { onLine(+m[1]); code.scrollTop = Math.max(0, lineEls[+m[1] - 1].offsetTop - code.clientHeight / 2); }, 50);
})();
