# 06 — Release Notes & Implementation Checklist
## D365-BC-Arabic-Localization | ملاحظات الإصدار وقائمة التنفيذ

| Field | Value |
|-------|--------|
| **Document Code** | `06_RN` |
| **Audience** | Project Managers, QA, Go-Live teams |
| **Languages** | English + العربية |
| **Current version** | **1.0.7.0** |
| **App ID** | `7d6ae8a4-3e72-4e31-a93c-1c9712f48d67` |

---

## 1. Version Release Notes & Change Log

### v1.0.7.0 (current)
**Type:** Standalone translation PTE  

**Capabilities**
- Arabic captions via `target-language="en-GB"` for:
  - Base Application (~133,904 units)
  - System Application (~4,838)
  - Corrugated Samadhan (~28,179)
  - Plant and Maintenance Samadhan (~3,325)
  - MSP Specific (~125)
- **No AL dependencies** (Banking / E-Invoice removed).
- Glossary updates included in XLF lineage (examples):
  - Settlement: التسوية و المطابقة / تسوية القيود / مبلغ التسوية
  - Swatch: عينة اللون
  - Specs: مواصفة نوعية / مواصفة كمية / مواصفة أساسية
  - PDI pending list: قائمة (PDI) بانتظار الموافقة
- `resourceExposurePolicy`: debugging/source download enabled
- `suppressWarnings`: AL1025

**Package artifact**
- `output/AZTECHJO_D365-BC-Arabic-Localization_1.0.7.0.app`

### Prior versions (summary)
| Version | Notes |
|---------|-------|
| 1.0.6.0 | Unified pack rebuild attempt |
| 1.0.5.0 | Localization with Base/Corrugated XLFs; earlier Banking deps in some trees |
| 1.0.4.0 and earlier | Banking/E-Invoice oriented builds; superseded |

> 💡 **NOTE**  
> Always deploy the **latest** `.app` from `output\` matching `app.json` version.

![Upload Extension](./images/06_RN_img_01_upload_extension.png)

> 📸 **[SNAGIT CAPTURE INSTRUCTION]**
> - **Save File As:** `./images/06_RN_img_01_upload_extension.png`
> - **Screen / Menu:** Extension Management → Upload Extension
> - **Action / Callout:** Show selected `…1.0.7.0.app` file name

---

## 2. Pre-Go-Live Prerequisites & Setup Checklist

### Environment
| # | Check | Done |
|---|--------|------|
| 1 | BC SaaS application ~28.x | ☐ |
| 2 | Sandbox validated before Production | ☐ |
| 3 | Corrugated / Plant / MSP installed if captions needed | ☐ |
| 4 | Admin rights for Extension Management | ☐ |
| 5 | Backup/export list of currently installed PTEs | ☐ |

### Conflict prevention
| # | Check | Done |
|---|--------|------|
| 6 | Uninstall duplicate **Corrugated** (Samadhan) translation PTE if present | ☐ |
| 7 | Uninstall older **D365-BC-Arabic-Localization** versions | ☐ |
| 8 | Confirm only **one** Arabic caption pack will remain | ☐ |

### Build integrity (IT)
| # | Check | Done |
|---|--------|------|
| 9 | `app.json` `dependencies` is `[]` | ☐ |
| 10 | Version = 1.0.7.0 matches `.app` manifest | ☐ |
| 11 | XLFs present under `Translations\` with `en-GB` | ☐ |

---

## 3. Data Migration & RapidStart

**Not applicable for business master data.**  
This release does not migrate customers, vendors, items, or ledger entries.

### Optional “migration” of language assets
| Activity | Method |
|----------|--------|
| Glossary decisions | Excel/Word sign-off → update XLF → rebuild |
| Prior agency translations | Merge into XLFs carefully (ID-stable) |
| Config packages | N/A for captions |

> ⚠️ **IMPORTANT**  
> Do not use RapidStart to “load Arabic”; captions only deploy via the `.app`.

---

## 4. Go-Live Steps (Production)

1. Freeze glossary changes 24h before cutover.  
2. Upload **1.0.7.0** via Extension Management (or approved AL publish).  
3. Verify extension **Installed**.  
4. Communicate to users: set Language = **English (United Kingdom)**.  
5. Force re-login wave (or instruct sign-out).  
6. Smoke-test: Quality Department, PDI list, Swatch, Apply Entries, one Plant page.  
7. Open hypercare channel for 3–5 business days.

---

## 5. Post-Go-Live Audit & Health Check

| # | Audit item | Pass criteria | Done |
|---|------------|---------------|------|
| A1 | Extension version | Shows 1.0.7.0 | ☐ |
| A2 | No duplicate translation PTE | Only AZTECHJO pack | ☐ |
| A3 | Sample users language | en-GB | ☐ |
| A4 | Swatch actions Arabic | Matches glossary | ☐ |
| A5 | PDI pending caption | قائمة (PDI) بانتظار الموافقة | ☐ |
| A6 | Spec captions | مواصفة نوعية/كمية/أساسية | ☐ |
| A7 | Settlement captions | التسوية terminology present | ☐ |
| A8 | Performance | Page open time unchanged vs baseline | ☐ |
| A9 | Error log | No extension upgrade errors | ☐ |
| A10 | Rollback plan documented | Previous `.app` retained | ☐ |

### Rollback
1. Uninstall 1.0.7.0.  
2. Re-install last known good `.app`.  
3. Users re-login.

---

## 6. Arabic — قائمة التنفيذ المختصرة

1. إزالة حزم الترجمة المكررة.  
2. رفع `…1.0.7.0.app`.  
3. اللغة: English (United Kingdom).  
4. اختبار الجودة / PDI / عينة اللون / التسوية.  
5. اعتماد محضر الإقلاع (Go-Live sign-off).

---

## 7. Contacts / Ownership (fill in)

| Area | Owner |
|------|--------|
| Glossary (Quality/Design) | |
| BC Admin deploy | |
| Vendor AZTECHJO support | |
| Change ticket # | |

---

**Document end — `06_RN`**
