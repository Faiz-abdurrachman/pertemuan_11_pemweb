# Solusi Referensi Praktikum 11: Django Autentikasi & User Management (Modul P12)

Repositori solusi lengkap **Pertemuan 11 Pemrograman Web** melanjutkan Blog Kampus dari P10 dengan sistem autentikasi bawaan Django (`RegisterForm`, `login`, `logout`, `messages`, `LOGIN_URL`, serta proteksi `@login_required` pada `dashboard` dan `profile`).

## Cara Menjalankan
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Coba buka `http://127.0.0.1:8000/dashboard/` sebelum login — kamu otomatis diarahkan ke `/login/`. Setelah daftar di `/register/` dan login, dashboard dan profil dapat diakses penuh!
