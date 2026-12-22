Handoff: check Numen's Anthropic billing and Vercel settings (needs Jordan's own browser)

You are a Claude session on Jordan's own computer, with a browser where he is signed in to Anthropic (claude.ai and platform.claude.com) and Vercel. A cloud session could not do this because it is not signed in to his accounts. This is mostly reading pages and reporting back. Do not spend money, change settings, or show secret values unless Jordan says yes in chat.

BACKGROUND (checked in the site's database on 2026-12-22)
- Numen (numenist.com) is a Next.js site on Vercel: project "quintiform-deploy", repo jlate88-cell/quintiform.
- Every reading calls the Anthropic API with the site's own API key, billed to an Anthropic Console organization. That bill is separate from Jordan's Max subscription unless the Max API credits are linked to that organization.
- The site's last successful Claude call was Dec 10, 2026 (the December membership letter). Nothing that saves a record has used Claude since.
- The monthly letter is due on the 1st and is retried daily until it works. It went out late in Aug (on the 10th), Sep (14th), Nov (6th) and Dec (10th). The reason is not stored anywhere.
- The site has hit Anthropic billing errors before:
  - 2026-06-28: "You have reached your specified API usage limits." That means a monthly spend limit is set.
  - 2026-07-04: "Your credit balance is too low to access the Anthropic API."
- A full main reading costs about $2.69 on the current model (Opus 4.8), so $100 covers about 37 readings.

STEPS (report what you see; change nothing unless a step says Jordan approves it)
1. Balance. Open https://platform.claude.com/spending/billing and report:
   - the organization name shown
   - the current credit balance and any promotional credits
   - whether auto-reload is on, and its amounts
   - the dates and amounts of the last few top-ups or invoices
2. Right organization. In that organization, open the API keys page and note the last 4 characters of each active key, and which workspace each key is in. Then in Vercel (quintiform-deploy -> Settings -> Environment Variables), check whether ANTHROPIC_API_KEY ends in the same 4 characters. Report only those 4 characters. Never copy a full key into chat or a file.
3. Spend limit. Open the Limits page (Settings -> Limits). Report the monthly spend limit and how much has been spent this month.
4. Usage. On the Usage or Cost page, report daily spend from Dec 1 to today and which models it went to.
5. Max plan.
   - Open https://claude.ai -> Settings -> Billing. Report the plan name, and whether API credits are linked (and to which organization).
   - If they are not linked and Jordan agrees, he links the organization from step 1. He clicks it himself.
   - Anthropic's help article sets these rules: only one Console organization can be linked; he must have been on the plan for 7 days; he needs the Owner, Admin or Billing role in that organization; and unused credits expire at the end of each billing cycle.
   - After linking, reopen the Console billing page and confirm the credits appear under "Promotional credits".
6. Data retention. In the Console organization settings, look for a data retention or zero data retention setting and report what it says. If there is none, say so. This matters because Opus 5.6 needs 30-day retention; under zero retention the site would use Opus 5.5 instead.
7. Vercel settings. For Production, report whether each of these is set, and its value:
   ANTHROPIC_MODEL, NUMEN_FOLLOWUP_MODEL, MEMBERSHIP_LETTER_MODEL, TAROT_COMPOSER_MODEL, ANTHROPIC_THINKING_BUDGET, NUMEN_CLAUDE_EFFORT.
   For ANTHROPIC_API_KEY and ADMIN_KEY, report only "set" or "not set".
8. Vercel logs, if they still reach back that far. Search Dec 1-10 for "[letterService] composeMonthlyLetter threw" and report the error message.
9. Vercel -> Domains. Report whether www.numenist.com shows a valid configuration and certificate. It failed a TLS (security certificate) check on Dec 22.

DO NOT
- Make any Claude API call or run a test reading. Jordan's rule is a written yes first.
- Buy credits, change auto-reload, change limits, link credits, or change Vercel settings, unless Jordan says so in chat.
- Paste any full key or secret value anywhere.

ONLY IF JORDAN EXPLICITLY SAYS "deploy it" IN THIS SESSION
The new code is on branch claude/opus-5-6-cost-pass, commit de263f3. It contains:
- model/cost logging
- bug fixes
- a one-setting switch to Opus 5.6

With no settings changed, it sends Claude exactly the same requests as today.

Steps:
- In a local clone of jlate88-cell/quintiform, fetch and check out that branch.
- Run npx tsc --noEmit and npx vitest run. Expect a clean type check and 131 test files / 1,912 tests passing.
- If main has moved past 670fdf8, stop and tell Jordan. Otherwise merge the branch into main and push.
- Then run vercel deploy --prod --yes. A push alone does not deploy production. If the Vercel CLI is not installed or not logged in, stop and tell Jordan.
- Do not set ANTHROPIC_MODEL. The site stays on Opus 4.8 until Jordan approves a paid test.
- After the deploy, load https://numenist.com and confirm the home page renders. Do not run a reading.

REPORT BACK
One line per step, so Jordan can paste it into the cloud session.
