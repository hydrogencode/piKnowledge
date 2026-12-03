title: Keep kiosk and personal browsing separate with Chromium profiles
keywords: chromium profil ayirma, kiosk profili, ayri tarayici oturumu, bookmark ayirma
1. Create a new Chromium profile dedicated to the kiosk or automated task.
2. Launch Chromium with --user-data-dir pointing at that profile's folder to keep it isolated.
3. Install only the extensions and bookmarks needed for that specific use in the dedicated profile.
4. Switch back to the personal profile normally through Chromium's profile menu.
Pitfalls: pointing two running Chromium instances at the same profile folder at once can corrupt its data.
