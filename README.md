# LinguaPro Bot

Aiogram-ga asoslangan Telegram bot - O'zbek tilida kurslar va arizalarni boshqarish uchun mo'ljallangan.

## Xususiyatlari

- 📚 **Kurs boshqaruvi** - Mavjud kurslarni ko'rish va tahlil qilish
- 📝 **Ariza boshqaruvi** - Yangi talabalardan arizalarni qabul qilish
- 👤 **Foydalanuvchi ro'yxatdan o'tkazish** - Ismi, familiyasi va telefon raqami asosida ro'yxat
- 🔐 **Admin paneli** - Statistika va arizalarni boshqarish

## O'rnatish

### Talablar

- Python 3.8+
- pip

### Bosqichlar

1. **Repository-ni klonlash:**
```bash
git clone https://github.com/yourusername/LinguaPro.git
cd LinguaPro
```

2. **Virtual environment yaratish:**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# yoki
venv\Scripts\activate  # Windows
```

3. **Dependensiyalarni o'rnatish:**
```bash
pip install -r requirements.txt
```

4. **.env faylini yaratish:**
```bash
cp .env.example .env
```

5. **.env faylida bot tokenini va admin IDsini o'rnatish:**
```
BOT_TOKEN=your_bot_token_here
ADMIN_ID=your_admin_id_here
```

Bot tokenini [BotFather](https://t.me/BotFather) orqali olish mumkin.

## Ishlatish

Botni ishga tushirish:
```bash
python bot.py
```

## Struktura

```
LinguaPro/
├── bot.py              # Bot asosiy fayli
├── requirements.txt    # Dependensiyalar
├── .env               # Sirt muhiti o'zgaruvchilari (qo'shilmangan)
├── .env.example       # .env shablon
├── .gitignore         # Git chiqarib tashlagan fayllar
└── README.md          # Dokumentasiya
```

## Foydalanuvchi Roli

### Oddiy Foydalanuvchi
- Kurslar haqida ma'lumot ko'rish
- Kursga arizaning yuborish
- Bot tomonidan qabul qilish tasdig'i

### Admin
- Barcha arizalarni ko'rish
- Talabalar sonini ko'rish
- Yangi arizalardan xabardor bo'lish

## Xavfli Salamatlik

- `.env` fayli `.gitignore` da ko'rsatilgan - **Hech qachon GitHub-ga push qilmang!**
- Bot tokeni va admin ID `.env` faylida saqlanadi
- `.env.example` faylidan foydalanib template yarating

## Muallif

LinguaPro Bot Team

## Litsenziya

MIT License

## Bog'lanish

Savollar yoki taklif uchun [issue](https://github.com/yourusername/LinguaPro/issues) ochib qoldiring.
