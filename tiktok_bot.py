import os
import re
import requests
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
import subprocess
import tempfile

# Get bot token from environment variable
BOT_TOKEN = os.environ.get('BOT_TOKEN')

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle incoming messages and check for TikTok links"""
    message_text = update.message.text
    
    # Pattern to match TikTok URLs
    tiktok_pattern = r'(https?://(?:www\.)?(?:vm\.)?tiktok\.com/[^\s]+|https?://(?:www\.)?vt\.tiktok\.com/[^\s]+)'
    
    # Find TikTok links
    tiktok_links = re.findall(tiktok_pattern, message_text)
    
    if tiktok_links:
        for link in tiktok_links:
            await update.message.reply_text("🎬 Downloading your TikTok...", quote=True)
            
            try:
                # Download video using yt-dlp
                with tempfile.TemporaryDirectory() as temp_dir:
                    output_path = os.path.join(temp_dir, '%(title)s.%(ext)s')
                    
                    # Use yt-dlp to download
                    cmd = [
                        'yt-dlp',
                        '-f', 'best',
                        '-o', output_path,
                        '--quiet',
                        link
                    ]
                    
                    result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
                    
                    if result.returncode == 0:
                        # Find the downloaded file
                        files = os.listdir(temp_dir)
                        if files:
                            video_path = os.path.join(temp_dir, files[0])
                            
                            # Send video to chat
                            with open(video_path, 'rb') as video_file:
                                await update.message.reply_video(video_file, quote=True)
                        else:
                            await update.message.reply_text("❌ Couldn't download the video. Try again!", quote=True)
                    else:
                        await update.message.reply_text("❌ Failed to download. The link might be invalid.", quote=True)
                        
            except subprocess.TimeoutExpired:
                await update.message.reply_text("⏱️ Download took too long. Try a shorter video!", quote=True)
            except Exception as e:
                await update.message.reply_text(f"❌ Error: {str(e)}", quote=True)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send a message when /start is issued"""
    await update.message.reply_text(
        "🎵 TikTok Video Bot\n\n"
        "Just paste a TikTok link in the chat and I'll download it for you!\n\n"
        "Supported links:\n"
        "• https://vt.tiktok.com/...\n"
        "• https://www.tiktok.com/...\n"
        "• https://vm.tiktok.com/...\n\n"
        "I'll automatically detect and download the video."
    )

def main():
    """Start the bot"""
    if not BOT_TOKEN:
        print("Error: BOT_TOKEN environment variable not set!")
        return
    
    # Create application
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Add handlers
    application.add_handler(MessageHandler(filters.COMMAND, start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Start the bot
    application.run_polling()

if __name__ == '__main__':
    main()
