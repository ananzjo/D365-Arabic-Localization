# 02 — Technical & Architecture Guide
## D365-BC-Arabic-Localization (AZTECHJO)

| Field | Value |
|-------|--------|
| **Document Code** | `02_TG` |
| **Audience** | BC Developers, Technical Consultants, Admins |
| **Language** | English |
| **Version covered** | 1.0.7.0 |

---

## 1. Solution Architecture Overview

### 1.1 What this extension is
A **Cloud PTE** with feature flag **`TranslationFile`**. It contains:

- `app.json` manifest  
- `Translations\*.en-GB.xlf` caption files  
- Optional `logo.png`  

**Zero custom `.al` business objects** are present in the workspace (no tables, pages, codeunits, reports, enums, or permission sets authored here).

Object ID range `50800–50849` is reserved in `app.json` but unused for AL objects.

![app.json](./images/02_TG_img_01_app_json.png)

> 📸 **[SNAGIT CAPTURE INSTRUCTION]**
> - **Save File As:** `./images/02_TG_img_01_app_json.png`
> - **Screen / Menu:** Cursor/VS Code – open `app.json`
> - **Action / Callout:** Highlight `features: TranslationFile`, empty `dependencies`, version `1.0.7.0`, `target: Cloud`

### 1.2 Dependency map

```text
┌─────────────────────────────────────────────┐
│  D365-BC-Arabic-Localization (AZTECHJO)     │
│  • No app dependencies                      │
│  • platform/application 28.0.0.0            │
│  • runtime 17.0 / Cloud                     │
└─────────────────────────────────────────────┘
          │ XLF original= binds captions to
          ▼
┌──────────────────┐  ┌────────────────────┐
│ Base Application │  │ System Application │
└──────────────────┘  └────────────────────┘
┌──────────────────┐  ┌────────────────────┐
│ Corrugated       │  │ Plant & Maint.     │
│ Samadhan         │  │ Samadhan           │
└──────────────────┘  └────────────────────┘
┌──────────────────┐
│ MSP Specific     │
└──────────────────┘
```

> 💡 **NOTE**  
> Caption binding uses the XLF `<file original="…">` attribute matching the **installed app name**. The translation app does not need to declare those apps as AL dependencies to ship XLFs, but those apps must be installed for end users to see the related UI.

### 1.3 Language packaging strategy (critical)

| Setting | Value | Reason |
|---------|-------|--------|
| XLF `target-language` | `en-GB` | Captions attach to UK English culture |
| Visible strings | Arabic | Business requirement for Jordan corrugation |
| User My Settings | **English (United Kingdom)** | Required for captions to appear |
| Official ar-JO pack | Not used | SaaS Arabic language stickiness / platform constraints in project history |

> ⚠️ **IMPORTANT**  
> Do not retarget XLFs to `ar-JO` without a validated SaaS language strategy; prior attempts showed UI language reverting to en-GB.

---

## 2. Data Schema & ERD

### 2.1 Schema owned by this extension
**None.** No tables, fields, keys, or enums are defined in this repository.

### 2.2 Translation inventory (logical “schema”)

![Translations folder](./images/02_TG_img_02_translations_folder.png)

> 📸 **[SNAGIT CAPTURE INSTRUCTION]**
> - **Save File As:** `./images/02_TG_img_02_translations_folder.png`
> - **Screen / Menu:** Explorer → `Translations\`
> - **Action / Callout:** Label each XLF and approximate size

| File | `original` | Units (approx.) | Size (approx.) |
|------|------------|-----------------|----------------|
| `Base Application.en-GB.xlf` | Base Application | 133,904 | ~80 MB |
| `System Application.en-GB.xlf` | System Application | 4,838 | ~2.8 MB |
| `Corrugated Samadhan.en-GB.xlf` | Corrugated Samadhan | 28,179 | ~14 MB |
| `Plant and Maintenance Samadhan.en-GB.xlf` | Plant and Maintenance Samadhan | 3,325 | ~1.6 MB |
| `MSP Specific.en-GB.xlf` | MSP Specific | 125 | ~66 KB |
| `D365-BC-Arabic-Localization.g.xlf` | D365-BC-Arabic-Localization | 0 | stub |

### 2.3 XLF unit structure
Each `trans-unit` typically includes:
- `id` (stable Xliff Generator hash)
- `<source>` English caption from owning app
- `<target>` Arabic (or mixed) string
- `<note>` object hint (Table/Page/Action/Field)

---

## 3. Business Logic & Codeunit Engine

### 3.1 Runtime logic
**N/A** — no codeunits, subscribers, or posting routines in this app.

### 3.2 “Logic” that exists is **editorial / glossary**
Maintained via scripts under `tools\` (examples from project history):
- Settlement glossary (`Apply` → التسوية / تسوية)
- Swatch glossary (عينة اللون)
- Spec glossary (Qualitative / Quantitative / Primary Specification)
- XLF stats / verification utilities

These scripts **do not** ship inside the `.app`; they improve XLFs before compile.

---

## 4. Page & API Extensions Summary

| Type | Count in repo |
|------|----------------|
| Page extensions | 0 |
| Table extensions | 0 |
| API pages | 0 |
| Reports | 0 |

UI behavior changes are **caption-only** overlays on pages belonging to other apps.

---

## 5. Security & Access Control

### 5.1 Permission sets
None authored. Access follows:
- Who can **install/upload** extensions (admin).
- Standard permissions of underlying BC / Samadhan / MSP apps for business data.

### 5.2 Resource exposure (`app.json`)

```json
"resourceExposurePolicy": {
  "allowDebugging": true,
  "allowDownloadingSource": true,
  "includeSourceInSymbolFile": true
}
```

> 🛡️ **SECURITY**  
> With download/source enabled, authorized users may retrieve package contents. Tighten these flags for production hardening if policy requires.

### 5.3 ID range
`50800–50849` — reserved; keep free of accidental AL objects unless intentionally expanding scope beyond translations.

---

## 6. Deployment, Upgrade & CI/CD

### 6.1 Local build
```text
alc /project:<repo> /packagecachepath:<repo>\.alpackages /out:output\AZTECHJO_D365-BC-Arabic-Localization_<ver>.app
```

Or: Cursor/VS Code → **AL: Package** with `launch.json` pointing to Sandbox.

### 6.2 `launch.json` (typical)
- Environment: Sandbox  
- Tenant: as configured in `.vscode/launch.json`  
- Auth: AAD  

### 6.3 Upgrade path
1. Bump `version` in `app.json` (e.g. 1.0.7.0 → 1.0.8.0).
2. Update XLFs.
3. Rebuild `.app`.
4. Uninstall previous version **or** upload as upgrade (same App ID `7d6ae8a4-3e72-4e31-a93c-1c9712f48d67`).
5. Users re-login with language **en-GB**.

### 6.4 CI/CD recommendations
| Step | Practice |
|------|----------|
| Lint | Block commit of XLFs with broken UTF-8 / empty targets for critical glossary keys |
| Build | `alc` in pipeline on Windows agent with AL compiler |
| Artifact | Publish `.app` + XLF checksums |
| Deploy | Manual PTE upload or automation via Admin Center / BcContainerHelper `Publish-PerTenantExtensionApps` |
| Anti-duplication | Do **not** ship a second translation PTE with the same XLFs (see prior Corrugated pack conflict) |

### 6.5 Known anti-patterns (project lessons)
| Issue | Mitigation |
|-------|------------|
| Duplicate Corrugated translation app | Single package only: this extension |
| Banking/E-Invoice deps on standalone pack | Keep `dependencies: []` |
| Machine translation of `Rcd` → Congo | Glossary review for purchase captions |
| Huge Base XLF (~80MB) crashes IDE sync | Exclude from Explorer watchers; edit via scripts |

---

## 7. Manifest reference (`app.json`)

| Property | Value |
|----------|-------|
| id | `7d6ae8a4-3e72-4e31-a93c-1c9712f48d67` |
| name | D365-BC-Arabic-Localization |
| publisher | AZTECHJO |
| version | 1.0.7.0 |
| dependencies | `[]` |
| platform / application | 28.0.0.0 |
| runtime | 17.0 |
| target | Cloud |
| features | NoImplicitWith, TranslationFile |

---

**Document end — `02_TG`**
