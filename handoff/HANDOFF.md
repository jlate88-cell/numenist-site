# Numenist Handoff — Claude Code → Cursor

Written Nov 16, 2026 (EST). Captures the Claude Code cloud session that ran Oct 18 – Nov 16, 2026, so work can continue in Cursor. Cursor's AI: read this file, `CLAUDE.md`, and `.cursor/rules/` before doing anything substantive.

---

## 0. How this carries over

- **Repo:** `jlate88-cell/numenist-site`, branch `claude/docs-review-integration-KIXQK`. Check out that branch and pull.
- **Operating directives:** In Claude Code these were injected by hooks (`.claude/settings.json` + `.claude/*.txt`). Cursor doesn't run those hooks, so they've been ported to `.cursor/rules/*.mdc` with `alwaysApply: true`. Cursor also reads root `CLAUDE.md`.
- **Date discipline:** Claude Code's hook stamped the verified time each turn. In Cursor, `.cursor/rules/date-discipline.mdc` tells the AI to run `date` itself.
- **Session link:** `https://claude.ai/code/session_011cZYA5pAWYmGD4jQzbKtKB` is login-gated, so Cursor's AI can't read it. **This file is the context.**
- **Artifacts** from the session scratchpad are copied to `handoff/artifacts/` (sigil SVG, tracing-board PDF, money-working run-of-show PDF, road-opening `.ics`, and the Python builders).

---

## 1. URGENT — numenist.com is DOWN

**Verified Nov 15, 2026 via `curl -I https://numenist.com`:**

```
HTTP/2 402
server: Vercel
x-vercel-error: DEPLOYMENT_DISABLED
```

- 402 + `DEPLOYMENT_DISABLED` = Vercel disabled the deployment over **billing or a usage limit** ("Payment required"). Not DNS, not code. Source: https://vercel.com/docs/errors/DEPLOYMENT_DISABLED
- `http://numenist.com` → 308 redirect to https, served by Vercel. Domain points at Vercel correctly.
- `www.numenist.com` fails TLS (cert doesn't cover `www`). Separate issue to fix after the site's back up.
- **Discrepancy:** `README.md` says the site deploys via **GitHub Pages** with DNS at Namecheap pointing to GitHub IPs. Live headers say **Vercel**. Either DNS was moved to Vercel and the README is stale, or there's a split. Resolve this when fixing billing.
- **Fix path:** Log into vercel.com → Settings → Billing / Usage → see whether it's a failed payment or an exceeded limit → resolve → request unpause if it stays disabled. **Not done yet.**
- Alternative: move back to GitHub Pages (free, which is what README describes) and point Namecheap A records at GitHub's IPs.

---

## 2. Active ritual calendar (verified moon dates)

| Date (EST) | Event | Numbers | Working |
|---|---|---|---|
| **Tue Nov 24, 2026, ~9:53 AM** | Full Moon (Beaver) | Universal 18/The Moon → 9; Personal Day 9 | **Cleansing bath** (Deiara's instruction) |
| **Tue Dec 8, 2026, 7:52 PM** | New Moon in Sagittarius | Universal 21/The World → 3; Personal Day 12/3 | **Blockbuster + road-opener**, or the 1st–5th days after |

Sources: moongiant.com (Nov 2026, Dec 2026), cafeastrology.com, theskylive.com.

**Rootworker:** Deiara (@Deiaratherootworker on Instagram) is doing Jordan's work free this month. Her sequence: **cleanse on the full moon, then blockbuster/road-open on the new moon or the 1st–5th.** Keep a candle burning for the spirits (white; green for money alongside). Report back to her after the cleanse.

**Cleansing bath method Jordan chose (mix method):**
1. Warm water in a clear plastic tub.
2. Crack and beat in an egg (1–3) + ~1 cup baking soda. Optional handful of sea salt.
3. Pray over it (Psalm 51 or his own words to the Monad).
4. Stand in the shower and pour from the neck **downward**, hands moving down and off. Never up; this is release.
5. Air dry.
6. Let it drain. He's on Atlanta municipal sewer (verified: City of Atlanta DWM, 1,500+ miles of sewer to treatment plants; he lives at Camden Midtown, 265 Ponce de Leon Ave NE). The city system carries it away. Optional: toss one cup outside.
7. Wash hands (raw egg).

Sources: Aaron Leitch egg-cleansing (crown-downward), New World Witchery ("wash up to draw, down to get rid of"), Lucky Mojo uncrossing (Psalm 37/51, don't towel dry), Lipstick Alley forum (egg + baking soda + salt scrub, closest to Deiara's mix). Egg + baking soda together is Deiara's own combination; lineage sources roll the egg whole.

The old Nov 7/9 blockbuster/road-opener dates **passed unused**. Deiara's order replaced them.

---

## 3. J-5 Sigil (finished)

- Files: `handoff/artifacts/j5-sigil-draft.svg`, `J5-Sigil-Tracing-Board.pdf`, `build_sigil_tracingboard.py`.
- Structure: gold binding circle; 12 zodiac outer ring; 7 classical planets inner ring (final version colored by planet); gold gear band; all-seeing eye at apex; **gold flame (left, Jachin/Mercy) + black flame (right, Boaz/Severity)** at either side of a dish, forming an implied triangle with the eye; key as middle pillar.
- Inscription: **SPIRIT OVER SYSTEM · NATURAL LAW OVER ARTIFICIAL LAW**
- Governing principle: force governed by care, eye above the flames. "Well-contained fire, not a forest burned down."
- Provenance note: the sigil lives in the Hermetic frame, not the Hoodoo working core.
- Build the PDF with `/usr/bin/python3` (needs reportlab).

---

## 4. Research verified this session (with sources)

### Gnostic gospel dating
- **Gospel of Thomas:** Wikipedia, verbatim: "Most scholars place the composition during the second century," while "some have traced signs of origins to 60 AD." Early camp: Koester, Patterson (~70–80), DeConick (core ~30–50, expanded to ~120), Davies, Meyer. Late camp: Ehrman, Gathercole (135–200), Perrin (after 175), Evans (175–180). **Do not cite Crossan** (not confirmed on the source page).
- Manuscripts: Greek Oxyrhynchus fragments ~200–250 CE (summary-level, re-verify exact decades); Nag Hammadi Codex II 4th c. (Layton: first half).
- **Gospel of Mary:** 2nd century. King: early 2nd. Tuckett: first half. Pasquier: second half. Schneemelcher: "fairly certainly 2nd century." Rylands papyrus early 3rd c.; Berlin Codex 5th c.
- **NT canon:** Athanasius's Easter letter of 367 first lists the 27 books; Hippo 393; Carthage 397/419.
- Nag Hammadi = 52 texts, 40 previously unknown, found 1945. Theodosius I (380–381) made Nicene Christianity the state religion; other texts were criminalized and destroyed. Counter-view: Tony Burke says much was lost through disuse, not only suppression. There is no reliable count of lost gospels.

### Mary Magdalene / Templar claims (Tim Hogan video)
- **Magdalene = "tower"** (Hebrew *migdal*). Newer scholarship (Joan Taylor, Elizabeth Schrader Polczer) reads it as an **honorific nickname** like Peter = "Rock." There's no Magdala-by-Galilee in the earliest NT manuscripts, and Jerome (412) called her a "tower-ess."
- **Funded the ministry:** Luke 8:1–3 (she and others "provided out of their own resources"). "Very rich financier" is an extrapolation.
- **John the Baptist's independent movement / Mandaeans** revere John and treat Jesus as a disciple who strayed. This is real but contested scholarship.
- **Mary married to John the Baptist with children:** Templar-tradition claim only, with zero documentary basis. Hogan himself framed it as "our Templar records."
- **No surviving text, canonical or Gnostic, says Jesus married Mary or had children.** Gospel of Philip calls her "companion" (*koinonos*, ambiguous; Ehrman says it doesn't mean spouse), and the kiss passage has a lacuna. Bloodline specifics are modern (*Holy Blood, Holy Grail* 1982 → *Da Vinci Code* 2003).
- **"Gospel of Jesus's Wife" fragment = proven forgery.** Karen King conceded; likely forger Walter Fritz (CNN 2020). Never cite it.
- **Unverified, keep out until checked:** Pope Gregory I's 591 conflation of Mary with a prostitute. Pistis Sophia's content.

### Egregore
- From Greek *egrēgoros* "watcher" (Enoch's Watchers). Victor Hugo 1859; popularized by Éliphas Lévi; developed by the Golden Dawn and Theosophy as a group-mind sustained by rites and shared symbolism.
- Jordan's synthesis (Claude's read): Mary Magdalene as a contested archetypal node. **Layer 1** = Sophia/Sacred Feminine (real, operative). **Layer 2** = a historical woman/apostle. **Layer 3** = manufactured overlays (Church "prostitute," esoteric "bloodline bride"), each routing power toward a different authority. Operate on Layer 1; don't feed Layer 3 (provenance discipline, the Jehovah lesson applied).

---

## 5. TikTok threads (Jordan posts as "Mav")

**Thread A — Gnostic/Mary video (search "tim hogan and mary magdalene").** Jim argued "Gnostic gospels written 300 years later / fan fiction," then pivoted to "no gospel says Mary married Jesus." Final reply drafted:

> Nobody said the gospels say it. The video sourced that to Templar records, not scripture, and it was about Mary and John the Baptist, not Jesus, so you're arguing against a claim nobody made. On Jesus and Mary specifically, no surviving public text says they were married, agreed, and the one that seemed to, the "Gospel of Jesus's Wife" fragment, turned out to be a proven forgery, so nobody should cite it. But "no text says it" only means no surviving public text. When Rome consolidated under Theodosius in the 380s the other writings were criminalized and burned, and the Nag Hammadi gospels only survived because someone buried them in the ground until 1945, so you can't treat a curated, half destroyed record as if it were the whole story, and initiatic orders kept their own material out of public circulation by design. What actually survived still shows it: the Gospel of Mary has her receiving the revelation and Peter challenging that a woman got it, and the Gospel of Philip calls her the companion Jesus loved most. The real suppression was never about a marriage, it was about her being written out as an apostle, and that's the part they actually buried.

**Thread B — Jordan's own "PROBATION AGAIN?" video (ACAB).** Toast replied: "There's entire task forces… by your logic can people say ABAB including you?" Mean version drafted:

> You wrote a whole paragraph to prove you can't read. A cop is a job you apply for. Being born black is not. One is a choice, one is a birth, and if you genuinely can't tell those two apart then the problem was never my logic, it's yours. The badge is a signed agreement to enforce every law on the books, including caging people over victimless nonsense that hurts nobody, and "but task forces" doesn't change a single thing about what the job agreed to be. You confused legal with right and then got loud about it, which is the whole point sailing straight over your head.

**Open question:** it's unconfirmed whether Toast's "ABAB" meant race. If not, use the race-neutral version: "a cop is a job you apply for, you're comparing it to things people are born as, that's why your reversal doesn't work."

Jordan's style preferences for comments: **no em dashes, one block (no paragraph breaks) when asked, short, plain enough that nobody misreads it.**

---

## 6. Other session items

- **Clairaudience:** On Nov 16 at work (a bank), with one earbud in, Jordan heard a soft "excuse me" from behind him on the right, right as his protective anger tipped toward vengeance. He replayed the video and it wasn't in it. Open questions: which ear had the earbud? Was anyone behind him? Claude's read: a governor on the fire / interrupt at the ethical hinge. Keep a discernment log.
- **Microsoft "security alert" email (Nov 11):** The sender domain `accountprotection.microsoft.com` is real, but it can be spoofed. Never click the button; go to account.microsoft.com/security directly.
- **Earlier phases (pre-Nov):** money working (Psalms 23/112, Beltane-opened Hoodoo working, see `CLAUDE.md` Active Ritual Context); Numen Brain installer `Setup-NumenBrain.ps1` (Ollama + Open WebUI + Tailscale); reading engine (`reading_compose.py`, `reading-engine-additions/houses_and_lords.py`, `reading_validator.py`).

---

## 7. Open threads / next actions

1. **Fix numenist.com** (Vercel billing/usage), and resolve the GitHub Pages vs. Vercel discrepancy.
2. **Nov 24 full-moon cleanse** → report to Deiara.
3. **Dec 8 new moon** blockbuster + road-opener, with a petition naming specific money/recognition/love blocks in lawful wording (no coercion, harm none).
4. Verify **Gregory I / 591** and **Pistis Sophia** if the Mary debate continues.
5. Fill the four `mailto:hi@numenist.com` service-card links in `index.html` with real URLs (see `README.md`).
6. Fix the `www.numenist.com` TLS cert.

## Working-style rules Jordan has set (non-negotiable)

- **Verify, don't guess.** Web-search factual claims. Label every claim as verified (with source) vs. [MY READ] vs. from memory.
- When he says "look it up," do it. Don't deflect to "ask someone else."
- No sycophancy, no grovel: one acknowledgment when wrong, then the fix.
- Lead with the cosmic read on timing/people questions; close with action.
- Run `date` before any timing claim.
