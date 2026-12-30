
import os
import io
import math
from PIL import Image, ImageDraw
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler

TOKEN = os.environ["BOT_TOKEN"]

def make_rose():
    frames = []
    W = 500

    for frame in range(24):
        img = Image.new("RGB", (W, W), "black")
        draw = ImageDraw.Draw(img)

        for y in range(30, 470, 13):
            for x in range(30, 470, 7):
                dx = x - 250
                dy = y - 250
                angle = math.atan2(dy, dx)
                r = math.sqrt(dx*dx + dy*dy)
                edge = 110 + 35 * math.sin(5 * angle + frame * 0.2)

                if r < edge:
                    wave = math.sin(frame / 3 + x / 40)
                    color = (
                        255,
                        int(65 + 65 * wave),
                        int(145 + 50 * wave)
                    )
                    draw.text((x, y), "LOVE ♥", fill=color)

        frames.append(img)

    out = io.BytesIO()
    frames[0].save(
        out,
        format="GIF",
        save_all=True,
        append_images=frames[1:],
        duration=100,
        loop=0
    )
    out.seek(0)
    return out

async def start(update: Update, context):
    keyboard = [[
        InlineKeyboardButton("Открыть 🌸", callback_data="rose")
    ]]
    await update.message.reply_text(
        "Это тебе 🌹",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def rose(update: Update, context):
    q = update.callback_query
    await q.answer()
    await q.message.reply_animation(
        animation=make_rose(),
        caption="🫦🌹"
    )

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(rose, pattern="^rose$"))

app.run_polling()
