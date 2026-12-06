# 04 — Sales Enablement & Battlecard
## D365-BC-Arabic-Localization | AZTECHJO

| Field | Value |
|-------|--------|
| **Document Code** | `04_SE` |
| **Audience** | Sales, Account Managers, Pre-Sales |
| **Languages** | العربية + English |
| **Product version** | 1.0.7.0 |

---

## 1. Elevator Pitch

### 30 seconds (EN)
> “We give your Business Central corrugation plant **Arabic screens without waiting for Microsoft’s language pack**. One standalone extension overlays Arabic captions on Base, System, Corrugated, Plant, and MSP — install, set language to UK English, and operators work in Arabic the same day.”

### 30 ثانية (AR)
> «نوفّر لمصنع الكرتون على Business Central **واجهة عربية دون انتظار حزمة مايكروسوفت**. امتداد مستقل يضع التسميات العربية على النظام الأساسي وتطبيقات الكرتون والصيانة — تثبيت، لغة المملكة المتحدة، ويبدأ التشغيل بالعربية.»

### 2-minute value summary
1. **Problem:** English-only Samadhan/MSP/QC screens slow adoption.  
2. **Solution:** Translation PTE with factory glossary (PDI, COA, Swatch, التسوية).  
3. **Differentiator:** Standalone (no Banking/E-Invoice deps); one pack avoids caption conflicts.  
4. **Proof:** Large XLF coverage (Base ~134k units, Corrugated ~28k).  
5. **Ask:** Pilot on Sandbox → Production upload checklist.

![Demo start](./images/04_SE_img_01_demo_start.png)

> 📸 **[SNAGIT CAPTURE INSTRUCTION]**
> - **Save File As:** `./images/04_SE_img_01_demo_start.png`
> - **Screen / Menu:** Customer Role Center / Quality Department after localization
> - **Action / Callout:** Circle 3 Arabic menu labels used in the demo script below

---

## 2. Lead Qualification & Buyer Personas

### Ideal Customer Profile (ICP)
- D365 BC **SaaS 28.x**  
- Corrugation / packaging plant (Jordan / MENA Arabic operators)  
- Uses **Corrugated Samadhan** and/or Plant / MSP  
- Pain: training cost, English UI resistance, audit clarity

### Personas

| Persona | Care-abouts | Win theme |
|---------|-------------|-----------|
| **Plant GM / Owner** | Productivity, fewer errors | Arabic ops without new ERP |
| **Quality Manager** | Clear QC vocabulary | Lot / Floor / COA / Checklist clarity |
| **IT / BC Admin** | Safe deploy, upgrades | Standalone PTE, versioned XLFs |
| **CFO** | Cost vs second system | Caption pack ≪ custom Arabic project |

### Qualification questions
1. Are you on BC SaaS 28?  
2. Which Samadhan/MSP apps are live?  
3. Is UI language stuck on English UK already?  
4. Do you have a competing translation extension installed?  
5. Who owns glossary sign-off (Quality vs IT)?

---

## 3. Objection Handling

| Objection | Counter |
|-----------|---------|
| “Microsoft should ship Arabic.” | True long-term; plants need Arabic **now**. We bridge the gap with a supported PTE pattern. |
| “Just hire bilingual staff.” | Costly and fragile; glossary errors still happen (we’ve seen Lot/Rcd mistranslations). |
| “Will it break posting?” | **No** — captions only; no posting code in the pack. |
| “We already translated Excel screenshots.” | Unmaintainable across 100k+ strings; our Base+Corrugated XLFs scale. |
| “Two language packs are fine.” | Duplicate packs caused **old Swatch text** to stick. We enforce **one** pack. |
| “Why en-GB not Arabic language?” | Platform strategy: Arabic text hosted on en-GB culture so settings stick on SaaS. |
| “Price of full AL redevelopment?” | This is **not** a rewrite — fraction of cost/time. |

---

## 4. Live Demo Script (Click-Path)

**Prep:** Sandbox with Corrugated + localization **1.0.7.0**; Language = English (United Kingdom).

| Step | Click path | Say this |
|------|------------|----------|
| 1 | Extension Management | “Here’s the single localization app — AZTECHJO.” |
| 2 | My Settings → Language | “Users stay on UK English; Arabic appears in captions.” |
| 3 | Quality Department | “Factory QC menus in Arabic.” |
| 4 | Pending Approval PDI List | “PDI stays as (PDI) per glossary rule: قائمة (PDI) بانتظار الموافقة.” |
| 5 | Product Design Swatch actions | “Swatch = عينة اللون — Approve/Reject QA/Customer/Production.” |
| 6 | Apply Entries (AR) | “Settlement: التسوية و المطابقة — not misleading ‘تطبيق’.” |
| 7 | Optional Plant page | “Same pack covers maintenance captions.” |

**Demo don’ts**
- Don’t switch My Settings to Arabic (Jordan).  
- Don’t show an old Corrugated-only translation PTE.  
- Don’t promise 100% untranslated edge tooltips (Base still has residual English in places).

---

## 5. Pricing & Licensing Framework

> 💡 **NOTE**  
> Commercial numbers are a **framework** — replace with AZTECHJO price list.

| Component | Model ideas |
|-----------|-------------|
| **License** | Per-tenant PTE annual subscription **or** one-time + yearly glossary maintenance |
| **Scope tiers** | (A) Corrugated-only XLFs (B) Corrugated+Plant+MSP (C) Full Base+System+ISV |
| **Services** | Glossary workshop, UAT support, quarterly XLF refresh |
| **Not included** | Rewriting Samadhan AL, new BC features, AppSource listing (unless sold separately) |

### Competitive positioning
- vs **manual translation agencies:** we ship installable BC artifacts.  
- vs **full custom Arabic app:** we don’t fork ERP logic.  
- vs **waiting for Microsoft:** immediate operational Arabic.

---

## 6. Battlecard — One Pager

**Product:** D365-BC-Arabic-Localization  
**Publisher:** AZTECHJO | **Ver:** 1.0.7.0 | **Type:** Translation PTE  
**Install:** Upload `.app` → Language en-GB → Re-login  
**Kill competing:** Uninstall duplicate Corrugated translation apps  
**Proof points:** ~134k Base units · ~28k Corrugated · glossary-governed  
**Next step:** Sandbox pilot (1 week) → Production change window  

---

**Document end — `04_SE`**
