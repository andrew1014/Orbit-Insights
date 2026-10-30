# -*- coding: utf-8 -*-
"""Build the 2026-10-30 Orbit Insights post from the 2026-10-23 template.

Keeps the site's existing head/CSS and footer verbatim (so nothing drifts), and swaps in
new front matter, title, article body and poll.
"""
import re

REPO = r"E:\APEX\orbit-insights"
TPL = REPO + r"\_posts\2026-10-23-cartoon-dog-martian-moon.html"
OUT = REPO + r"\_posts\2026-10-30-nasa-irosa-space-station-retirement.html"

TITLE = "NASA Bolted New Solar Panels to a Station It's Already Planning to Retire"
DATE_HUMAN = "October 30, 2026"
CATEGORY_LABEL = "Infrastructure in Orbit"
PERMALINK = "/2026/10/30/nasa-irosa-space-station-retirement/"
SLUG_TITLE = "NASA Bolted New Solar Panels to a Station It's Already Planning to Retire - Orbit Insights"

FEATURE = """
      <p style="font-size: 1.1rem; font-style: italic; color: var(--text-muted); margin-bottom: 2rem;">
        Seven hours and eleven minutes. Two astronauts. The seventh of eight solar panels. All of it
        to keep a space station running long enough to be retired on schedule.
      </p>
"""

BODY = """
      <h2>The short version</h2>

      <div class="flight-card">
        <ul>
          <li><strong>What happened:</strong> NASA's <strong>Anil Menon</strong> and the Canadian Space Agency's
            <strong>Joshua Kutryk</strong> spent <strong>7 hours 11 minutes</strong> outside the International Space
            Station on <strong>October 29, 2026</strong>, installing and unfurling the seventh of eight new
            roll-out solar arrays.</li>
          <li><strong>The hardware:</strong> Each <strong>iROSA</strong> panel is about <strong>60 feet long</strong>,
            weighs roughly <strong>750 pounds</strong> folded, and adds <strong>8 kilowatts</strong> of generating
            capacity.</li>
          <li><strong>The payoff:</strong> All eight arrays take the station from <strong>160 kilowatts</strong> of
            available power to about <strong>215</strong> &mdash; a gain of roughly <strong>30 percent</strong>.</li>
          <li><strong>What's left:</strong> One more spacewalk on <strong>November 5</strong> for the eighth and
            final array, at the far starboard end of the truss, out past the reach of the robotic arm.</li>
          <li><strong>The catch:</strong> NASA describes the goal as powering the outpost
            <strong>&ldquo;through its retirement in 2030.&rdquo;</strong></li>
        </ul>
      </div>

      <p>That last line is the whole story, and almost every write-up skips it.</p>

      <p>Nobody is upgrading the station because it has a bright future. It's being upgraded so it
        doesn't fail before we're finished with it.</p>

      <h2>Here's the part that got me</h2>

      <p>The two arrays that arrived on the October 13 cargo run weren't sent up to make the station
        better. They were sent up to make sure it lasts. There's a difference, and the difference is
        the entire argument about what space work actually is.</p>

      <div class="highlight-box">
        <p>We spent decades treating space as a place you go. The station is proof that it's a place
          you <em>keep</em> &mdash; and keeping is harder, slower, and almost entirely unwatched.</p>
      </div>

      <p>Kutryk radioed something lovely as the airlock opened: <em>&ldquo;Night is dark and full of
        wonders.&rdquo;</em> Then he and Menon went to work on a power system for seven hours.</p>

      <h2>The detail that explains everything</h2>

      <p>Here's the bit that should be in every story about this spacewalk and isn't.</p>

      <p>The new array's power cables can only be connected while the station is in Earth's shadow,
        when none of the solar panels are generating electricity. Not for drama. For safety. You
        cannot bolt a live solar array into a live power grid, so the schedule is set by an eclipse.</p>

      <p>Menon and Kutryk got an orbital night pass earlier than planned, mated three of the four main
        connectors before the station swung back into sunlight, unfurled the array without motors
        &mdash; it's held rolled by carbon-fibre composite booms that just release stored energy &mdash;
        and made the fourth connection on the next dark pass.</p>

      <figure>
        <img src="/assets/images/2026-10-30/iss074e0404371.jpg"
             alt="Two NASA astronauts in white spacesuits working at the International Space Station's truss during a spacewalk, with a roll-out solar array visible at the right edge of the frame.">
        <figcaption>NASA astronauts Jessica Meir and Chris Williams, Expedition 74 flight engineers,
          outside the station on March 18, 2026, completing the modification kit that October's
          spacewalk would later bolt the array onto. <em>Credit: NASA (public domain)</em></figcaption>
      </figure>

      <p>Look at that date. The bracket Menon and Kutryk used in October was installed in
        <strong>March</strong>. Seven months of a job that only makes sense if you accept the work is
        long, unglamorous, and planned years out.</p>

      <h2>Nothing here is new. That's the point.</h2>

      <p>Space shuttles delivered the station's eight original solar wings between <strong>2000 and
        2009</strong>. They were designed for a <strong>15-year life</strong>. Some of them are still
        producing power in their twenty-sixth year.</p>

      <p>NASA didn't replace them. Replacing would mean dismantling the station's main power
        architecture. Instead, engineers mounted the smaller roll-out arrays <em>in front of</em> the
        old wings, deliberately shading part of them, letting the exposed sections keep contributing.</p>

      <p>That is not clean-sheet design. It's retrofit culture &mdash; and retrofit is a specific
        mindset. It says the machine you already have is worth more than the machine you could
        design, and your job is to keep it honest.</p>

      <figure>
        <img src="/assets/images/2026-10-30/iss074e0403068.jpg"
             alt="A view along the International Space Station's main truss with two of its roll-out solar arrays filling the top and bottom of the frame, Earth visible to the right.">
        <figcaption>A view down a pair of the station's roll-out solar arrays, photographed during the
          March 18, 2026 spacewalk that prepared the 2A power channel. <em>Credit: NASA (public
          domain)</em></figcaption>
      </figure>

      <h2>The subculture nobody posts about</h2>

      <p>We celebrate launches. Nobody livestreams a retrofit.</p>

      <p>But the maintainer mindset is alive in plenty of places the space industry doesn't look:
        right-to-repair advocates fighting for service manuals, retrofitters keeping forty-year-old
        machines in daily service, the people who run old infrastructure because new infrastructure
        isn't the answer to every problem. Space has been quietly running on that same ethos for
        decades.</p>

      <p>October's spacewalk was the <strong>285th</strong> devoted to station assembly, maintenance
        and upgrades. Cumulative spacewalk time outside the station since assembly began in 1998 now
        stands at <strong>75 days, 7 hours and 14 minutes</strong>. Not one of those hours was a
        launch.</p>

      <details>
        <summary>The first roll-out array fought back</summary>
        <p>The first iROSA unrolled in June 2021 and it did not go smoothly. A spacesuit glitch and an
          array that wouldn't unfold cleanly forced Shane Kimbrough and Thomas Pesquet to finish the
          job on a second spacewalk. NASA spent the next two years refining the procedure. By 2023 six
          arrays were up, and that summer the agency ordered two more &mdash; the seventh and eighth.
          The reason this week's spacewalk finished an hour ahead of schedule is that somebody else
          had a worse day in 2021.</p>
      </details>

      <details>
        <summary>Why November 5 is the tricky one, and what "the leapfrog" means</summary>
        <p>The final array goes at the far starboard end of the truss, beyond where Canadarm2 can
          reach. Menon will ride the arm as far out as it goes, then he and Kutryk will pass the array
          between foot restraints to cover the last stretch &mdash; a maneuver the team, in the words
          of flight director Garrett Hehn, &ldquo;lovingly&rdquo; calls the leapfrog. A 750-pound solar
          array, handed from one person to another, in vacuum, at 17,500 miles per hour.</p>
      </details>

      <h2>Why this matters to you</h2>

      <p>Every argument that space is a waste of money assumes space is about the going. It isn't.
        The going is the cheap part, and it's the part with the cameras on it.</p>

      <p>The staying is what costs &mdash; the eclipses you plan around, the connectors you mate in
        darkness, the bracket you install in March for the array that arrives in October. That's also
        what makes everything else possible. The station has hosted continuous human presence for a
        quarter of a century on hardware that was built to last fifteen years, held together by
        people willing to do the unphotogenic work.</p>

      <p>When it retires in 2030, the last thing anyone will remember is that we kept it powered right
        up to the end. Which is, honestly, the most respectable thing you can say about a machine.</p>
"""

POLL_HTML = """
      <div class="poll" style="margin: 2.5rem 0; padding: 1.25rem; border: 1px solid var(--border); border-radius: 12px; background: var(--card-bg);">
        <p style="font-weight: 600; margin-bottom: 0.5rem;">Where would you put the next dollar?</p>
        <p id="pollNote" style="font-size: 0.9rem; color: var(--text-muted); margin-bottom: 1rem;">
          NASA has to spend somewhere. This one's genuinely unresolved.</p>
        <div id="pollOpts" style="display: flex; flex-direction: column; gap: 0.5rem;"></div>
        <div id="pollResults" hidden style="margin-top: 1rem;"></div>
      </div>
"""

SIGNOFF = """
      <h2>What I'd like to know</h2>

      <p>The station's original panels were spec'd for fifteen years and have run for twenty-five. No
        other machine humans built has ever been maintained this hard, this far from help. If you had
        to choose between funding the upkeep of what we've already put up there and funding the next
        thing to go up, which would you pick?</p>

      <p>Reply and tell me. I read every one.</p>

      <p style="margin-top: 2rem;">&mdash; Marcus</p>
"""

POLL_JS = """
<script>
(function () {
  var NS = "orbitinsights-2026-10-30";
  var BASE = "https://abacus.jasoncameron.dev";
  var OPTS = [
    ["keep", "Keep the station flying past 2030 — maintain what we have"],
    ["moon", "Put all of it into Artemis and the Moon"],
    ["both", "Both — maintaining and advancing were never either/or"],
    ["retire", "Retire it on schedule and don't spend another dollar on it"]
  ];
  var box = document.getElementById("pollOpts");
  var res = document.getElementById("pollResults");
  var note = document.getElementById("pollNote");
  var voted = null;
  try { voted = localStorage.getItem("oi_poll_" + NS); } catch (e) {}

  function render(opts) {
    var total = opts.reduce(function (a, o) { return a + o.n; }, 0) || 1;
    var html = "";
    opts.forEach(function (o) {
      var pct = Math.round(100 * o.n / total);
      html += '<div class="poll-row"><div>' + o.label +
        ' — <strong>' + pct + '%</strong>' +
        (voted === o.key ? ' <span class="poll-mine">(your pick)</span>' : '') +
        '</div><div class="poll-bar"><div class="poll-fill" style="width:' + pct + '%"></div></div></div>';
    });
    html += '<div class="poll-note">' + total + ' vote' + (total === 1 ? '' : 's') + ' so far.</div>';
    res.innerHTML = html;
    res.hidden = false;
  }

  function load() {
    Promise.all(OPTS.map(function (o) {
      return fetch(BASE + "/get/" + NS + "/" + o[0])
        .then(function (r) { return r.json(); })
        .then(function (d) { return { key: o[0], label: o[1], n: (d.value || 0) }; })
        .catch(function () { return { key: o[0], label: o[1], n: 0 }; });
    })).then(render).catch(function () {
      note.textContent = "Poll is unreachable right now — reply to this email with your pick and I'll count it.";
    });
  }

  function vote(key) {
    fetch(BASE + "/hit/" + NS + "/" + key).catch(function () {});
    voted = key;
    try { localStorage.setItem("oi_poll_" + NS, key); } catch (e) {}
    box.innerHTML = "";
    load();
  }

  OPTS.forEach(function (o) {
    var b = document.createElement("button");
    b.className = "poll-btn";
    b.textContent = o[1];
    b.onclick = function () { vote(o[0]); };
    box.appendChild(b);
  });

  if (voted) { box.innerHTML = '<div class="poll-note">You already voted — here\\'s where it stands.</div>'; }
  load();
})();
</script>
"""

CONTAINER = f"""<div class="container">
    <a href="/" class="back-link">← Back to Orbit Insights</a>

    <header>
      <h1>{TITLE}</h1>
      <div class="meta">
        <span>📅 {DATE_HUMAN}</span>
        <span>📂 {CATEGORY_LABEL}</span>
      </div>
    </header>

    <div class="content">{FEATURE}{BODY}
{POLL_HTML}{SIGNOFF}
{POLL_JS}
</div>

    <footer>
      <p style="margin-bottom: 1rem;"><strong>💡 Want to see the patterns before they become obvious?</strong> <a href="/subscribe" style="color: var(--accent);">Join our newsletter →</a> I track the edges where space technology becomes infrastructure, where the money actually goes, and which missions the headlines walk straight past. Every Friday, insights that mainstream tech news completely misses.</p>
      <p style="margin-top: 1rem; font-size: 0.9rem; color: var(--text-muted);">&copy; 2026 Orbit Insights. Exploring the cosmos, one insight at a time.</p>
    </footer>
  </div>
</body>
</html>"""


def main():
    tpl = open(TPL, encoding="utf-8").read()
    cut = tpl.find('<div class="container">')
    head = tpl[:cut]

    # swap front matter
    fm_end = head.find("---", 3)
    new_fm = (
        "---\n"
        f"title: {TITLE}\n"
        "date: 2026-10-30\n"
        "categories: space-tech, human-exploration\n"
        "layout: null\n"
        f"permalink: {PERMALINK}\n"
        "---\n"
    )
    head = new_fm + head[fm_end + 3:].lstrip("\n")

    # swap <title>
    head = re.sub(r"<title>.*?</title>", f"<title>{SLUG_TITLE}</title>", head, flags=re.S)

    out = head + CONTAINER
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(out)
    print("wrote", OUT, len(out), "bytes")


if __name__ == "__main__":
    main()
