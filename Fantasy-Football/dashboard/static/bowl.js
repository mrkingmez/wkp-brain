// Bowl card + fantasy status panels. Reads /api/bowl and /api/fantasy on this localhost server only.
(function () {
  const esc = (v) => String(v == null ? "" : v).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const col = { win: "#2e9e44", loss: "#d04040", push: "#b8a000", pending: "", "in progress": "#4a8fd0" };
  async function bowl() {
    const d = await (await fetch("/api/bowl", { cache: "no-store" })).json();
    if (d.error) { document.getElementById("bowl-head").textContent = "No data: " + d.error; return; }
    const r = d.record_ats;
    document.getElementById("bowl-head").innerHTML = `Code name <b>${esc(d.code_name)}</b>. Lock ${esc(d.lock)}. ATS record so far: <b>${r.win}-${r.loss}${r.push ? "-" + r.push : ""}</b> with ${r.pending} pending of ${d.games.length}. ${esc(d.grading_note)} Card file: ${esc(d.card_file)}`;
    document.getElementById("bowl-news").innerHTML = (d.news || []).map((n) => "<li>" + esc(n) + "</li>").join("") + `<li class="note">As of ${esc(d.news_asof)}</li>`;
    const c = d.cfp;
    document.getElementById("bowl-cfp").innerHTML = `<b>CFP sheet</b>: first round ${esc(c.first_round_winners.join(", "))}; quarterfinals ${esc(c.quarterfinal_winners.join(", "))}; semifinals ${esc(c.semifinal_winners.join(", "))}; champion (5 pts) <b>${esc(c.champion)}</b>; Total Points <b>${esc(c.total_points)}</b> (estimate, no market total yet).`;
    document.getElementById("bowl-table").innerHTML = "<thead><tr><th>#</th><th>When</th><th>Game</th><th>Our pick</th><th>Conf</th><th>Market</th><th>Result</th><th>Notes</th></tr></thead><tbody>" +
      d.games.map((g) => `<tr><td>${g.n}</td><td>${esc(g.when)}</td><td>${esc(g.fav)} -${esc(g.spread)} vs ${esc(g.dog)}<div class="note">${esc(g.bowl)}</div></td><td><b>${esc(g.pick_team || "NO PICK")} ${esc(g.pick_line || "")}</b></td><td>${esc(g.conf)}</td><td>${esc(g.market)}</td><td style="color:${col[g.result] || ""}"><b>${esc(g.result)}</b>${g.score ? "<div class='note'>" + esc(g.score) + "</div>" : ""}</td><td class="note">${esc(g.reason)}</td></tr>`).join("") + "</tbody>";
  }
  async function ff() {
    const d = await (await fetch("/api/fantasy", { cache: "no-store" })).json();
    let h = "";
    const i = d.irfl;
    if (i.data === null) h += `<p>IRFL lineup: no data (${esc(i.reason)})</p>`;
    else {
      h += `<h3>IRFL Week 14, Caerellius Lions</h3><div class="note">${esc(i.note)} Built ${esc(i.built)}.${i.sim ? " Sim " + esc(i.sim.mean) + " (10th to 90th: " + esc(i.sim.p10) + " to " + esc(i.sim.p90) + ")." : ""}</div>`;
      h += "<b>Swaps to make:</b><ul>" + i.swaps.map((s) => `<li>Out ${esc(s.out)}, in ${esc(s.in)} (${esc(s.why)})</li>`).join("") + "</ul>";
      h += "<table class='dfsw-pl'><thead><tr><th>Slot</th><th>Player</th><th>Team</th><th>Pts</th><th>Status</th></tr></thead><tbody>" + i.lineup.map((p) => `<tr><td>${esc(p.slot)}</td><td>${esc(p.player)}</td><td>${esc(p.team)}</td><td>${esc(p.pts)}</td><td class="note">${esc(p.status)}</td></tr>`).join("") + "</tbody></table>";
    }
    const p = d.pickem;
    if (p.data === null) h += `<p>Pick'em record: no data (${esc(p.reason)})</p>`;
    else h += "<h3>Pick'em record (ATS)</h3><table class='dfsw-pl'><thead><tr><th>Source</th><th>Correct</th><th>Incorrect</th><th>Ungraded</th><th>Pct</th></tr></thead><tbody>" + p.rows.map((r) => `<tr><td>${esc(r.source)}</td><td>${r.correct}</td><td>${r.incorrect}</td><td>${r.ungraded}</td><td>${r.pct == null ? "no data" : r.pct + "%"}</td></tr>`).join("") + `</tbody></table><div class="note">${esc(p.note)}</div>`;
    const f = d.dfs;
    if (f.data === null) h += `<p>DFS ledger: no data (${esc(f.reason)})</p>`;
    else h += "<h3>DFS learning ledger (old weeks are learning data only)</h3>" + (f.slates.length ? "<table class='dfsw-pl'><thead><tr><th>Week</th><th>Contest</th><th>Entries</th><th>Return</th><th>Winning</th><th>Our best</th></tr></thead><tbody>" + f.slates.map((s) => `<tr><td>${esc(s.week)}</td><td>${esc(s.contest)}</td><td>${esc(s.entries)}</td><td>${esc(s.return)}</td><td>${esc(s.winning)}</td><td>${esc(s.best)}</td></tr>`).join("") + "</tbody></table>" : "no data") + `<div class="note">${esc(f.note)}</div>`;
    document.getElementById("ff-body").innerHTML = h;
  }
  bowl().catch((e) => { document.getElementById("bowl-head").textContent = "No data: " + e; });
  ff().catch((e) => { document.getElementById("ff-body").textContent = "No data: " + e; });
  setInterval(() => bowl().catch(() => {}), 120000);
})();
