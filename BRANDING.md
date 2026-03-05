# Branding Checklist

Use this checklist when updating Hicom POS branding assets in this repo.

1. Replace source assets:
- Update `branding/icon-1024.png` (canonical source).
- Keep original vendor/source files in `branding/` if needed for traceability.

2. Regenerate derived icons:
- `posawesome/public/icons/icon-16x16.png`
- `posawesome/public/icons/icon-32x32.png`
- `posawesome/public/icons/icon-48x48.png`
- `posawesome/public/icons/icon-144x144.png`
- `posawesome/public/icons/icon-180x180.png`
- `posawesome/public/icons/icon-192x192.png`
- `posawesome/public/icons/icon-256x256.png`
- `posawesome/public/icons/icon-512x512.png`
- `posawesome/public/icons/favicon.ico`
- Compatibility copies: `logo-144.png`, `logo-512.png`
- Navbar logo: `frontend/src/posapp/components/pos/pos.png`

3. Verify references:
- PWA manifest: `posawesome/www/manifest.json`
- POS page metadata + favicon links: `posawesome/posawesome/page/posapp/posapp.js`
- Offline web page icon links: `posawesome/www/offline.html`
- Electron build icon config: `package.json` (`build.icon`, `build.win.icon`, `build.linux.icon`)

4. Validate branding text:
- Product name should be `Hicom POS` in UI and desktop metadata.
- Keep internal module/package IDs (`posawesome`, `POSAwesome`) unchanged unless migration is planned.

5. Build verification:
- Run `yarn build` from repo root.
- If using Bench deployment, also run `bench build --app posawesome` from bench root.

6. Screenshot follow-up:
- If screenshots in docs still show old branding, replace image assets in `wiki_images/` and update README references.
