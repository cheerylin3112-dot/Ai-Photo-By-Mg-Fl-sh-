import urllib.parse
import telebot

# သင့် Bot Token
TOKEN = "8991241179:AAFG-TBwdx0ym7QpA3j-42tAleXBODRm2tU"
bot = telebot.TeleBot(TOKEN)


# /start သို့မဟုတ် /help command
@bot.message_handler(commands=["start", "help"])
def send_welcome(message):
    welcome_text = (
        "👋 မင်္ဂလာပါ! ကျွန်တော်က AI Image Generator Bot ဖြစ်ပါတယ်။\n\n"
        "🖼 ပုံထုတ်ယူရန် အောက်ပါအတိုင်း အသုံးပြုနိုင်ပါတယ်:\n"
        "`/draw a cute cat wearing sunglasses`\n"
        "`/imagine futuristic city at night`"
    )
    bot.reply_to(message, welcome_text, parse_mode="Markdown")


# /draw သို့မဟုတ် /imagine command များဖြင့် ပုံထုတ်ပေးခြင်း
@bot.message_handler(commands=["draw", "imagine"])
def generate_image(message):
    # Command နောက်က စာသားများကို ယူခြင်း
    text_parts = message.text.split(maxsplit=1)

    if len(text_parts) < 2:
        bot.reply_to(
            message,
            "⚠️ ကျေးဇူးပြု၍ ပုံထုတ်ချင်သည့် စာသား (Prompt) ထည့်ပေးပါ။\nဥပမာ - `/draw a beautiful landscape`",
            parse_mode="Markdown",
        )
        return

    prompt = text_parts[1]
    status_msg = bot.reply_to(
        message, "🎨 ပုံထုတ်ပေးနေပါပြီ... ခဏစောင့်ပေးပါ။"
    )

    try:
        # Prompt ကို URL safe format ပြောင်းခြင်း
        encoded_prompt = urllib.parse.quote(prompt)

        # Pollinations.ai API သုံးပြီး Image URL ဖန်တီးခြင်း
        image_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=1024&height=1024&nologo=true"

        # Telegram ဆီ ပုံပြန်ပို့ခြင်း
        bot.send_photo(
            message.chat.id,
            photo=image_url,
            caption=f"✨ **Prompt:** {prompt}",
            parse_mode="Markdown",
        )

        # စောင့်ခိုင်းထားသော Message ကို ဖျက်ခြင်း
        bot.delete_message(message.chat.id, status_msg.message_id)

    except Exception as e:
        bot.edit_message_text(
            f"❌ ပုံထုတ်ရာတွင် အမှားတစ်ခု ရှိနေပါသည်: {str(e)}",
            message.chat.id,
            status_msg.message_id,
        )


# Bot ကို အစဉ်အမြဲ Run ထားခြင်း
if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling()
  
