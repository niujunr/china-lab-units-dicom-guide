# China Hospital Lab Units (SI ↔ US) & DICOM Export Guide

[![License: MIT](https://img.shields.io/badge/License-MIT-black.svg)](LICENSE)

An open, clinician-friendly reference and zero-dependency CLI tool for converting **Chinese hospital SI laboratory units** (`mmol/L`, `μmol/L`, `g/L`) to **US conventional units** (`mg/dL`, `g/dL`), paired with practical checklists for exporting **uncompressed original DICOM (`.dcm`) MRI/CT imaging** and **US IRS Publication 502 HSA/FSA superbill documentation** from Chinese hospitals.

Maintained as an open public resource by [SinoClinical](https://sinoclinical.org/) — an independent bilingual non-clinical hospital coordination desk across Shanghai, Beijing, Shenzhen, and Hangzhou.

---

## Why This Repository Exists

International travelers and overseas clinicians (GPs, physiotherapists, chiropractors, longevity physicians) reviewing hospital checkups performed in China repeatedly hit three preventable continuity gaps:

1. **Unit mismatch**: Chinese Grade-A tertiary hospitals and private international centers report chemistry panels in SI units (`mmol/L`, `μmol/L`, `g/L`), whereas US labs (Quest, LabCorp) use conventional units (`mg/dL`, `g/dL`).
2. **Locked "cloud films"**: Domestic QR-code film links inside WeChat mini-programs frequently expire or fail to load outside mainland China, leaving home radiologists without multi-slice DICOM series.
3. **Opaque Chinese receipts**: Standard Mandarin hospital invoices (*fapiao*) lack itemized English clinical descriptions required by US HSA/FSA plan administrators under IRS Publication 502.

Full step-by-step web guides:
- [Exporting Original DICOM MRI/CT Scans & Dual-Unit Lab Reports from China](https://sinoclinical.org/guides/export-dicom-mri-ct-chinese-hospitals/)
- [Using US HSA or FSA Funds for Diagnostic Checkups & MRI Scans in China (IRS Pub 502)](https://sinoclinical.org/guides/us-hsa-fsa-china-medical-checkup/)
- [2026 China vs. US, UK, Canada, Australia & Singapore MRI & Endoscopy Cost Comparison](https://sinoclinical.org/guides/china-vs-us-uk-canada-mri-endoscopy-cost/)
- [Sample Two-Page Dual-Unit English Screening Report](https://sinoclinical.org/sample-report/)

---

## 1. Quick-Reference SI → US Conventional Lab Conversion Table

> **Clinical note**: Always evaluate any converted number alongside the assay-specific reference interval printed on the treating hospital's original laboratory report.

| Biomarker | Chinese Hospital Unit (SI) | US Conventional Unit | SI → US Formula | Example |
| :--- | :---: | :---: | :---: | :--- |
| **Fasting Glucose** | `mmol/L` | `mg/dL` | `SI × 18.018` | `4.92 mmol/L → 88.6 mg/dL` |
| **Total Cholesterol** | `mmol/L` | `mg/dL` | `SI × 38.67` | `4.80 mmol/L → 185.6 mg/dL` |
| **LDL Cholesterol** | `mmol/L` | `mg/dL` | `SI × 38.67` | `2.65 mmol/L → 102.5 mg/dL` |
| **HDL Cholesterol** | `mmol/L` | `mg/dL` | `SI × 38.67` | `1.55 mmol/L → 59.9 mg/dL` |
| **Triglycerides** | `mmol/L` | `mg/dL` | `SI × 88.57` | `1.10 mmol/L → 97.4 mg/dL` |
| **Serum Creatinine** | `μmol/L` | `mg/dL` | `SI ÷ 88.4` | `74 μmol/L → 0.84 mg/dL` |
| **Blood Urea Nitrogen (Urea)** | `mmol/L` | `mg/dL` | `SI × 2.801` | `5.1 mmol/L → 14.3 mg/dL` |
| **Uric Acid** | `μmol/L` | `mg/dL` | `SI ÷ 59.48` | `320 μmol/L → 5.38 mg/dL` |
| **Total / Direct Bilirubin** | `μmol/L` | `mg/dL` | `SI ÷ 17.1` | `12.0 μmol/L → 0.70 mg/dL` |
| **Calcium** | `mmol/L` | `mg/dL` | `SI × 4.008` | `2.35 mmol/L → 9.42 mg/dL` |
| **Hemoglobin** | `g/L` | `g/dL` | `SI ÷ 10` | `142 g/L → 14.2 g/dL` |
| **Albumin / Total Protein** | `g/L` | `g/dL` | `SI ÷ 10` | `45 g/L → 4.5 g/dL` |
| **Vitamin D (25-OH)** | `nmol/L` | `ng/mL` | `SI ÷ 2.496` | `85 nmol/L → 34.1 ng/mL` |
| **Iron (Serum)** | `μmol/L` | `μg/dL` | `SI × 5.585` | `18 μmol/L → 100.5 μg/dL` |
| **Magnesium** | `mmol/L` | `mg/dL` | `SI × 2.431` | `0.88 mmol/L → 2.14 mg/dL` |
| **Phosphorus** | `mmol/L` | `mg/dL` | `SI × 3.097` | `1.15 mmol/L → 3.56 mg/dL` |
| **Testosterone (Total)** | `nmol/L` | `ng/dL` | `SI × 28.84` | `18.0 nmol/L → 519.1 ng/dL` |
| **Cortisol (Morning)** | `nmol/L` | `μg/dL` | `SI ÷ 27.59` | `380 nmol/L → 13.8 μg/dL` |
| **Free T4** | `pmol/L` | `ng/dL` | `SI ÷ 12.87` | `16.5 pmol/L → 1.28 ng/dL` |
| **Insulin (Fasting)** | `pmol/L` | `μIU/mL` | `SI ÷ 6.945` | `42 pmol/L → 6.0 μIU/mL` |

Machine-readable table: [`biomarkers.json`](./biomarkers.json)

---

## 2. Zero-Dependency CLI Converter (`convert_lab.py`)

Requires Python 3.9+ (standard library only):

```bash
# List all supported biomarkers
python3 convert_lab.py --list

# Convert from Chinese hospital SI unit to US conventional unit
python3 convert_lab.py glucose 4.92
# -> Fasting Glucose: 4.92 mmol/L = 88.65 mg/dL

python3 convert_lab.py creatinine 74
# -> Serum Creatinine: 74.0 μmol/L = 0.84 mg/dL

# Convert back from US conventional unit to SI
python3 convert_lab.py --to-si ldl 102.5
# -> LDL Cholesterol: 102.5 mg/dL = 2.65 mmol/L
```

---

## 3. Uncompressed DICOM Export Checklist (Chinese Hospitals)

Before undergoing a 3.0T MRI, coronary CT angiography (CCTA), or PET-CT in Shanghai, Beijing, Shenzhen, or Hangzhou:

- [ ] **Confirm DICOM media policy before scanning**: Ask the radiology reception whether original `.dcm` series are released on CD/DVD, encrypted USB, or hospital PACS download link (and whether pickup takes 24–48 hours).
- [ ] **Request full multi-slice series, not key-image JPEGs**: Ensure sagittal, coronal, axial, and T1/T2/FLAIR/DWI or contrast phases are included.
- [ ] **Verify viewer compatibility**: Standard Siemens/GE/Philips `.dcm` series open natively in OsiriX, Horos, RadiAnt, and US/UK/Canadian hospital PACS.
- [ ] **Plan for post-departure retrieval**: If pathology or final radiology sign-off posts 3–7 days after you fly home, designate a local coordinator authorized to collect originals outside WeChat mini-programs.

---

## 4. US IRS Publication 502 Six-Field Superbill Checklist (HSA / FSA)

To reduce rejection by US HSA/FSA custodians when documenting legal foreign diagnostic exams:

1. **Patient full legal name** matching tax/HSA records.
2. **Treating hospital legal name, street address, and department** in English.
3. **Exact service date(s)** (`YYYY-MM-DD`).
4. **Specific itemized clinical descriptions** (e.g., *Physician physical examination*, *3.0T Brain MRI*, *Sedated Colonoscopy*) — avoid "wellness retreat" or bundled hotel/flight billing.
5. **Explicit separation** between hospital clinical fees and any non-clinical coordination/translation fees.
6. **Proof of payment + USD conversion** at the payment-date spot exchange rate, attached to original hospital receipts.

*(Informational checklist only — not legal or tax advice. Confirm foreign substantiation requirements with your HSA/FSA administrator.)*

---

## License & Attribution

MIT License. Maintained by [SinoClinical](https://sinoclinical.org/) (`concierge@sinoclinical.org`). Contributions of additional validated clinical unit conversions are welcome via Pull Request.
