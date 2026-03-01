from telethon import TelegramClient, events
import g4f

# بياناتك اللي استعملتها
api_id = 24786169 # رقمك
api_hash = 'a9ef5bc85aea4c559873a55ef0401fb5' # الهاش مالتك

client = TelegramClient('ai_final_session', api_id, api_hash)

@client.on(events.NewMessage(incoming=True))
async def ai_reply(event):
    # يرد فقط بالخاص
    if event.is_private:
        user_input = event.text
        
        # يظهر للمقابل إنك جاي تكتب (Typing...)
        async with client.action(event.chat_id, 'typing'):
            try:
                # هنا خلينا الكود يختار أفضل مزود متاح تلقائياً
                response = g4f.ChatCompletion.create(
                    model=g4f.models.default,
                    messages=[
                        {"role": "system", "content": "أنت مساعد ذكي تجيب باللهجة العراقية فقط."},
                        {"role": "user", "content": user_input}
                    ]
                )
                
                # التأكد أن الرد نصي وليس فارغاً
                if response:
                    await event.reply(response)
                else:
                    await event.reply("عذراً عيني، ماكدرت أحلل السؤال حالياً.")
                    
            except Exception as e:
                print(f"حدث خطأ: {e}")
                await event.reply("صار عندي خلل بسيط، ثواني وارجعلك!")

print("تم التشغيل! البوت الآن يرد على الخاص بالذكاء الاصطناعي.")
client.start()
client.run_until_disconnected()
