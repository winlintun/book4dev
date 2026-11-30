# 📚 Book4Developer — Free E-Books for Developers

![Python](https://img.shields.io/badge/Python-3.12%2B-blue)
![Django](https://img.shields.io/badge/Django-5.2_LTS-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

**Book4Developer (Book4Dev)** is a free e-book sharing platform built for developers.
It collects free programming e-books in one place — anyone can explore, download,
and review books, and registered users can upload their own e-books and write blog posts.

> **မြန်မာ** — Book4Developer ဆိုတာ Developer တွေအတွက် **အခမဲ့ e-book မျှဝေရေး platform** (`電子書分享平台`) တစ်ခုပါ။ ကိုယ်မှာရှိတဲ့ e-book တွေကို upload တင်နိုင်ပြီး၊ သူများတင်ထားတဲ့ e-book တွေကိုလည်း tag နဲ့ search (`搜尋`) အသုံးပြုပြီး ရှာဖွေ ဒေါင်းလုပ် (download) ဆွဲနိုင်ပါတယ်။ Book upload တင်ဖို့အတွက် အကောင့် (`帳戶`) ဖွင့်ရန် (သို့) Google နဲ့ တိုက်ရိုက် login လုပ်ရန် လိုအပ်ပါတယ်။

---

## ✨ Features — ထူးခြားချက်များ

### 📖 Books — စာအုပ်များ
- **Upload & Download** — e-book PDF နဲ့ cover ပုံနဲ့အတူ upload တင်နိုင်ပါတယ် (file အစား download link တစ်ခုတည်းလည်း ထည့်ပေးနိုင်ပါတယ်)
- **Book Reviews** — 1 မှ 5 ကြယ်အထိ အကြောင်းအရာနဲ့တွဲပြီး အမှတ်ပေးဝေဖန်နိုင်ပါတယ် (အကောင့်မရှိလည်း review ရေးနိုင်ပါတယ်)
- **Search** — ခေါင်းစဉ် (`標題`) အားဖြင့် book နဲ့ blog post များကို တစ်ပြိုင်တည်း ရှာနိုင်ပါတယ်
- **Tags** — book တွေကို tag အလိုက် အမျိုးအစားခွဲ (`分類`) ကြည့်နိုင်ပါတယ်
- **Edit & Delete** — ကိုယ်တင်ထားတဲ့ book ကို ပြင်ဆင် (သို့) ဖျက်နိုင်ပါတယ်

### ✍️ Blog — ဘလော့်ဂ်
- **Rich Text Editor** — CKEditor နဲ့ ရေးသားနိုင်လို့ ပုံထည့်ခြင်း၊ format ခြင်း အလွယ်တကူ လုပ်နိုင်ပါတယ် (`富文字編輯器`)
- **Draft / Public** — post ကို draft (`草稿`) အနေနဲ့ သိမ်းရန် (သို့) တိုက်ရိုက် publish (`發佈`) လုပ်ရန် ရွေးနိုင်ပါတယ်
- **Comments** — အကောင့်ရှိသူများက comment ရေးနိုင်ပြီး မရှိသူများကလည်း email နဲ့ ရေးနိုင်ပါတယ်

### 👤 Accounts — အကောင့်များ
- **Register / Login / Logout** — အခြေခံ အကောင့် စနစ် (`認證系統`)
- **Google OAuth2 Login** — Google account နဲ့ တိုက်ရိုက် sign-in လုပ်နိုင်ပါတယ်
- **User Profile** — bio (`簡介`) နဲ့ profile picture ထားနိုင်ပြီး ကိုယ်တင်ထားတဲ့ book/post အားလုံးကို profile page မှာ ကြည့်နိုင်ပါတယ်

### 📧 Contact
- **Content Email** — contact form ကနေ email ပေးပို့နိုင်ပါတယ် (Django SMTP နဲ့ အလုပ်လုပ်ပါတယ်)

---

## 🛠 Tech Stack — အသုံးပြုထားသော နည်းပညာများ

| Technology | Purpose — အသုံးဝင်ချက် |
|------------|--------------------------|
| **Python 3.12** | အဓိက programming language (3.11 – 3.13 ထိ အသုံးပြုနိုင်) |
| **Django 5.2 LTS** | Web framework (`網站框架`) — LTS version မို့ April 2028 အထိ security support ရှိပါတယ် (`長期支援`) |
| **Django REST Framework** | API တည်ဆောက်ရန် (`應用程式介面`) |
| **django-allauth** | Google OAuth2 login အတွက် |
| **django-ckeditor** | Blog ရေးရန် rich text editor |
| **SQLite** | Database — setup လုပ်စရာမလိုပဲ အဆင်သင့်ပါ (`資料庫`) |
| **python-dotenv** | `.env` file ကနေ secret key ဖတ်ရန် |

> **Version Support** — Django 3.2 နဲ့ Django 4.2 LTS တွေက support ကုန်သွားပြီ (EOL) မို့ ဒီ project ကို **Django 5.2 LTS** သို့ အဆင့်မြှင့်ထားပါတယ် (`環境升級`)။ requirements.txt ထဲမှာ version အတိအကျ သတ်မှတ် (pin) ထားလို့ မည်သည့်စက်မှာမဆို တူညီတဲ့ environment တည်ဆောက်နိုင်ပါတယ်။

---

## 📁 Project Structure — Project ဖွဲ့စည်းပုံ

```
book4dev/
├── accounts/     # အကောင့် — register / login / logout + Profile (bio, picture)
├── api/          # REST API — serializers, views, urls
├── blog/         # Blog — posts, comments, CKEditor
├── book/         # အဓိက app — books, reviews, search, tags, profile pages
├── main/         # Project config — settings.py, urls.py, wsgi.py
├── tags/         # Tag model (Book & Blog နှစ်ခုလုံးမှာ သုံးပါတယ်)
├── media/        # Upload တင်ထားသော file များ (git မှာ မပါပါ)
├── static/       # CSS ဖိုင်များ
├── templates/    # HTML template များ
├── manage.py
├── requirements.txt
└── db.sqlite3    # migrate လုပ်ပြီးမှ ဖြစ်လာမယ် (git မှာ မပါပါ)
```

---

## 🚀 Getting Started — စတင်အသုံးပြုနည်း

### Prerequisites — လိုအပ်ချက်
- Python 3.12 (3.11 – 3.13 အထိ ရနိုင်ပါတယ်)
- pip (Python package installer)

### 1. Clone the project — project ကို download ရန်

```bash
git clone https://github.com/fresher-dev/book4dev.git
cd book4dev
```

### 2. Create & activate a virtual environment — virtual environment ဖန်တီးရန်

```bash
# Linux / macOS
python3 -m venv env
source env/bin/activate

# Windows
python -m venv env
env\Scripts\activate
```

> `virtual environment` ဆိုတာ project အတွက် package များကို သီးသန့်ထားပေးတဲ့ နေရာတစ်ခုပါ — ကွန်ပျူတာထဲက အခြား Python project များနဲ့ မတိုးဆက်ပါဘူး။

### 3. Install packages — package များ install ရန်

```bash
pip install -r requirements.txt
```

### 4. Create a `.env` file — `.env` ဖိုင် ဖန်တီးရန်

Project root folder ထဲမှာ `.env` အမည်နဲ့ file တစ်ခု ဆောက်ပြီး အောက်ပါအတိုင်း ဖြည့်ပါ —

```env
SECRET_KEY=your-django-secret-key
EMAIL_HOST=smtp.gmail.com
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-email-app-password
```

> ⚠️ **သတိပြုရန်** — `.env` file ထဲမှာ အရေးကြီး password များ ပါဝင်လို့ git ပေါ် တစ်ခါမှ မတင်ပါနဲ့ (`.gitignore` ထဲ ထည့်ထားပြီးပါတယ်)။ Gmail သုံးမယ်ဆိုရင် [App Password](https://support.google.com/accounts/answer/185833) တစ်ခု ဖန်တီးပြီး သုံးပါ — ပုံမှန် password မဟုတ်ပါဘူး။

### 5. Run migrations — database ပြင်ဆင်ရန်

```bash
python manage.py migrate
```

> **ဟောင်း DB (Django 3.2 era) ကနေ ဆက်သုံးမယ်ဆိုရင်** — `migrate` ကို တစ်ကြိမ် run လုပ်ပေးရုံပါပဲ (allauth နဲ့ blog schema အသစ် migration များ အလိုအလျောက် ထည့်သွင်းပေးပါမယ်)။ Data များ မပျက်ဆီးပါဘူး။

### 6. Create a superuser — admin အကောင့် ဖန်တီးရန်

```bash
python manage.py createsuperuser
```

### 7. Run the server — server စတင်ရန်

```bash
python manage.py runserver
```

ブラウザ (`browser`) မှာ <http://127.0.0.1:8000> ကို ဖွင့်ပါ — ဆိုက်က အလုပ်လုပ်နေပြီဖြစ်ပါတယ်! 🎉

> **Google Login ဖွင့်ချင်ရင်** — `/admin` ထဲသို့ ဝင်ပြီး **Sites** နဲ့ **Social Applications** ထဲမှာ Google Cloud Console မှ ရယူထားသော Client ID / Secret ကို ထည့်သွင်းပေးရပါမယ်။

---

## 🔑 Environment Variables — `.env` ထဲ ထည့်ရမည့်အချက်များ

| Key | ရည်ရွယ်ချက် |
|-----|---------------|
| `SECRET_KEY` | Django ရဲ့ security key — တစ်ခုထူးထူးဆန်းဆန်း ရေးပေးပါ (Django SecretKey generator နဲ့ ဖန်တီးနိုင်ပါတယ်) |
| `EMAIL_HOST` | SMTP server လိပ်စာ — Gmail ဆိုရင် `smtp.gmail.com` |
| `EMAIL_HOST_USER` | email ပို့မည့် အကောင့်ရဲ့ လိပ်စာ |
| `EMAIL_HOST_PASSWORD` | email account ရဲ့ App Password |

---

## 🌐 Main Routes — အဓိက လမ်းကြောင်းများ

| URL | Page — ဝေဖန်ကြည့်နိုင်မည့် နေရာ |
|-----|----------------------------------|
| `/` | Home — နောက်ဆုံး upload တင်ထားသော book နဲ့ blog post များ |
| `/explorer` | Book အားလုံး (တစ် pageလျှင် ၁၂ အုပ် ပြသပါတယ်) |
| `/<slug>` | Book detail — review ဖတ်/ရေး၊ download link |
| `/user/<id>` | User profile — သူ့ book နဲ့ post များ |
| `/tag/<name>` | Tag တစ်ခုချင်းစီရဲ့ book/post များ |
| `/search/?q=...` | Search — ရှာဖွေခြင်း |
| `/blog/` | Blog home — public post များ |
| `/blog/posts/` | Blog post အားလုံး |
| `/accounts/register` | အကောင့်အသစ် ဖွင့်ရန် |
| `/admin/` | Django admin panel (`管理後台`) |
| `/api/home/` | API index page |

---

## 🔌 API Endpoints — API လမ်းကြောင်းများ

API အားလုံးကို **login လုပ်ပြီးမှသာ** အသုံးပြုနိုင်ပါတယ် (`permission: IsAuthenticated` — session login ဒါမှမဟုတ် Basic Auth နဲ့)။

| Method | Endpoint | Action — လုပ်ဆောင်ချက် |
|--------|----------|--------------------------|
| `GET` | `/api/booklist/` | Book အားလုံး ကြည့်ရန် |
| `POST` | `/api/booklist/` | Book အသစ် ထည့်ရန် |
| `GET` | `/api/bookupdate/<id>/` | Book တစ်အုပ်ကို detail ကြည့်ရန် |
| `PUT / PATCH` | `/api/bookupdate/<id>/` | Book ပြင်ရန် |
| `DELETE` | `/api/bookupdate/<id>/` | Book ဖျက်ရန် |
| `GET` | `/api/bloglist/` | Blog post အားလုံး ကြည့်ရန် |
| `POST` | `/api/bloglist/` | Blog post အသစ် ထည့်ရန် |
| `GET / PUT / PATCH / DELETE` | `/api/blogupdate/<id>/` | Blog post detail / ပြင်ဆင် / ဖျက်ရန် |

ဥပမာ —

```bash
# Login session ရှိပါက
curl http://127.0.0.1:8000/api/booklist/
```

---

## ✅ Testing — စမ်းသပ်ခြင်း (`軟體測試`)

Project ထဲမှာ ရေးထားတဲ့ test များ (book model, home view, detail view…) အားလုံးကို Django test runner နဲ့ အလွယ်တကူ စမ်းကြည့်နိုင်ပါတယ် —

```bash
python manage.py test
```

---

## 🤝 Contributing

Bug ရှားရင် (သို့) feature အသစ်ထည့်ချင်ရင် — fork လုပ်ပြီး pull request (`提取請求`) ပို့လိုက်ပါ welcome ပါတယ်!

```bash
# Test အရင် run ပြီးမှ commit လုပ်ပါ
python manage.py test
```

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

> MIT License အရ မည်သူမဆို အခမဲ့ အသုံးပြုနိုင်၊ ပြင်ဆင်နိုင်၊ ပြန်မျှဝေနိုင်ပါတယ် (`開源許可證`)။

---

<div align="center">

**Made with ❤️ for developers learning in Myanmar**

</div>
