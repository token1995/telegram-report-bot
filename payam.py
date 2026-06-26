import random
import asyncio
from datetime import datetime
from zoneinfo import ZoneInfo
import os

from telegram import (
    Bot,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)

# از Environment Variable بخون
TOKEN = os.getenv("TELEGRAM_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")

if not TOKEN or not CHANNEL_ID:
    raise ValueError("TELEGRAM_TOKEN و CHANNEL_ID تنظیم نشده‌اند!")

bot = Bot(token=TOKEN)

# بقیه کد دقیقاً مثل قبل...
def random_user():
    return f"{random.randint(10,99)}*****{random.randint(100,999)}"

def generate_message():
    # انواع گزارش با متن جذاب
    report_types = [
        # واریز موفق
        ("واریز_موفق", "🟢", random.randint(25, 2500), 
         "✅ واریز موفق"),
        
        # برداشت موفق
        ("برداشت_موفق", "🔴", random.randint(15, 1500), 
         "💸 برداشت موفق"),
        
        # سود ترید
        ("سود_ترید", "📈", random.randint(60, 3200), 
         f"🚀 سود ترید #{random.randint(10000,99999)}"),
        
        # بونوس دریافتی
        ("بونوس_دریافتی", "🎁", random.randint(40, 950), 
         "🎉 بونوس دریافتی"),
        
        # ترید موفق
        ("تکمیل_ترید", "🏆", random.randint(120, 3800), 
         "✅ ترید موفق"),
        
        # حق معرفی (با تعداد ریفرال)
        ("حق_معرفی", "👥", random.randint(8, 750), 
         f"👥 برداشت حق معرفی ({random.randint(1,12)} نفر)")
    ]
    
    # انتخاب تصادفی
    _, emoji, amount, title = random.choices(
        report_types,
        weights=[0.20, 0.18, 0.22, 0.12, 0.15, 0.13],
        k=1
    )[0]

    now = datetime.now(ZoneInfo("Asia/Tehran")).strftime("%Y-%m-%d - %H:%M:%S")

    return f"""
{emoji} **{title}**

👤 کاربر: {random_user()}
💰 مبلغ: **{amount:,} USDT**

🕒 {now}
"""

async def main():
    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🤖 ربات ترید اتوماتیک", url="https://t.me/invexa_ai_bot"),
            InlineKeyboardButton("📈 شروع معامله", url="https://t.me/invexa_ai_bot")
        ]
    ])

    while True:
        message = generate_message()

        await bot.send_message(
            chat_id=CHANNEL_ID,
            text=message,
            reply_markup=keyboard
        )

        wait_time = random.randint(120, 300)
        print(f"پیام ارسال شد | ارسال بعدی تا {wait_time} ثانیه دیگر")

        await asyncio.sleep(wait_time)

if __name__ == "__main__":
    asyncio.run(main())
