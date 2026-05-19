import base64
from groq import AsyncGroq
from config import GROQ_API_KEY

client = AsyncGroq(api_key=GROQ_API_KEY)

async def analyze_image_for_meme(image_path: str) -> str:
    """
    Rasmni Groq API orqali tahlil qiladi va mem iborasini qaytaradi.
    """
    try:
        with open(image_path, "rb") as image_file:
            image_base64 = base64.b64encode(image_file.read()).decode("utf-8")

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
            model="llama-3.2-11b-vision-preview",
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        print(f"AI Service Error: {e}")
        return "Kechirasiz, rasm tahlilida xatolik yuz berdi."
