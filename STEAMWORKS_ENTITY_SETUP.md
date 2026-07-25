# Steamworks Setup — Entity + Tax ID Playbook

**For:** Sam (US tax resident, has SSN)
**Researched:** 2026-07-18 — all claims sourced to IRS.gov or official Steamworks docs
**Status:** Ready to execute except state-specific steps (Step 1)

> ⚠️ Not legal or tax advice. I'm not a lawyer or CPA. Steps 1–4 are mechanical and low-risk.
> The items marked **[CPA]** are real decisions with money attached — get a professional on those.

---

## Headline: the ITIN is off the table

You cannot get one. IRS Form W-7 instructions:

> *"Don't complete Form W-7 if you have an SSN or if you're eligible to get an SSN. You're eligible for an SSN if you're a U.S. citizen or if you've been admitted by the United States for permanent residence or U.S. employment."*

An ITIN exists **only** for people who cannot get an SSN, and a W-7 requires an SSA denial letter attached as proof. You have an SSN, so the application would be rejected. Every hour spent on this is wasted.

**What Steam actually needs from you:** a completed W-9 with a valid TIN. That's it.

---

## The sequence

Order matters. The IRS explicitly says: *"If you are forming a legal entity (LLC, partnership, corporation...), form your entity through your state before you apply for an EIN. If you don't form your entity with your state first, your EIN application may be delayed."*

### Step 1 — Form the LLC in your home state ⬅ **needs your state**

**Form in the state you actually operate from.** Not Wyoming, not Delaware.

The Wyoming/Delaware advice you'll see everywhere is aimed at VC-backed startups. If you form out of state while operating from home, you must register as a *foreign LLC* in your home state anyway — roughly **$300–800/year extra**, plus a second annual report, plus a second registered agent, for zero benefit. Delaware only makes sense if you're raising venture money and need a clean cap table.

What you need for this step:

- [ ] Name check against your state's business registry
- [ ] Articles of Organization filed with the Secretary of State
- [ ] Registered agent (can be you, at a non-PO-Box address in state)
- [ ] Operating Agreement — not filed, but write one anyway; it's what actually protects the liability shield
- [ ] State filing fee — **varies $50–$500 by state**

> **Tell me your state and I'll fill in:** exact fee, annual report cadence and cost, franchise tax if any,
> publication requirement (NY and a couple of others have one that catches people out), and the direct filing URL.

### Step 2 — Get the EIN (free, same day)

Go direct to **IRS.gov**. Do not pay a service — third parties charge $200–300 to file a free form.

- **Cost:** $0
- **Time:** ~15 minutes, EIN issued immediately at the end of the session
- **Hours:** Mon–Fri, 7am–10pm Eastern (the system is genuinely offline outside these hours)
- **Limit:** one EIN per responsible party per day — applies across online, phone, fax, and mail

### Step 3 — Steamworks onboarding as the LLC

Steam's docs are strict about the name:

> *"The name you enter must be the legal entity that owns or has rights to publish the game, and is the legal entity that will be signing the Steam Distribution Agreement. Do not enter a 'Doing Business As' (d/b/a) or 'friendly name'."*

So: **Company Name = your full registered LLC name**, exactly as it appears on the Articles of Organization. Your product/studio branding goes on the store page, not here.

This is why we're doing entity-first. Onboarding as yourself and incorporating later means an app transfer between Steamworks accounts — a documented process, but avoidable paperwork.

### Step 4 — The tax interview

⚠️ **This is the step almost everyone gets wrong.** Read it twice.

A single-member LLC is a **disregarded entity** by default. The IRS W-9 instructions say:

> *"Do not enter the employer identification number (EIN) of a disregarded entity. Instead, enter the owner's SSN or EIN."*

So on the W-9 inside Steam's tax interview:

| Field | What goes in it |
|---|---|
| Line 1 (Name) | **Your legal name** — the owner, not the LLC |
| Line 2 (Business name / disregarded entity name) | The LLC name |
| Part I (TIN) | **Your SSN, or your personal/sole-proprietor EIN** — *not* the LLC's EIN |
| Signature | Signed by the person on Line 1 (you) |

Yes, this reads as contradictory next to Step 3. It isn't — Steam's *Company Name* field identifies the contracting entity, while the W-9 identifies the **taxpayer**, and for a disregarded LLC those are legitimately different. Getting this wrong triggers a TIN mismatch with the IRS and backup withholding.

**This changes if you elect S-corp or C-corp taxation** — the LLC stops being disregarded and then the LLC's own name and EIN go on the W-9. See **[CPA] #2**.

### Step 5 — Steam Direct fee

**$100 per game.** Non-refundable, but recouped in the payment after that title clears **$1,000 adjusted gross revenue**. It shows as a separate line item in the monthly report.

---

## [CPA] Decisions worth paying someone for

**[CPA] #1 — Which TIN on the W-9.**
If you'd rather not hand Valve your SSN, the alternative is a personal *sole-proprietor* EIN in your own name (distinct from the LLC's EIN). This is legitimate and common, but confirm the pairing before filing — and remember the one-EIN-per-day limit if you need both.

**[CPA] #2 — S-corp election.**
Once the business is reliably profitable, an S-corp election can cut self-employment tax meaningfully. It also adds payroll, a reasonable-salary requirement, and a separate return. Wrong below a certain profit level, clearly right above it. A CPA can tell you where your line is — and it rewrites Step 4 when you make the switch.

**[CPA] #3 — One entity or several.**
You've got games, videos, music, and websites planned. One LLC with DBAs per product line is the cheap default and almost certainly right for now. Separate entities only start to make sense when one line carries real liability the others shouldn't be exposed to, or when a partner takes equity in one product but not the rest.

**[CPA] #4 — Partners.**
The moment anyone else takes a revenue share, the Operating Agreement stops being a formality. A multi-member LLC also files a **1065 partnership return** instead of flowing onto your personal return, and it is no longer a disregarded entity — which again rewrites Step 4.

---

## Sources

- [IRS — Instructions for Form W-7 (ITIN eligibility)](https://www.irs.gov/instructions/iw7)
- [IRS — Individual Taxpayer Identification Number (ITIN)](https://www.irs.gov/tin/itin/individual-taxpayer-identification-number-itin)
- [IRS — Get an Employer Identification Number](https://www.irs.gov/businesses/small-businesses-self-employed/get-an-employer-identification-number)
- [IRS — Instructions for the Requester of Form W-9](https://www.irs.gov/instructions/iw9)
- [IRS — Single Member Limited Liability Companies](https://www.irs.gov/businesses/small-businesses-self-employed/single-member-limited-liability-companies)
- [IRS — Instructions for Form SS-4](https://www.irs.gov/instructions/iss4)
- [Steamworks — Onboarding](https://partner.steamgames.com/doc/gettingstarted/onboarding)
- [Steamworks — Taxes FAQ](https://partner.steamgames.com/doc/finance/taxfaq)
- [Steamworks — Steam Direct Fee](https://partner.steamgames.com/doc/gettingstarted/appfee)
- [Steamworks — Transferring Applications](https://partner.steamgames.com/doc/gettingstarted/managing_apps/transfer)
