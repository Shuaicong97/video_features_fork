import glob
import os

video_dir = "/root/autodl-tmp/ovis_valid_videos_137_V1"
video_files = sorted(glob.glob(os.path.join(video_dir, "*.mp4")))  # 排序，保证顺序一致

# 构造不含双引号的列表字符串，每个路径之间用", "
video_paths_str = "[" + ", ".join(video_files) + "]"
# 打印字符串
print("video_paths_str:")
print(video_paths_str)

# 打印视频数量
print("\n视频数量:", len(video_files))