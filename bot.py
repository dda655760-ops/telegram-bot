import phonenumbers
from phonenumbers import geocoder, carrier
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes, CommandHandler

# التوكن الخاص بك
TELEGRAM_TOKEN = "8980970206:AAHScF95Ug5jaLYkcN5yRKjHk1m_kgIJXvw"

# رسالة الترحيب
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_message = (
        "مرحباً نورت البوت! 🤖\n"
        "اختصاصي معرفة معلومات الأرقام والدول.\n"
        "أرسل أي رقم دولي وسأقوم بفحصه لك @x86hx ."
    )
    await update.message.reply_text(welcome_message)

# دالة فحص الرقم والرد
async def check_phone_number(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    
    # تنظيف الرقم وإزالة العلامات زائدة
    clean_number = "".join(filter(str.isdigit, text))

    try:
        parsed_number = phonenumbers.parse("+" + clean_number, None)
        
        if not phonenumbers.is_valid_number(parsed_number):
            await update.message.reply_text("❌ هذا الرقم غير صحيح أو غير مستخدم.")
            return

        country_name = geocoder.country_name_for_number(parsed_number, "ar")
        supplier = carrier.name_for_number(parsed_number, "ar")

        # رابط فحص المحادثة على واتساب وتليجرام
        whatsapp_link = f"https://wa.me/{clean_number}"
        telegram_link = f"https://t.me/+{clean_number}"

        response_text = (
            f"📱 **معلومات الرقم:**\n\n"
            f"🌐 **الدولة:** {country_name if country_name else 'غير معروفة'}\n"
            f"📡 **مزود الخدمة:** {supplier if supplier else 'غير محدد'}\n"
            f"✅ **الحالة:** رقم صحيح ومُنسّق\n\n"
            f"👤 **اسم المستخدم تليجرام:** [اضغط للتحقق من التليجرام]({telegram_link})\n"
            f"💬 **واتساب:** [اضغط للتحقق من الواتساب]({whatsapp_link})"
        )
        
        await update.message.reply_text(response_text, parse_mode="Markdown", disable_web_page_preview=True)

    except Exception as e:
        await update.message.reply_text("⚠️ يرجى إرسال الرقم بصيغة صحيحة (مثال: 962777466352).")

if __name__ == '__main__':
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), check_phone_number))
    
    print("البوت يعمل الآن وجاهز للاستقبال...")
    app.run_polling()

