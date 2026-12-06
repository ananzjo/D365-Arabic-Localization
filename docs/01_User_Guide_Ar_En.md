# 01 — User Guide | دليل المستخدم
## D365-BC-Arabic-Localization (AZTECHJO)

| Field | Value |
|-------|--------|
| **Document Code** | `01_UG` |
| **Extension** | D365-BC-Arabic-Localization |
| **Publisher** | AZTECHJO |
| **Version** | 1.0.7.0 |
| **Audience** | End-users, Department Heads, Operators |
| **Languages** | العربية + English |

---

# English

## 1. Executive Overview & Extension Purpose

**D365-BC-Arabic-Localization** is a **standalone Business Central translation extension** (PTE). It does **not** add new business tables or posting logic. It delivers **Arabic UI captions** for:

| Coverage area | Source XLF | Approx. units |
|---------------|------------|---------------|
| Microsoft Base Application | `Base Application.en-GB.xlf` | ~133,900 |
| Microsoft System Application | `System Application.en-GB.xlf` | ~4,800 |
| Corrugated Samadhan (factory) | `Corrugated Samadhan.en-GB.xlf` | ~28,200 |
| Plant and Maintenance Samadhan | `Plant and Maintenance Samadhan.en-GB.xlf` | ~3,300 |
| MSP Specific | `MSP Specific.en-GB.xlf` | ~125 |

> 💡 **NOTE — Why Language = English (United Kingdom)?**  
> Captions are packaged with `target-language="en-GB"` while the **visible text is Arabic**. Users must keep **My Settings → Language = English (United Kingdom)** so captions load. Selecting Arabic (Jordan) as UI language is **not** supported by this packaging strategy on SaaS.

### What this extension solves
- Arabic-ready screens for corrugation / quality / plant maintenance without an official Microsoft Arabic language pack.
- Consistent factory glossary (e.g. **PDI**, **COA**, **Swatch**, settlement **التسوية**, quality specs).

### What it does **not** do
- No new posting, inventory, or financial engines.
- No replacement of Corrugated Samadhan / Plant / MSP **business** apps (those remain installed separately).

![Extension Management](./images/01_UG_img_01_extension_management.png)

> 📸 **[SNAGIT CAPTURE INSTRUCTION]**
> - **Save File As:** `./images/01_UG_img_01_extension_management.png`
> - **Screen / Menu:** Search → **Extension Management** → Installed Extensions
> - **Action / Callout:** Highlight **D365-BC-Arabic-Localization** (AZTECHJO), version **1.0.7.0**, status Installed

---

## 2. Initial System Setup & Configuration

### 2.1 Prerequisites
1. Business Central **SaaS** (tested against application **28.x**, runtime **17**).
2. Corrugated / Plant / MSP apps installed if you need those captions (translations bind by XLF `original` name).
3. Permission to **Upload Extension** / Extension Management.

### 2.2 Install the extension
1. Open **Extension Management**.
2. **Upload Extension** → select `AZTECHJO_D365-BC-Arabic-Localization_1.0.7.0.app`.
3. Deploy for current version / synchronize schema (no schema objects expected).
4. Confirm extension appears as **Installed**.

> ⚠️ **IMPORTANT**  
> Uninstall any **duplicate** language packs (e.g. a separate **Corrugated** Samadhan translation PTE) to avoid conflicting captions.

### 2.3 Mandatory user setting (language)

![My Settings Language](./images/01_UG_img_02_my_settings_language.png)

> 📸 **[SNAGIT CAPTURE INSTRUCTION]**
> - **Save File As:** `./images/01_UG_img_02_my_settings_language.png`
> - **Screen / Menu:** Settings (gear) → **My Settings**
> - **Action / Callout:** Callout **1** on **Language** = **English (United Kingdom)**; Callout **2** on **Region** if relevant

**Steps**
1. Open **My Settings**.
2. Set **Language** = **English (United Kingdom)**.
3. Sign out and sign in (or refresh session).
4. Open a known page (e.g. Quality Department / Vendor Card) and verify Arabic captions.

### 2.4 Configuration tables
This extension has **no Setup table**. Configuration is limited to:
- Extension install / version.
- User language = en-GB.
- Glossary updates require a **new .app build** from the `Translations\` XLFs.

---

## 3. Role-Based Daily Workflows

### 3.1 Quality / Corrugation operator

![Quality Department](./images/01_UG_img_03_quality_department.png)

> 📸 **[SNAGIT CAPTURE INSTRUCTION]**
> - **Save File As:** `./images/01_UG_img_03_quality_department.png`
> - **Screen / Menu:** Search → **Quality Department** (Corrugated Samadhan)
> - **Action / Callout:** Number actions: Incoming Lot Inspection, Floor Quality Inspection, PDI pending list, COA prod. orders

**Typical path**
1. Open **Quality Department**.
2. Use actions with Arabic captions, for example:
   - Incoming Lot Inspection → **فحص اللوط الوارد** (recommended glossary).
   - Floor Quality Inspection Other → **فحص الجودة في المصنع (أخرى)**.
   - Pending Approval PDI List → **قائمة (PDI) بانتظار الموافقة**.
   - Prod. Orders For COA → **أوامر الإنتاج لشهادة التحليل (COA)**.

### 3.2 Product Design — Swatch approval

![Swatch Actions](./images/01_UG_img_04_swatch_actions.png)

> 📸 **[SNAGIT CAPTURE INSTRUCTION]**
> - **Save File As:** `./images/01_UG_img_04_swatch_actions.png`
> - **Screen / Menu:** Product Design / Design Job Card – Swatch action bar
> - **Action / Callout:** Highlight Approve/Reject for Customer, Production, QA with Arabic labels (عينة اللون)

| English | Arabic (glossary) |
|---------|-------------------|
| Approve Swatch QA | موافقة ضمان الجودة على عينة اللون |
| Reject Swatch Customer | رفض العميل لعينة اللون |
| Swatch Details | تفاصيل عينة اللون |

### 3.3 Finance — Apply / settlement (Base Application captions)

![Apply Entries](./images/01_UG_img_06_apply_entries.png)

> 📸 **[SNAGIT CAPTURE INSTRUCTION]**
> - **Save File As:** `./images/01_UG_img_06_apply_entries.png`
> - **Screen / Menu:** Customer/Vendor Ledger → **Apply Entries**
> - **Action / Callout:** Show Arabic caption **تسوية القيود** / group **التسوية و المطابقة**

| English | Arabic |
|---------|--------|
| Application (main title) | التسوية و المطابقة |
| Apply Entries | تسوية القيود |
| Applied Amount | مبلغ التسوية |
| Applies-to ID | معرّف التسوية |

### 3.4 Plant & Maintenance / MSP
Open Plant maintenance pages and MSP-specific pages; captions load from the corresponding XLF when those apps are installed.

---

## 4. Master Data & Field Dictionary (Localization Glossary)

> 💡 **NOTE**  
> Fields below are **caption translations**, not new AL fields. Data types remain those of the owning apps (Microsoft / Samadhan / MSP).

### 4.1 Approved factory glossary (sample)

| English | Arabic | Domain |
|---------|--------|--------|
| Qualitative | مواصفة نوعية | Quality |
| Quantitative | مواصفة كمية | Quality |
| Primary Specification | مواصفة أساسية | Quality |
| Checklist | قائمة التحقق | Quality |
| Swatch | عينة اللون | Product Design |
| PDI | (PDI) after Arabic text | Product Design Interface |
| COA | شهادة التحليل (COA) | Quality |
| Scan (barcode) | مسح | Warehouse / Paper roll |
| Amt. Rcd. Not Invoiced (LCY) | المبلغ المستلم غير المفوتر (ع.م.) | Purchasing |
| Floor (shop floor) | المصنع / خط الإنتاج — not أرضية | Quality |

### 4.2 Acronym display rule
Always: **Arabic first**, then English acronym in parentheses:

Example: `قائمة (PDI) بانتظار الموافقة`

---

## 5. Reports, Analytics & Reconciliation

This extension does **not** ship custom RDLC/Word reports. Users continue to run:
- Standard BC financial / inventory reports (Arabic captions where Base XLF covers them).
- Corrugated / Plant reports from those apps (Arabic captions from their XLFs).

**How to verify report captions**
1. Run any report covered by Base or Corrugated.
2. Confirm request page / layout labels show Arabic under en-GB language.

---

## 6. Error Prevention & FAQ

| Symptom | Cause | Fix |
|---------|-------|-----|
| Still English captions | Language ≠ en-GB | Set Language to English (United Kingdom), re-login |
| Old Arabic (e.g. Swatch with English clutter) | Duplicate / old translation PTE | Uninstall duplicate pack; install latest **1.0.7.0** |
| AL1022 Banking / E-Invoice on build | Old `app.json` dependencies | Use standalone `dependencies: []` |
| Some pages English, others Arabic | Missing XLF coverage or app not installed | Confirm owning app installed; check XLF `original` name |
| “Nothing changed” after upload | Wrong .app uploaded / cache | Upload from `output\…1.0.7.0.app`; sign out/in |

> 🛡️ **SECURITY**  
> Extension can expose source if `resourceExposurePolicy` allows download. Control who may export extensions in your tenant.

---

# العربية

## 1. نظرة عامة والغرض

امتداد **D365-BC-Arabic-Localization** من **AZTECHJO** هو حزمة **ترجمة واجهة** لـ Business Central.  
لا يضيف جداول ترحيل جديدة، بل يعرض **تسميات عربية** لتطبيقات Microsoft وتطبيقات الكرتون والصيانة.

> 💡 **ملاحظة مهمة**  
> يجب الإبقاء على اللغة في **إعداداتي = English (United Kingdom)** لأن ملفات الترجمة منشورة تحت `en-GB` مع نص عربي.

## 2. التثبيت والإعداد

1. **إدارة الامتدادات** → تحميل `…1.0.7.0.app`.
2. إزالة أي حزمة ترجمة مكررة (مثل امتداد Corrugated القديم).
3. **إعداداتي** → اللغة **English (United Kingdom)** → تسجيل خروج/دخول.

## 3. سير العمل اليومي

- **الجودة / الكرتون:** إدارة الجودة، فحص اللوط، عينة اللون (Swatch)، قائمة (PDI).
- **المالية:** تسوية القيود / التسوية و المطابقة.
- **الصيانة / MSP:** صفحات التطبيقات المعنية بعد تثبيتها.

## 4. مسرد سريع

| إنجليزي | عربي |
|---------|------|
| Qualitative | مواصفة نوعية |
| Quantitative | مواصفة كمية |
| Primary Specification | مواصفة أساسية |
| Swatch | عينة اللون |
| PDI | يظهر كـ (PDI) بعد النص العربي |
| COA | شهادة التحليل (COA) |
| Scan | مسح (باركود) |

## 5. استكشاف الأخطاء

- عناوين إنجليزية → تحقق من اللغة en-GB وإعادة الدخول.  
- نص قديم → ثبّت أحدث إصدار وأزل الحزم المكررة.  
- فشل البناء بتبعيات بنوك/فاتورة → المشروع مستقل بدون تبعيات.

---

**Document end — `01_UG`**
