from pathlib import Path

src = Path("index (1).html")
text = src.read_text(encoding="utf-8")

old_form = """    <form class="form rv" id="call-form" novalidate>
      <h3>Contact Us</h3>
      <div class="row2">
        <label>Name<input id="f-name" name="name" autocomplete="name" required></label>
        <label>Work email<input id="f-email" name="email" type="email" autocomplete="email" required></label>
      </div>
      <div class="row2">
        <label>Company<input name="company" autocomplete="organization"></label>
        <label>Your PMS<input name="system" placeholder="For example Danaos or AMOS"></label>
      </div>
      <label>About your Fleet/Query<textarea name="fleet" rows="3"></textarea></label>"""

new_form = """    <form class="form rv" id="call-form" action="https://docs.google.com/forms/d/e/1FAIpQLSdaziih7eF6nak-rCwyDibJxM1UfnklV--cP1TljhELcANcxA/formResponse" method="POST" target="gform-frame" novalidate>
      <h3>Contact Us</h3>
      <div class="row2">
        <label>Name<input id="f-name" name="entry.1052419966" autocomplete="name" required></label>
        <label>Work email<input id="f-email" name="entry.182647135" type="email" autocomplete="email" required></label>
      </div>
      <div class="row2">
        <label>Company<input id="f-company" name="entry.1154193437" autocomplete="organization" required></label>
        <label>Your PMS<input id="f-pms" name="entry.1155003752" placeholder="For example Danaos or AMOS"></label>
      </div>
      <label>About your Fleet/Query<textarea id="f-fleet" name="entry.1048334524" rows="3" required></textarea></label>"""

old_js = r"""  /* ---------------------------------------------------------------- form (preview only) */
  var form = $('#call-form');
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var n = $('#f-name'), m = $('#f-email');
    var okN = n.value.trim().length > 1, okM = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(m.value.trim());
    n.classList.toggle('bad', !okN); m.classList.toggle('bad', !okM);
    if (!okN || !okM) { (okN ? m : n).focus(); return; }
    var TO = 'sales@deepdocksolutions.com';
    var btn = form.querySelector('button[type=submit]'), label = btn.innerHTML;
    var d = {
      name: n.value.trim(), email: m.value.trim(),
      company: form.elements.company.value.trim(), pms: form.elements.system.value.trim(),
      message: form.elements.fleet.value.trim(),
      _subject: 'Website query from ' + n.value.trim(), _template: 'table'
    };
    $('#form-ok').hidden = true; $('#form-err').hidden = true;
    btn.disabled = true; btn.textContent = 'Sending…';
    function fallback() {
      var body = 'Name: ' + d.name + '\nEmail: ' + d.email + '\nCompany: ' + d.company + '\nPMS: ' + d.pms + '\n\n' + d.message;
      $('#form-err').hidden = false;
      location.href = 'mailto:' + TO + '?subject=' + encodeURIComponent(d._subject) + '&body=' + encodeURIComponent(body);
    }
    fetch('https://formsubmit.co/ajax/' + TO, {
      method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(d)
    }).then(function (r) { return r.json().then(function (j) { return r.ok && String(j.success) === 'true'; }); })
      .then(function (ok) { if (ok) { form.reset(); $('#form-ok').hidden = false; } else fallback(); })
      .catch(fallback)
      .then(function () { btn.disabled = false; btn.innerHTML = label; });
  });
  $$('#call-form input').forEach(function (i) { i.addEventListener('input', function () { i.classList.remove('bad'); }); });"""

new_js = r"""  /* ---------------------------------------------------------------- form -> Deepdock Google Form
     textbox id     Google label                entry id
     f-name         Name                        entry.1052419966
     f-email        Work Email                  entry.182647135
     f-company      company name                entry.1154193437
     f-pms          YOUR PMS                    entry.1155003752
     f-fleet        About your Fleet/Query      entry.1048334524
  */
  var GFORM = 'https://docs.google.com/forms/d/e/1FAIpQLSdaziih7eF6nak-rCwyDibJxM1UfnklV--cP1TljhELcANcxA/formResponse';
  var form = $('#call-form');
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var n = $('#f-name'), m = $('#f-email'), c = $('#f-company'), q = $('#f-fleet');
    var okN = n.value.trim().length > 1;
    var okM = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(m.value.trim());
    var okC = c.value.trim().length > 0;
    var okQ = q.value.trim().length > 0;
    n.classList.toggle('bad', !okN);
    m.classList.toggle('bad', !okM);
    c.classList.toggle('bad', !okC);
    q.classList.toggle('bad', !okQ);
    if (!okN || !okM || !okC || !okQ) { (!okN ? n : !okM ? m : !okC ? c : q).focus(); return; }
    var TO = 'sales@deepdocksolutions.com';
    var btn = form.querySelector('button[type=submit]'), label = btn.innerHTML;
    var d = {
      name: n.value.trim(), email: m.value.trim(),
      company: c.value.trim(), pms: $('#f-pms').value.trim(),
      message: q.value.trim()
    };
    $('#form-ok').hidden = true; $('#form-err').hidden = true;
    btn.disabled = true; btn.textContent = 'Sending…';
    var body = new URLSearchParams();
    Array.prototype.forEach.call(form.elements, function (el) {
      if (el.name && el.name.indexOf('entry.') === 0) body.set(el.name, (el.value || '').trim());
    });
    function fallback() {
      var text = 'Name: ' + d.name + '\nEmail: ' + d.email + '\nCompany: ' + d.company + '\nPMS: ' + d.pms + '\n\n' + d.message;
      $('#form-err').hidden = false;
      location.href = 'mailto:' + TO + '?subject=' + encodeURIComponent('Website query from ' + d.name) + '&body=' + encodeURIComponent(text);
    }
    fetch(GFORM, { method: 'POST', mode: 'no-cors', body: body })
      .then(function () { form.reset(); $('#form-ok').hidden = false; })
      .catch(fallback)
      .then(function () { btn.disabled = false; btn.innerHTML = label; });
  });
  $$('#call-form input, #call-form textarea').forEach(function (i) { i.addEventListener('input', function () { i.classList.remove('bad'); }); });"""

if old_form not in text:
    raise SystemExit("form markup not found")
if old_js not in text:
    raise SystemExit("form script not found")

text = text.replace(old_form, new_form, 1).replace(old_js, new_js, 1)
needle = "    </form>"
iframe = '    </form>\n    <iframe name="gform-frame" hidden></iframe>'
if text.count(needle) != 1:
    raise SystemExit("form close count " + str(text.count(needle)))
text = text.replace(needle, iframe, 1)

out = Path("index.html")
out.write_text(text, encoding="utf-8", newline="\n")
Path(".nojekyll").write_text("", encoding="utf-8")
src.unlink()
print("wrote", out, out.stat().st_size)
print("entry count", text.count("entry."))
