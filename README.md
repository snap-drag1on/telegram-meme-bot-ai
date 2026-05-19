# Telegram Meme Bot (aiogram v3 + Groq API)

Ushbu bot foydalanuvchi yuborgan rasmlarni tahlil qilib, ularga mos va kulgili o'zbekcha mem iboralarini (caption) o'ylab topadi.

## Texnologiyalar
- **Python 3.10+**
- **aiogram v3** (Telegram Bot Framework)
- **Groq API** (llama-3.2-11b-vision-preview modeli)
- **python-dotenv** (Xavfsizlik uchun)

## O'rnatish va ishga tushirish

1. Repozitoriyani klon qiling:
   ```bash
   git clone <repo_url>
   cd telegram_meme_bot
   ```

2. Kerakli kutubxonalarni o'rnating:
   ```bash
   pip install -r requirements.txt
   ```

3. `.env` faylini yarating va quyidagi ma'lumotlarni kiriting:
   ```env
   BOT_TOKEN=sizning_bot_tokeningiz
   GROQ_API_KEY=sizning_groq_api_kalitingiz
   ```

4. Botni ishga tushiring:
   ```bash
   python bot.py
   ```

## Muallif
Manus AI tomonidan yaratilgan.
