# 05 — Interactive Training & Onboarding Plan
## D365-BC-Arabic-Localization | خطة التدريب والتأهيل

| Field | Value |
|-------|--------|
| **Document Code** | `05_TR` |
| **Audience** | Implementation consultants, Trainers, Super Users |
| **Languages** | العربية + English |
| **Product** | AZTECHJO D365-BC-Arabic-Localization 1.0.7.0 |

---

## 1. Role-Based Training Roadmap

![Training lab](./images/05_TR_img_01_training_lab.png)

> 📸 **[SNAGIT CAPTURE INSTRUCTION]**
> - **Save File As:** `./images/05_TR_img_01_training_lab.png`
> - **Screen / Menu:** Sandbox company home after localization
> - **Action / Callout:** Banner “Training Company – Language en-GB”

### Curriculum matrix

| Role | Duration | Focus | Exit criteria |
|------|----------|-------|---------------|
| **BC Admin** | 2h | Install, language, duplicate pack removal, upgrade | Can deploy `.app` and verify version |
| **Finance** | 1.5h | Apply Entries Arabic (التسوية), vendor/customer captions | Completes apply demo in Arabic UI |
| **Quality / Ops** | 3h | Quality Department, Lot/Floor inspection, Checklist, COA, Swatch | Finds 10 key actions by Arabic name |
| **Product Design** | 2h | PDI list, Swatch approve/reject | Approves sample swatch using Arabic buttons |
| **Plant / MSP** | 1.5h | Maintenance & MSP caption tour | Navigates 5 pages without English help sheet |
| **Super User** | +2h | Glossary rules, how to request XLF changes | Submits glossary change request correctly |

### Arabic track titles
- مسار المسؤول التقني  
- مسار المالية  
- مسار الجودة والتشغيل  
- مسار تصميم المنتج (PDI)  
- مسار الصيانة  

---

## 2. Hands-On Workshops & Sample Tests

### Workshop A — Admin deploy (EN)
1. Upload `AZTECHJO_D365-BC-Arabic-Localization_1.0.7.0.app`.  
2. Confirm Extension Management shows **1.0.7.0**.  
3. Set trainer account Language = **English (United Kingdom)**.  
4. Sign out/in.  
5. Uninstall any **Corrugated** translation PTE if present.

### Workshop B — Quality captions (AR/EN)
**Given:** Corrugated Samadhan installed.  
**Tasks:**
1. Open Quality Department.  
2. Locate **قائمة (PDI) بانتظار الموافقة**.  
3. Open a design job; identify Swatch actions in Arabic.  
4. Confirm Qualitative/Quantitative show **مواصفة نوعية / مواصفة كمية**.

### Workshop C — Settlement captions
1. Open vendor ledger entry.  
2. Run **تسوية القيود** (Apply Entries).  
3. Point to **معرّف التسوية** / **مبلغ التسوية**.

### Sample data guidance
Use existing Sandbox documents; **no special RapidStart package** ships with this translation app. Prefer copy of production-like QC/PDI samples.

---

## 3. UAT Checklist & Sign-off

### UAT scenarios

| ID | Scenario | Expected | Pass? |
|----|----------|----------|-------|
| UAT-01 | Language en-GB | Arabic captions visible | ☐ |
| UAT-02 | Language switched to Arabic (JO) | Document result (may not stick / not supported) | ☐ |
| UAT-03 | Quality Department actions | Arabic labels match glossary | ☐ |
| UAT-04 | Swatch Approve QA | موافقة ضمان الجودة على عينة اللون | ☐ |
| UAT-05 | Pending PDI list | قائمة (PDI) بانتظار الموافقة | ☐ |
| UAT-06 | Spec fields | مواصفة نوعية / كمية / أساسية | ☐ |
| UAT-07 | Apply Entries | التسوية terminology | ☐ |
| UAT-08 | Plant page sample | Arabic captions present | ☐ |
| UAT-09 | No duplicate PTE | Only AZTECHJO localization installed | ☐ |
| UAT-10 | Version | 1.0.7.0 in Extension Management | ☐ |

### Sign-off template

| Role | Name | Date | Signature |
|------|------|------|-----------|
| IT Admin | | | |
| Quality Lead | | | |
| Product Design Lead | | | |
| Finance Lead | | | |
| Project Manager | | | |

> ⚠️ **IMPORTANT**  
> UAT fails if a second translation extension still overrides captions.

---

## 4. Knowledge Quizzes

### Quiz — Admin (EN)
1. Which My Settings language is required?  
2. Does this app add posting logic? (Yes/No)  
3. What happens if two translation packs both ship Corrugated XLFs?

### Quiz — Quality (AR)
1. ماذا تعني PDI في هذا المشروع؟  
2. كيف يظهر الاختصار الإنجليزي في التسمية؟  
3. ما الترجمة المعتمدة لـ Qualitative؟

### Answer key (short)
1. English (United Kingdom).  
2. No.  
3. Conflicting/old captions — keep one pack.  
4. Product Design Interface.  
5. Arabic text then `(PDI)`.  
6. مواصفة نوعية.

### Readiness score
- **Admin ready:** ≥80% quiz + UAT-01/09/10 pass  
- **Ops ready:** ≥80% + UAT-03..06 pass  

---

## 5. Onboarding timeline (suggested)

| Day | Activity |
|-----|----------|
| D1 | Admin deploy + language policy |
| D2 | Finance + settlement walkthrough |
| D3 | Quality + PDI + Swatch workshops |
| D4 | Plant/MSP + quiz |
| D5 | UAT sign-off + hypercare plan |

---

**Document end — `05_TR`**
