

import os
import telebot
import requests
import yt_dlp

# SIZNING BOT TOKENINGIZ
BOT_TOKEN = "8762766062:AAETYwdtRBactE6ezp5y6l9DAsWUSHstuf4"
bot = telebot.TeleBot(BOT_TOKEN, threaded=False)

# 1. /START BUYRUG'I
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Salom Xurshid! 🔥\nMenga YouTube, TikTok yoki Instagram videosi havolasini (linkini) yuboring, men uni 1 soniyada yuklab beraman! 🚀")

# YOUTUBE UCHUN TEZKOR HAVOLA OLISH FUNKSIYASI
def get_youtube_url(url):
    ydl_opts = {
        'format': 'best[ext=mp4]/best',
        'quiet': True,
        'no_warnings': True,
        'extractor_args': {'youtube': {'player_client': ['android', 'ios', 'web'], 'skip': ['dash', 'hls']}}
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        return info.get('url')

# TIKTOK VA INSTAGRAM UCHUN DIRECT LINK OLISH FUNKSIYASI
def get_social_video_url(url):
    try:
        # Mutlaqo bepul va ochiq yuklash API xizmati
        api_url = f"https://vkrsu.my.id{url}"
        response = requests.get(api_url, timeout=10).json()
        if response.get("status") and response.get("data"):
            # Olingan direct linkni qaytaramiz
            return response["data"][0]["url"]
    except:
        return None

# 3. BARCHA LINKLARNI USHLASH VA YUKLASH QISMI
@bot.message_handler(func=lambda message: True)
def handle_video_link(message):
    user_url = message.text
    status_msg = bot.reply_to(message, "Tezkor yuklash jarayoni boshlandi...")
    direct_link = None

    try:
        # YouTube link bo'lsa
        if "youtube.com" in user_url or "youtu.be" in user_url:
            direct_link = get_youtube_url(user_url)
        
        # TikTok yoki Instagram link bo'lsa
        elif "tiktok.com" in user_url or "instagram.com" in user_url:
            direct_link = get_social_video_url(user_url)

        # Videoni Telegram orqali foydalanuvchiga yuborish
        if direct_link:
            bot.send_video(message.chat.id, video=direct_link, caption="Xurshid, video tayyor! 🚀", reply_to_message_id=message.message_id)
            bot.delete_message(message.chat.id, status_msg.message_id)
        else:
            bot.edit_message_text("Video manzilini aniqlab bo'lmadi yoki havola xato.", message.chat.id, status_msg.message_id)
            
    except Exception as e:
        bot.edit_message_text(f"Xatolik yuz berdi: {str(e)}", message.chat.id, status_msg.message_id)

if __name__ == "__main__":
    print("Xurshid, sening YouTube, TikTok va Instagram boting muvaffaqiyatli ishga tushdi!")
    bot.polling(none_stop=True, interval=0, timeout=20)
