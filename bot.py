import os
import telebot
import requests
import yt_dlp

# @downfrom2027_bot TOKENI
BOT_TOKEN = "8762766062:AAETYwdtRBactE6ezp5y6l9DAsWUSHstuf4"
bot = telebot.TeleBot(BOT_TOKEN, threaded=False)

# 1. /START BUYRUG'I
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Salom Xurshid! 🔥\nMenga YouTube, TikTok yoki Instagram havolasini yuboring, men uni 1 soniyada yuklab beraman! 🚀")

# YOUTUBE VA TIKTOK UCHUN YT-DLP FUNKSIYASI
def get_youtube_tiktok_url(url):
    ydl_opts = {
        'format': 'best[ext=mp4]/best',
        'quiet': True,
        'no_warnings': True,
        'extractor_args': {'youtube': {'player_client': ['android', 'ios', 'web'], 'skip': ['dash', 'hls']}}
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        return info.get('url')

# INSTAGRAM UCHUN SERVER BLOKIROVKASINI AYLANIB O'TISH FUNKSIYASI
def get_instagram_url(url):
    try:
        # Server IP blokirovkasini aylanib o'tuvchi muqobil ochiq API manzili
        api_url = f"https://vkrsu.my.id{url}"
        response = requests.get(api_url, timeout=10).json()
        if response.get("status") and response.get("data"):
            return response["data"]["url"]
    except:
        return None

# 3. LINKLARNI USHLASH VA YUKLASH QISMI
@bot.message_handler(func=lambda message: True)
def handle_video_link(message):
    user_url = message.text
    status_msg = bot.reply_to(message, "Tezkor yuklash jarayoni boshlandi...")
    direct_link = None

    try:
        # YouTube yoki TikTok bo'lsa
        if "youtube.com" in user_url or "youtu.be" in user_url or "tiktok.com" in user_url:
            direct_link = get_youtube_tiktok_url(user_url)
        
        # Instagram bo'lsa (Alohida API orqali blokirovkani aylanib o'tamiz)
        elif "instagram.com" in user_url:
            direct_link = get_instagram_url(user_url)

        if direct_link:
            bot.send_video(message.chat.id, video=direct_link, caption="Xurshid, video tayyor! 🚀", reply_to_message_id=message.message_id)
            bot.delete_message(message.chat.id, status_msg.message_id)
        else:
            bot.edit_message_text("Video manzilini aniqlab bo'lmadi. Havola shaxsiy (private) profilga tegishli bo'lishi mumkin.", message.chat.id, status_msg.message_id)
            
    except Exception as e:
        bot.edit_message_text(f"Xatolik yuz berdi: {str(e)}", message.chat.id, status_msg.message_id)

if __name__ == "__main__":
    print("Xurshid, sening universal tezkor boting muvaffaqiyatli ishga tushdi!")
    bot.polling(none_stop=True, interval=0, timeout=20)

