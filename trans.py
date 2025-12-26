import subprocess
import os


def convert_video_to_mp3(video_path, output_path=None, bitrate='192k'):
    """
    使用 ffmpeg 将视频转换为 mp3 音频文件
    
    Args:
        video_path: 输入视频文件路径
        output_path: 输出 mp3 文件路径（可选，默认与视频文件同目录）
        bitrate: 音频比特率，默认 192k
    
    Returns:
        输出 mp3 文件路径
    """
    # 检查输入文件是否存在
    if not os.path.exists(video_path):
        raise FileNotFoundError(f"视频文件不存在: {video_path}")
    
    # 如果没有指定输出路径，使用与输入文件相同的目录和文件名
    if output_path is None:
        base_name = os.path.splitext(video_path)[0]
        output_path = f"{base_name}.mp3"
    
    # 确保输出目录存在
    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # 构建 ffmpeg 命令
    # -i: 输入文件
    # -vn: 禁用视频流
    # -acodec libmp3lame: 使用 mp3 编码器
    # -ab: 音频比特率
    # -ar 44100: 采样率
    # -y: 覆盖输出文件（如果存在）
    ffmpeg_cmd = [
        'ffmpeg',
        '-i', video_path,
        '-vn',  # 不包含视频流
        '-acodec', 'libmp3lame',  # 使用 mp3 编码器
        '-ab', bitrate,  # 音频比特率
        '-ar', '44100',  # 采样率
        '-y',  # 覆盖输出文件
        output_path
    ]
    
    try:
        # 执行 ffmpeg 命令
        result = subprocess.run(
            ffmpeg_cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=True
        )
        print(f"转换成功: {output_path}")
        return output_path
    except subprocess.CalledProcessError as e:
        error_msg = e.stderr if e.stderr else str(e)
        raise RuntimeError(f"ffmpeg 转换失败: {error_msg}")
    except FileNotFoundError:
        raise RuntimeError("未找到 ffmpeg，请确保已安装 ffmpeg 并添加到系统 PATH")


if __name__ == '__main__':
    # 直接使用字符串路径
    video_path = "./file/20250414093340.webm"  # 修改为你的视频文件路径
    output_path = None  # 可选：指定输出路径，None 则使用默认路径
    
    try:
        result_path = convert_video_to_mp3(video_path, output_path)
        print(f"转换完成: {result_path}")
    except Exception as e:
        print(f"错误: {e}")

