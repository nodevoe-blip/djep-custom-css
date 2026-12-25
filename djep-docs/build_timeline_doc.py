"""Builds the DJEP document template "Timeline - Prestige" (HTML with merge tags)."""

ROWS = 50

def rows(prefix):
    out = []
    for i in range(1, ROWS + 1):
        out.append(
            f'<tr class="pt-row" data-e="<{prefix}_line_{i}_time><{prefix}_line_{i}_activity>" data-a="<{prefix}_line_{i}_activity>"><td class="pt-time"><{prefix}_line_{i}_time></td>'
            f'<td class="pt-act"><{prefix}_line_{i}_activity></td>\n'
            f'<td class="pt-notes"><{prefix}_line_{i}_comments></td></tr>'
        )
    return "\n".join(out)

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@1,400;1,500&display=swap');
@page { size: letter; margin: .55in .6in; }
.pt { font-family: Verdana, Geneva, sans-serif; color: #292929; font-size: 9.5pt; line-height: 1.45; max-width: 7.4in; margin: 0 auto; }
.pt * { box-sizing: border-box; }
.pt-brand { font-size: 7.5pt; letter-spacing: .32em; color: #777; text-transform: uppercase; }
.pt-title { font-family: 'Playfair Display', Georgia, 'Times New Roman', serif; font-style: italic; font-weight: 400; font-size: 26pt; line-height: 1.1; margin: 6px 0 2px; color: #292929; }
.pt-sub { font-size: 9pt; color: #555; letter-spacing: .04em; }
.pt-rule { border: 0; border-top: 1.5pt solid #292929; margin: 12px 0 0; }
.pt-facts { width: 100%; border-collapse: collapse; margin: 0 0 4px; }
.pt-facts td { width: 25%; vertical-align: top; padding: 10px 10px 10px 0; border-bottom: 1px solid #ddd; }
.pt-label { display: block; font-size: 6.8pt; letter-spacing: .22em; text-transform: uppercase; color: #888; margin-bottom: 3px; }
.pt-val { font-size: 9pt; color: #292929; }
.pt-team { font-size: 8.5pt; color: #444; padding: 8px 0 2px; }
.pt-team .pt-label { display: inline; margin-right: 6px; }
.pt-h { font-size: 7.5pt; letter-spacing: .28em; text-transform: uppercase; color: #292929; font-weight: bold; margin: 18px 0 0; padding-bottom: 6px; border-bottom: 1.5pt solid #292929; }
.pt-tl { width: 100%; border-collapse: collapse; table-layout: fixed; }
.pt-tl col.c1 { width: 1.0in; } .pt-tl col.c2 { width: 2.05in; }
.pt-tl td { vertical-align: top; padding: 7px 8px 7px 0; border-bottom: 1px solid #e2e2e2; }
.pt-time { font-weight: bold; white-space: nowrap; color: #292929; font-size: 9pt; }
.pt-act { font-weight: bold; color: #292929; font-size: 9.5pt; }
.pt-notes { color: #555; font-size: 8.8pt; white-space: pre-line; }
.pt-row { page-break-inside: avoid; break-inside: avoid; }
/* empty slots disappear */
.pt-row[data-e=""], .pt-section[data-e=""] { display: none; }
/* key moments: matched from the activity text */
:is(.pt-row[data-a*="ceremony" i], .pt-row[data-a*="processional" i], .pt-row[data-a*="recessional" i], .pt-row[data-a*="grand entrance" i], .pt-row[data-a*="introduction" i], .pt-row[data-a*="first dance" i], .pt-row[data-a*="toast" i], .pt-row[data-a*="speech" i], .pt-row[data-a*="blessing" i], .pt-row[data-a*="cake" i], .pt-row[data-a*="father" i], .pt-row[data-a*="mother" i], .pt-row[data-a*="parent" i], .pt-row[data-a*="anniversary" i], .pt-row[data-a*="bouquet" i], .pt-row[data-a*="garter" i], .pt-row[data-a*="sparkler" i], .pt-row[data-a*="send off" i], .pt-row[data-a*="send-off" i], .pt-row[data-a*="exit" i], .pt-row[data-a*="last dance" i], .pt-row[data-a*="last song" i], .pt-row[data-a*="first look" i]) td { background: #f4f2ee; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
:is(.pt-row[data-a*="ceremony" i], .pt-row[data-a*="processional" i], .pt-row[data-a*="recessional" i], .pt-row[data-a*="grand entrance" i], .pt-row[data-a*="introduction" i], .pt-row[data-a*="first dance" i], .pt-row[data-a*="toast" i], .pt-row[data-a*="speech" i], .pt-row[data-a*="blessing" i], .pt-row[data-a*="cake" i], .pt-row[data-a*="father" i], .pt-row[data-a*="mother" i], .pt-row[data-a*="parent" i], .pt-row[data-a*="anniversary" i], .pt-row[data-a*="bouquet" i], .pt-row[data-a*="garter" i], .pt-row[data-a*="sparkler" i], .pt-row[data-a*="send off" i], .pt-row[data-a*="send-off" i], .pt-row[data-a*="exit" i], .pt-row[data-a*="last dance" i], .pt-row[data-a*="last song" i], .pt-row[data-a*="first look" i]) .pt-time { border-left: 3pt solid #292929; padding-left: 7px; }
:is(.pt-row[data-a*="ceremony" i], .pt-row[data-a*="processional" i], .pt-row[data-a*="recessional" i], .pt-row[data-a*="grand entrance" i], .pt-row[data-a*="introduction" i], .pt-row[data-a*="first dance" i], .pt-row[data-a*="toast" i], .pt-row[data-a*="speech" i], .pt-row[data-a*="blessing" i], .pt-row[data-a*="cake" i], .pt-row[data-a*="father" i], .pt-row[data-a*="mother" i], .pt-row[data-a*="parent" i], .pt-row[data-a*="anniversary" i], .pt-row[data-a*="bouquet" i], .pt-row[data-a*="garter" i], .pt-row[data-a*="sparkler" i], .pt-row[data-a*="send off" i], .pt-row[data-a*="send-off" i], .pt-row[data-a*="exit" i], .pt-row[data-a*="last dance" i], .pt-row[data-a*="last song" i], .pt-row[data-a*="first look" i]) .pt-act { text-transform: uppercase; letter-spacing: .06em; font-size: 9pt; }
.pt-tl td.pt-time { padding-left: 10px; }
.pt-foot { margin-top: 16px; padding-top: 8px; border-top: 1px solid #ddd; font-size: 7.5pt; color: #888; letter-spacing: .06em; }
.pt-foot span { float: right; }
</style>
"""

SCRIPT = """
<script>
(function () {
  var KEY = /(ceremony|processional|recessional|grand entrance|introduction|first dance|toast|speech|blessing|cake|father|mother|parent dance|anniversary dance|bouquet|garter|sparkler|send[- ]?off|exit|last dance|last song|first look|reveal)/i;
  var rows = document.querySelectorAll('.pt-row');
  for (var i = 0; i < rows.length; i++) {
    var t = rows[i].querySelector('.pt-time'), a = rows[i].querySelector('.pt-act'), n = rows[i].querySelector('.pt-notes');
    var txt = (a.textContent + t.textContent + n.textContent).replace(/\\s|\\u00a0/g, '');
    if (!txt) { rows[i].style.display = 'none'; continue; }
    if (KEY.test(a.textContent)) rows[i].className += ' pt-key';
  }
  var secs = document.querySelectorAll('.pt-section');
  for (var j = 0; j < secs.length; j++) {
    var vis = 0, r = secs[j].querySelectorAll('.pt-row');
    for (var k = 0; k < r.length; k++) if (r[k].style.display !== 'none') vis++;
    if (!vis) secs[j].style.display = 'none';
  }
})();
</script>
"""

def section(title, prefix):
    return f"""<div class="pt-section" data-e="<{prefix}_line_1_activity>">
<div class="pt-h">{title}</div>
<table class="pt-tl"><colgroup><col class="c1"><col class="c2"><col></colgroup><tbody>
{rows(prefix)}
</tbody></table>
</div>"""

HTML = CSS + f"""
<div class="pt">
<div class="pt-brand">Prestige Weddings &amp; Events</div>
<div class="pt-title"><event_name></div>
<div class="pt-sub"><event_date_long></div>
<hr class="pt-rule">
<table class="pt-facts"><tr>
<td><span class="pt-label">Venue</span><span class="pt-val"><event_location_name><br><event_location_city>, <event_location_state></span></td>
<td><span class="pt-label">Couple</span><span class="pt-val"><first_name> <last_name><br><custom_client_field1> <custom_client_field2></span></td>
<td><span class="pt-label">Event Hours</span><span class="pt-val"><start_time> - <end_time><br>Setup <setup_time></span></td>
<td><span class="pt-label">Guests</span><span class="pt-val"><guest_count></span></td>
</tr></table>
<div class="pt-team"><span class="pt-label">Your Prestige Team</span><employee_names_and_roles_list_comma_separated></div>
{section('Timeline', 'timeline')}
{section('Second Timeline', 'timeline2')}
<div class="pt-foot">Prestige Weddings &amp; Events &middot; prestigeweddings.com &middot; 248.823.6190<span>Event <event_id></span></div>
</div>
"""

open('/home/claude/tlprint/timeline_doc.html', 'w').write(HTML)
print(len(HTML), max(len(l) for l in HTML.splitlines()))
