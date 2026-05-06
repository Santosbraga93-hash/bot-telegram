import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

API_KEY = "cc461776bc980229e42732bba114468c"
TOKEN = "8602478375:AAEAdLrSXROxxheVVuiIsxU4lzBT2AbooEs"

HEADERS = {"x-apisports-key": API_KEY}

def pegar_jogos():
    url = "https://v3.football.api-sports.io/fixtures?live=all"
    r = requests.get(url, headers=HEADERS)
    return r.json().get("response", [])

def formatar(jogos):
    if not jogos:
        return "🔴 SEM JOGOS AO VIVO"

    msg = "🟢 JOGOS AO VIVO:\n\n"
    for j in jogos[:5]:
        home = j["teams"]["home"]["name"]
        away = j["teams"]["away"]["name"]
        hg = j["goals"]["home"]
        ag = j["goals"]["away"]
        msg += f"{home} {hg} x {ag} {away}\n"
    return msg

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 Bot online 24h! Use /live")

async def live(update: Update, context: ContextTypes.DEFAULT_TYPE):
    jogos = pegar_jogos()
    await update.message.reply_text(formatar(jogos))

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("live", live))

print("BOT ONLINE 24H")
app.run_polling()
