# yt-dlp.exe --proxy socks5://127.0.0.1:7890 "https://www.youtube.com/watch?v=MERGRQESIRY"

import yt_dlp
from datetime import datetime
import whisper
import openai
import os

# 确保file目录存在
if not os.path.exists('file'):
    os.makedirs('file')

def download_video(url):
    filepath = ""

    # 自定义回调函数，用于获取下载后的文件名
    def get_filename(info):
        nonlocal filepath
        print(info)
        filepath = info

    current_time = datetime.now().strftime("%Y%m%d%H%M%S")

    ydl_opts = {
        # 'outtmpl': '%(title)s-[%(id)s].%(ext)s',
        'ffmpeg-location': '.\\ffmpeg.exe',
        'outtmpl': os.path.join('file', f'{current_time}.%(ext)s'),
        'proxy': 'socks5://127.0.0.1:7890',
        'post_hooks': [get_filename]
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
        print(filepath)

    filename = os.path.basename(filepath)
    return filepath, filename


def convert_to_mp3(filepath, filename):
    # 构建输出文件路径
    output_path = os.path.join('file', f'{os.path.splitext(filename)[0]}.mp3')
    # 使用获取到的文件名构建 ffmpeg 命令
    ffmpeg_command = f'ffmpeg -i "{filepath}" -f mp3 -vn "{output_path}"'
    # 执行 ffmpeg 命令
    os.system(ffmpeg_command)
    return output_path


def transcribe_audio(mp3_path):
    model = whisper.load_model("turbo")
    result = model.transcribe(mp3_path)
    
    # 保存转录文本到文件
    txt_path = os.path.join('file', f'{os.path.splitext(os.path.basename(mp3_path))[0]}.txt')
    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write(result["text"])
    
    return result["text"], txt_path


def get_summary(text):
    # optional; defaults to `os.environ['OPENAI_API_KEY']`
    openai.api_key = "sk-SL0q1giGE436veGeC3F59b06062843A2BfD509113c3aE0B2"

    # all client options can be configured just like the `OpenAI` instantiation counterpart
    openai.base_url = "https://api.gpt.ge/v1/"

    completion = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {
                "role": "user",
                "content": f"我在做一个视频内容的总结与摘要，下面这段文字是视频音频的文字内容，请帮我生成中文总结摘要: {text}",
            },
        ],
    )
    
    return completion.choices[0].message.content


if __name__ == '__main__':
    # url = "https://www.youtube.com/watch?v=tnvj7e1n5xk"
    url = "https://www.youtube.com/watch?v=oISq9Wpf6es"
    filepath, filename = download_video(url)
    print(f"视频下载完成: {filepath}")

    mp3_path = convert_to_mp3(filepath, filename)
    print(f"音频转换完成: {mp3_path}")
    
    text, txt_path = transcribe_audio(mp3_path)
    print(f"文字转录完成: {txt_path}")

    summary = get_summary(text)
    print("摘要生成完成:")
    print(summary)
