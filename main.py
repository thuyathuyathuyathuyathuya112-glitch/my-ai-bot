from telethon import TelegramClient, events
import google.generativeai as genai

# အချက်အလက်များကို အပြီးအစီး ဖြည့်သွင်းထားသည်
api_id = 37506407
api_hash = '482c0bf5bfd959012066f813f59a8c71'
bot_token = '7830149604:AAFrkLvfP6AbNLNTvwQVtK_FCp6bARganoA'

# Bot ကို စတင်ခြင်း
bot = TelegramClient('ai_bot_session', api_id, api_hash).start(bot_token=bot_token)

@bot.on(events.NewMessage(pattern='/start'))
async def start(event):
    await event.reply("မင်္ဂလာပါ! ကျွန်တော်က ၂၄ နာရီ အလုပ်လုပ်မယ့် Bot ပါ။ စာပို့လို့ ရပါပြီ။")

@bot.on(events.NewMessage)
async def handler(event):
    if event.is_private and not event.text.startswith('/'):
        # AI မချိတ်ရသေးခင်မှာ Bot အလုပ်လုပ်ကြောင်း စစ်ဆေးရန် စာပြန်ပေးပါမည်
        await event.reply(f"သင်ပို့လိုက်တဲ့စာက - '{event.text}' ဖြစ်ပါတယ်။ Bot အလုပ်လုပ်နေပါပြီ။")

print("Bot is running...")
bot.run_until_disconnected()
