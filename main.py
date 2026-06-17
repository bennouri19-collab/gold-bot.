import yfinance as yf
import telegram
import asyncio
import os

# يتم جلب المتغيرات من إعدادات Render لاحقاً
TOKEN = os.environ.get('TOKEN')
CHAT_ID = os.environ.get('CHAT_ID')
bot = telegram.Bot(token=TOKEN)

async def check_gold():
    try:
        data = yf.download("GC=F", period="5d", interval="1h")
        if not data.empty:
            current_price = data['Close'].iloc[-1]
            sma = data['Close'].rolling(window=5).mean().iloc[-1]
            
            if current_price < sma:
                await bot.send_message(chat_id=CHAT_ID, text=f"📉 فرصة بيع الذهب: السعر {current_price:.2f}")
            print(f"تم الفحص: {current_price:.2f}")
    except Exception as e:
        print(f"خطأ: {e}")

async def main():
    while True:
        await check_gold()
        await asyncio.sleep(3600) # فحص كل ساعة

if __name__ == "__main__":
    asyncio.run(main())
