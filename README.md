# Starter Kit Praktikum 11: Django Autentikasi & User Management (Modul P12)

Repositori **Starter Kit Praktikum 11 Pemrograman Web** melanjutkan Blog Kampus dari P10 dengan tampilan halaman `login.html`, `register.html`, `dashboard.html`, dan `profile.html` yang sudah siap pakai.

## Panduan Cepat Memulai (Langkah 00)
```bash
git clone https://github.com/Faiz-abdurrachman/pertemuan_11_pemweb.git praktikum-p11
cd praktikum-p11
python -m venv .venv
# Windows: .venv\Scripts\activate   |   Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
code .
python manage.py runserver
```

## 5 Langkah Berurutan di VS Code
1. **Langkah 1 (`myproject/settings.py`)**: Tambahkan `LOGIN_URL = 'login'`.
2. **Langkah 2 (`blog/forms.py`)**: Buat `RegisterForm(UserCreationForm)`.
3. **Langkah 3 (`blog/views.py`)**: Tulis `register_view`, `login_view`, dan `logout_view`.
4. **Langkah 4 (`blog/views.py`)**: Tulis `@login_required` untuk `dashboard` dan `profile`.
5. **Langkah 5 (`blog/urls.py`)**: Daftarkan 5 route auth (`register/`, `login/`, `logout/`, `dashboard/`, `profile/`).
