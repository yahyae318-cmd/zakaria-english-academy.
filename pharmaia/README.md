# PharmaIA Assistant

Progressive Web App (PWA) for day-to-day pharmacy-office organization.

## Available in this version
- French, Arabic and English interface.
- Camera capture using the phone or computer browser (HTTPS required).
- Image upload and OCR through Tesseract.js (French, English and Arabic).
- Manual inventory records with quantity, expiry date and low-stock threshold.
- Invoice register in MAD.
- Local JSON export.
- Browser-local persistence and installable PWA shell.

## Start using
1. Open the published HTTPS address in Chrome, Edge or Safari.
2. Allow camera access when asked, or choose an image from your device.
3. Select **Lire le document** and check the extracted text against the original.
4. Add stock and invoice entries manually, then export a backup regularly.
5. On Android Chrome, use the browser menu and choose **Install app** or **Add to Home screen**. On iPhone Safari, use **Share → Add to Home Screen**.

## Important limitations
This is a practical office-work prototype, not a certified pharmacy information system and not a clinical decision-support device.
- OCR can misread handwriting, drug names, strengths, quantities and dates. It does not validate prescriptions.
- The medication area is a checklist prompt only. There is no certified drug catalogue, interaction engine, contraindication database or dosing recommendation.
- Data is stored in the current browser on the current device. There is no login, encryption-at-rest guarantee, cloud backup or cross-device synchronization.
- Do not enter patient-identifying or confidential medical information.
- OCR requires internet access to load Tesseract.js and its language data the first time. Camera access requires HTTPS and user permission.
- PDF files are not directly parsed in this version; use an image (JPG/PNG/WebP) or convert a page to an image.

## Before professional deployment
A production release needs a secure backend, authentication and roles, encrypted storage and backups, a vetted and maintained pharmaceutical data source, clinical validation, audit logs, and a legal/privacy review for the applicable Moroccan requirements. A licensed pharmacist must verify all clinical information and original documents.

## Data
Use **Exporter mes données** to download a JSON backup. **Effacer les données locales** permanently clears the app's locally stored records in this browser.
