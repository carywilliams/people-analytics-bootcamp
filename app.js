/* WorkforceLab: a small hash-routed static site.
   Course structure and review status come from content/course.json.
   Your own ticks are stored in this browser (localStorage). */
(function () {
  'use strict';

  var main = document.getElementById('main');
  var STORE = 'workforcelab.ticks.v1';
  var course = null;
  var textCache = {};

  var WORD = {
    reviewed: 'Reviewed',
    ticked: 'Done, ready for review',
    current: 'Do next',
    open: 'Available',
    locked: 'Locked'
  };
  var WHERE_LONG = { computer: 'Needs your dev setup', anywhere: 'No setup needed' };
  var WHERE_SHORT = { computer: 'Dev setup', anywhere: 'No setup needed' };
  var side = document.getElementById('side');

  /* ---------- helpers ---------- */

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  function loadTicks() {
    try { return JSON.parse(localStorage.getItem(STORE)) || {}; } catch (e) { return {}; }
  }
  function saveTicks() {
    try { localStorage.setItem(STORE, JSON.stringify(ticks)); } catch (e) { /* storage unavailable */ }
  }
  var ticks = loadTicks();

  function fetchText(url) {
    if (textCache[url]) return Promise.resolve(textCache[url]);
    return fetch(url, { cache: 'no-cache' }).then(function (r) {
      if (!r.ok) throw new Error(url + ' returned ' + r.status);
      return r.text();
    }).then(function (t) { textCache[url] = t; return t; });
  }

  function lessonNum(id) { return String(parseInt(id, 10)); }
  function domId(taskId) { return 'task-' + String(taskId).replace(/\./g, '-'); }

  function fmtDate(iso) {
    var d = new Date(iso + 'T12:00:00');
    if (isNaN(d)) return iso;
    return d.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' });
  }

  function allTasks() {
    var out = [];
    course.phases.forEach(function (p) {
      p.lessons.forEach(function (l) {
        l.tasks.forEach(function (t) { out.push({ task: t, lesson: l, phase: p }); });
      });
    });
    return out;
  }

  function state(t) {
    if (t.status === 'reviewed') return 'reviewed';
    if (t.status !== 'locked' && ticks[t.id]) return 'ticked';
    return t.status;
  }

  function isDone(t) { var s = state(t); return s === 'reviewed' || s === 'ticked'; }

  function findLesson(id) {
    for (var i = 0; i < course.phases.length; i++) {
      var p = course.phases[i];
      for (var j = 0; j < p.lessons.length; j++) {
        if (p.lessons[j].id === id) return { lesson: p.lessons[j], phase: p };
      }
    }
    return null;
  }

  function allLessons() {
    var out = [];
    course.phases.forEach(function (p) { p.lessons.forEach(function (l) { out.push({ lesson: l, phase: p }); }); });
    return out;
  }

  function renderMarkdown(md) {
    return window.marked ? window.marked.parse(md) : '<pre>' + esc(md) + '</pre>';
  }

  /* ---------- shared pieces ---------- */

  function progressHTML(list, rightText) {
    var done = list.filter(function (x) { return isDone(x.task); }).length;
    var segs = list.map(function (x) {
      return '<span class="s-' + state(x.task) + '"></span>';
    }).join('');
    return '<div class="progress">' +
      '<div class="progress-line"><span><strong>' + done + ' of ' + list.length + '</strong> tasks done</span>' +
      '<span>' + esc(rightText) + '</span></div>' +
      '<div class="tags" role="img" aria-label="' + done + ' of ' + list.length + ' tasks done">' + segs + '</div>' +
      '</div>';
  }

  function rowsHTML(list, opts) {
    opts = opts || {};
    if (!list.length) return '<p class="empty">' + esc(opts.empty || 'Nothing here yet.') + '</p>';
    return '<ul class="rows">' + list.map(function (x) {
      var t = x.task;
      var s = state(t);
      var checked = (s === 'reviewed' || s === 'ticked') ? ' checked' : '';
      var disabled = (s === 'reviewed' || s === 'locked') ? ' disabled' : '';
      var link = opts.linkLesson
        ? '<a href="#/lesson/' + x.lesson.id + '/' + t.id + '">Lesson ' + lessonNum(x.lesson.id) + '</a>'
        : '<a href="#/lesson/' + x.lesson.id + '/' + t.id + '">Instructions</a>';
      return '<li class="row s-' + s + '">' +
        '<input type="checkbox" id="tk-' + domId(t.id) + '" data-task="' + esc(t.id) + '"' + checked + disabled +
        ' aria-describedby="meta-' + domId(t.id) + '">' +
        '<label class="row-title" for="tk-' + domId(t.id) + '"><span class="row-code">' + esc(t.id) + '</span>' + esc(t.title) + '</label>' +
        '<div class="row-meta" id="meta-' + domId(t.id) + '"><span class="status-word">' + WORD[s] + '</span>' +
        '<span>' + WHERE_SHORT[t.where] + '</span>' + link + '</div>' +
        '</li>';
    }).join('') + '</ul>';
  }

  function enhance(root) {
    root.querySelectorAll('pre').forEach(function (pre) {
      var wrap = document.createElement('div');
      wrap.className = 'code-block';
      pre.parentNode.insertBefore(wrap, pre);
      wrap.appendChild(pre);
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'copy';
      b.textContent = 'Copy';
      b.setAttribute('aria-label', 'Copy code');
      wrap.appendChild(b);
    });
    root.querySelectorAll('table').forEach(function (t) {
      var wrap = document.createElement('div');
      wrap.className = 'table-wrap';
      t.parentNode.insertBefore(wrap, t);
      wrap.appendChild(t);
    });
    root.querySelectorAll('a[href^="http"]').forEach(function (a) {
      a.target = '_blank';
      a.rel = 'noopener';
    });
    root.querySelectorAll('h3').forEach(function (h) {
      var m = h.textContent.match(/^Task (\d+\.\d+)/);
      if (m) { h.id = domId(m[1]); h.classList.add('task-heading'); }
    });
  }

  /* Desktop sidebar: progress, next task, and the full outline */
  function renderSide(activeLesson, activeDoc) {
    if (!side) return;
    var tasks = allTasks();
    var done = tasks.filter(function (x) { return isDone(x.task); }).length;
    var cur = tasks.filter(function (x) { return x.task.id === course.currentTask; })[0];

    var html = '<div class="side-block"><p class="side-progress"><strong>' + done + ' of ' + tasks.length + '</strong> tasks done</p>' +
      '<div class="tags" aria-hidden="true">' + tasks.map(function (x) {
        return '<span class="s-' + state(x.task) + '"></span>';
      }).join('') + '</div><p class="side-updated">Updated ' + fmtDate(course.updated) + '</p></div>';

    if (cur) {
      html += '<a class="side-next" href="#/lesson/' + cur.lesson.id + '/' + cur.task.id + '">' +
        '<span class="side-next-label">Next</span>' +
        '<span class="side-next-id">' + esc(cur.task.id) + '</span>' +
        '<span class="side-next-title">' + esc(cur.task.title) + '</span></a>';
    }

    html += '<ol class="side-outline">' + course.phases.map(function (p) {
      var pt = tasks.filter(function (x) { return x.phase === p; });
      var pd = pt.filter(function (x) { return isDone(x.task); }).length;
      var inner = p.lessons.length
        ? '<ul>' + p.lessons.map(function (l) {
            var here = activeLesson === l.id;
            return '<li><a href="#/lesson/' + l.id + '"' + (here ? ' aria-current="page"' : '') + '>' +
              'Lesson ' + lessonNum(l.id) + ': ' + esc(l.title) + '</a></li>';
          }).join('') + '</ul>'
        : '';
      return '<li class="' + (p.lessons.length ? 'has-lessons' : 'no-lessons') + '">' +
        '<span class="side-phase"><span class="side-phase-num">' + p.id + '</span>' + esc(p.title) +
        (pt.length ? '<span class="side-phase-count">' + pd + '/' + pt.length + '</span>' : '') + '</span>' +
        inner + '</li>';
    }).join('') + '</ol>';

    html += '<p class="side-heading">Docs</p><ul class="side-docs">' + course.docs.map(function (d) {
      return '<li><a href="#/doc/' + d.id + '"' + (activeDoc === d.id ? ' aria-current="page"' : '') + '>' + esc(d.title) + '</a></li>';
    }).join('') + '</ul>';

    side.innerHTML = html;
  }

  function setNav(key) {
    document.querySelectorAll('[data-nav]').forEach(function (a) {
      if (a.getAttribute('data-nav') === key) a.setAttribute('aria-current', 'page');
      else a.removeAttribute('aria-current');
    });
  }

  /* ---------- views ---------- */

  function renderToday() {
    document.title = 'Today | WorkforceLab';
    var tasks = allTasks();
    var cur = tasks.filter(function (x) { return x.task.id === course.currentTask; })[0] ||
      tasks.filter(function (x) { return x.task.status === 'current'; })[0];
    var quick = tasks.filter(function (x) {
      return x.task.where === 'anywhere' && (x.task.status === 'open' || x.task.status === 'current') &&
        x !== cur;
    });

    var html = '<h1 class="page-title">Today</h1>';
    html += progressHTML(tasks, 'Updated ' + fmtDate(course.updated));

    if (cur) {
      var t = cur.task;
      var ticked = state(t) === 'ticked';
      html += '<section class="now" aria-labelledby="now-title">' +
        '<span class="now-status' + (ticked ? ' is-ticked' : '') + '">' + (ticked ? 'Ready for review' : 'Do next') + '</span>' +
        '<div class="now-id"><small>Task</small><b>' + esc(t.id) + '</b></div>' +
        '<h2 id="now-title">' + esc(t.title) + '</h2>' +
        '<dl class="fields">' +
        '<dt>Lesson</dt><dd>' + lessonNum(cur.lesson.id) + ': ' + esc(cur.lesson.title) + '</dd>' +
        '<dt>Phase</dt><dd>' + cur.phase.id + ': ' + esc(cur.phase.title) + '</dd>' +
        '<dt>Where</dt><dd>' + WHERE_LONG[t.where] + '</dd>' +
        '</dl>' +
        (ticked ? '<p class="now-note">You ticked this. Bring your result to your next review session so it can be checked and the next task unlocked.</p>' : '') +
        '<a class="button" href="#/lesson/' + cur.lesson.id + '/' + t.id + '">Open the task</a>' +
        '</section>';
    } else {
      html += '<p class="empty">No task is marked as next. Start a review session to pick up where you left off.</p>';
    }

    html += '<h2 class="section-title">No setup needed</h2>';
    html += rowsHTML(quick, { linkLesson: true, empty: 'Every open task needs your dev setup right now.' });

    if (cur) {
      var curIdx = tasks.indexOf(cur);
      var coming = tasks.slice(curIdx + 1).filter(function (x) { return x.task.status === 'locked'; }).slice(0, 3);
      if (coming.length) {
        html += '<h2 class="section-title">Coming up</h2>';
        html += rowsHTML(coming, { linkLesson: true });
      }
    }

    main.innerHTML = html;
  }

  function renderCourse() {
    document.title = 'Course | WorkforceLab';
    var tasks = allTasks();
    var cur = tasks.filter(function (x) { return x.task.id === course.currentTask; })[0];

    var html = '<h1 class="page-title">Course</h1>' +
      '<p class="page-sub">Eight projects and a capstone. Projects 0 and 1 are fully written; later lessons are written when you reach them, based on how the earlier reviews went.</p>';
    html += progressHTML(tasks, course.phases.length + ' phases');

    html += course.phases.map(function (p) {
      var pt = tasks.filter(function (x) { return x.phase === p; });
      var done = pt.filter(function (x) { return isDone(x.task); }).length;
      var active = cur && cur.phase === p;
      var complete = pt.length > 0 && pt.every(function (x) { return x.task.status === 'reviewed'; });
      var count = pt.length ? done + ' of ' + pt.length + ' tasks done' : 'Lessons not written yet';
      var cls = 'phase' + (active ? ' is-active' : '') + (complete ? ' is-done' : '');

      var body = '<p>' + esc(p.goal) + '</p>';
      if (p.lessons.length) {
        body += '<ul class="lesson-links">' + p.lessons.map(function (l) {
          var ld = l.tasks.filter(function (t) { return isDone(t); }).length;
          return '<li><a href="#/lesson/' + l.id + '">Lesson ' + lessonNum(l.id) + ': ' + esc(l.title) +
            '<span>' + ld + ' of ' + l.tasks.length + '</span></a></li>';
        }).join('') + '</ul>';
      } else {
        body += '<ul class="concepts" aria-label="Concepts">' + p.concepts.map(function (c) {
          return '<li>' + esc(c) + '</li>';
        }).join('') + '</ul>';
      }
      body += '<p><strong>You’ll finish with:</strong> ' + esc(p.deliverable) + '</p>';

      return '<details class="' + cls + '"' + (active ? ' open' : '') + '>' +
        '<summary><span class="phase-num" aria-hidden="true">' + p.id + '</span>' +
        '<span><span class="phase-name">Phase ' + p.id + ': ' + esc(p.title) + '</span><br>' +
        '<span class="phase-count">' + count + '</span></span>' +
        (p.demo ? '<span class="phase-demo">' + esc(p.demo) + '</span>' : '<span></span>') +
        '</summary><div class="phase-body">' + body + '</div></details>';
    }).join('');

    main.innerHTML = html;
  }

  function renderLesson(id, taskId) {
    var found = findLesson(id);
    if (!found) { renderNotFound(); return; }
    var l = found.lesson, p = found.phase;
    document.title = 'Lesson ' + lessonNum(l.id) + ': ' + l.title + ' | WorkforceLab';
    main.innerHTML = '<p class="loading">Loading the lesson…</p>';

    fetchText(l.file).then(function (md) {
      var lessons = allLessons();
      var idx = lessons.findIndex(function (x) { return x.lesson === l; });
      var prev = lessons[idx - 1], next = lessons[idx + 1];
      var list = l.tasks.map(function (t) { return { task: t, lesson: l, phase: p }; });

      main.innerHTML =
        '<p class="crumb"><a href="#/course">Course</a> / Phase ' + p.id + ', lesson ' + lessonNum(l.id) + '</p>' +
        '<article class="prose">' + renderMarkdown(md) + '</article>' +
        '<section class="lesson-tasks" aria-labelledby="lt-title"><h2 class="section-title" id="lt-title">Tasks in this lesson</h2>' +
        rowsHTML(list) + '</section>' +
        '<nav class="pager" aria-label="Lessons">' +
        (prev ? '<a href="#/lesson/' + prev.lesson.id + '">Lesson ' + lessonNum(prev.lesson.id) + ': ' + esc(prev.lesson.title) + '</a>' : '<span></span>') +
        (next ? '<a href="#/lesson/' + next.lesson.id + '">Lesson ' + lessonNum(next.lesson.id) + ': ' + esc(next.lesson.title) + '</a>' : '<span></span>') +
        '</nav>';
      enhance(main.querySelector('.prose'));
      if (taskId) {
        var target = document.getElementById(domId(taskId));
        if (target) target.scrollIntoView({ block: 'start' });
      }
    }).catch(showError);
  }

  function renderDocs() {
    document.title = 'Docs | WorkforceLab';
    main.innerHTML = '<h1 class="page-title">Docs</h1>' +
      '<p class="page-sub">The roadmap, coverage matrix, setup, standards and interview material. Lessons link here when you need them.</p>' +
      '<ul class="doc-links">' + course.docs.map(function (d) {
        return '<li><a href="#/doc/' + d.id + '"><b>' + esc(d.title) + '</b><span>' + esc(d.about) + '</span></a></li>';
      }).join('') + '</ul>';
  }

  function renderDoc(id) {
    var d = course.docs.filter(function (x) { return x.id === id; })[0];
    if (!d) { renderNotFound(); return; }
    document.title = d.title + ' | WorkforceLab';
    main.innerHTML = '<p class="loading">Loading…</p>';
    fetchText(d.file).then(function (md) {
      main.innerHTML = '<p class="crumb"><a href="#/docs">Docs</a></p><article class="prose">' + renderMarkdown(md) + '</article>';
      enhance(main.querySelector('.prose'));
    }).catch(showError);
  }


  /* ---------- skills tracker ---------- */

  function pips(n, total) {
    var out = '';
    for (var i = 1; i <= total; i++) out += '<i class="' + (n !== null && i <= n ? 'on' : '') + '"></i>';
    return '<span class="pips" aria-hidden="true">' + out + '</span>';
  }

  function renderTracker() {
    document.title = 'Skills tracker | WorkforceLab';
    main.innerHTML = '<p class="loading">Loading the tracker…</p>';
    fetch('content/tracker.json', { cache: 'no-cache' }).then(function (r) {
      if (!r.ok) throw new Error('tracker.json returned ' + r.status);
      return r.json();
    }).then(function (t) {
      var must = t.skills.filter(function (s) { return s.priority === 'Must'; });
      var assessed = t.skills.filter(function (s) { return s.assessed !== null; });
      var ready = must.filter(function (s) { return s.assessed !== null && s.assessed >= s.target; });
      var html = '<h1 class="page-title">Skills tracker</h1>' +
        '<p class="page-sub">' + esc(t.rule) + '</p>' +
        '<div class="readiness"><p><b>' + ready.length + ' of ' + must.length + '</b> must-have skills at target level</p>' +
        '<p><b>' + assessed.length + ' of ' + t.skills.length + '</b> skills assessed so far · updated ' + fmtDate(t.updated) + '</p></div>' +
        '<ul class="skill-rows">' + t.skills.map(function (s) {
          return '<li><div class="skill-head"><b>' + esc(s.name) + '</b><span class="prio prio-' + s.priority.toLowerCase() + '">' + esc(s.priority) + '</span></div>' +
            '<dl class="skill-levels">' +
            '<dt>Assessed</dt><dd>' + pips(s.assessed, 5) + (s.assessed === null ? ' Not yet' : ' Level ' + s.assessed) + '</dd>' +
            '<dt>Target</dt><dd>Level ' + s.target + '</dd></dl>' +
            '<p class="skill-note"><span>Projects:</span> ' + esc(s.projects) + '</p>' +
            '<p class="skill-note"><span>Evidence:</span> ' + esc(s.evidence || 'None yet') + '</p>' +
            '<p class="skill-note"><span>Next:</span> ' + esc(s.next) + '</p></li>';
        }).join('') + '</ul>' +
        '<h2 class="section-title">What the levels mean</h2><ol class="scale" start="0">' + t.scale.map(function (l) {
          return '<li><b>' + esc(l.name) + '.</b> ' + esc(l.means) + '</li>';
        }).join('') + '</ol>';
      main.innerHTML = html;
    }).catch(showError);
  }

  function renderNotFound() {
    document.title = 'Not found | WorkforceLab';
    main.innerHTML = '<h1 class="page-title">Page not found</h1><p class="page-sub">That link doesn’t match a lesson or doc. <a href="#/">Go to Today</a>.</p>';
  }

  function showError(err) {
    var local = location.protocol === 'file:';
    main.innerHTML = '<p class="error">' +
      (local
        ? 'The course content can’t load when index.html is opened directly from a folder. In PowerShell, go to this folder, run <code>py -m http.server</code>, then open http://localhost:8000.'
        : 'The course content didn’t load (' + esc(err && err.message ? err.message : 'unknown error') + '). Check your connection and reload the page.') +
      '</p>';
  }

  /* ---------- routing and events ---------- */

  function route() {
    var parts = location.hash.replace(/^#\/?/, '').split('/').filter(Boolean);
    var view = parts[0] || 'today';
    var navKey = { lesson: 'course', doc: 'docs' }[view] || view;
    setNav(navKey);

    renderSide(view === 'lesson' ? parts[1] : null, view === 'doc' ? parts[1] : null);

    if (view === 'today') renderToday();
    else if (view === 'course') renderCourse();
    else if (view === 'lesson') renderLesson(parts[1], parts[2]);
    else if (view === 'docs') renderDocs();
    else if (view === 'doc') renderDoc(parts[1]);
    else if (view === 'tracker') renderTracker();
    else renderNotFound();

    if (!(view === 'lesson' && parts[2])) window.scrollTo(0, 0);
    main.focus({ preventScroll: true });
  }

  main.addEventListener('change', function (e) {
    var box = e.target;
    if (!box.matches || !box.matches('input[data-task]')) return;
    var id = box.getAttribute('data-task');
    if (box.checked) ticks[id] = true; else delete ticks[id];
    saveTicks();
    var y = window.scrollY;
    var parts = location.hash.replace(/^#\/?/, '').split('/').filter(Boolean);
    if (parts[0] === 'lesson') {
      // Re-render only the task list so the reading position and open hints stay put.
      var found = findLesson(parts[1]);
      var section = main.querySelector('.lesson-tasks');
      if (found && section) {
        var list = found.lesson.tasks.map(function (t) { return { task: t, lesson: found.lesson, phase: found.phase }; });
        section.innerHTML = '<h2 class="section-title" id="lt-title">Tasks in this lesson</h2>' + rowsHTML(list);
        renderSide(parts[1], null);
        var again = document.getElementById('tk-' + domId(id));
        if (again) again.focus();
      }
    } else {
      route();
      window.scrollTo(0, y);
      var el = document.getElementById('tk-' + domId(id));
      if (el) el.focus({ preventScroll: true });
    }
  });

  main.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.copy');
    if (!b) return;
    var code = b.parentNode.querySelector('pre').innerText;
    var done = function () {
      b.textContent = 'Copied';
      setTimeout(function () { b.textContent = 'Copy'; }, 1500);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(code).then(done, function () { b.textContent = 'Select and copy'; });
    } else {
      b.textContent = 'Select and copy';
    }
  });

  window.addEventListener('hashchange', route);

  fetch('content/course.json', { cache: 'no-cache' })
    .then(function (r) {
      if (!r.ok) throw new Error('course.json returned ' + r.status);
      return r.json();
    })
    .then(function (data) { course = data; route(); })
    .catch(showError);
})();
