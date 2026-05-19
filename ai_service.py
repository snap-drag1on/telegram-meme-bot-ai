import base64
import io
from PIL import Image
from groq import AsyncGroq
from config import GROQ_API_KEY

client = AsyncGroq(api_key=GROQ_API_KEY)

async def analyze_image_for_meme(image_path: str) -> str:
    """
    Rasmni optimallashtiradi va Groq API orqali tahlil qiladi.
    """
    try:
        # Rasmni ochish va hajmini kamaytirish (Groq API uchun optimallashtirish)
        with Image.open(image_path) as img:
            # Agar rasm juda katta bo'lsa, uni kichraytiramiz
            max_size = (800, 800)
            img.thumbnail(max_size)
            
            # Rasmni byte ko'rinishiga o'tkazish
            buffer = io.BytesIO()
            img.save(buffer, format="JPEG", quality=80)
            image_bytes = buffer.getvalue()
            
        image_base64 = base64.b64encode(image_bytes).decode("utf-8")

        chat_completion = await client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "Siz o'zbek internet madaniyati va trendlarini mukammal biladigan o'tkir zehnli hazilkashsiz. Senga yuborilgan rasm kontekstidan kelib chiqib, yoshlarbop, o'ta kulgili, qisqa (maksimal 1-2 gapdan iborat) o'zbekcha mem iborasi (caption) o'ylab top."
                },
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": "Ushbu rasm uchun kulgili mem yozib ber."},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{image_base64}",
                            },
                        },
                    ],
                }
            ],
            model="llama-3.2-11b-vision-instant",
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        import traceback
        traceback.print_exc()
        return "Kechirasiz, rasm tahlilida xatolik yuz berdi."
