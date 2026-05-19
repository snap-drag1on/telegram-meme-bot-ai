import os
from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart
from ai_service import analyze_image_for_meme

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer("Salom! Menga ixtiyoriy rasm yuboring va men unga mos kulgili mem o'ylab topaman! 😂")

@router.message(F.photo)
async def handle_photo(message: Message):
    # Rasmni yuklab olish uchun vaqtinchalik xabar
    status_msg = await message.answer("Rasm tahlil qilinmoqda, iltimos kuting... ⏳")
    
    try:
        # Rasmni yuklab olish
        photo = message.photo[-1]
        file_info = await message.bot.get_file(photo.file_id)
        file_path = f"temp_{photo.file_id}.jpg"
        
        await message.bot.download_file(file_info.file_path, file_path)
        
        # AI orqali tahlil qilish
        meme_text = await analyze_image_for_meme(file_path)
        
        # Natijani yuborish
        await message.answer_photo(
            photo=photo.file_id,
            caption=f"😂 {meme_text}"
        )
        
        # Vaqtinchalik xabarni o'chirish va faylni tozalash
        await status_msg.delete()
        if os.path.exists(file_path):
            os.remove(file_path)
            
    except Exception as e:
        await status_msg.edit_text("Xatolik yuz berdi. Iltimos, qaytadan urinib ko'ring.")
        print(f"Handler Error: {e}")
        if 'file_path' in locals() and os.path.exists(file_path):
            os.remove(file_path)
