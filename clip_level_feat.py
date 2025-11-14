import numpy as np
import os

def frame_to_clip_features(arr, frames_per_clip=2):
    """
    将逐帧特征聚合成每 N 帧一个 clip 特征
    arr: np.ndarray, shape=(num_frames, feature_dim)
    """
    num_frames, feat_dim = arr.shape
    num_clips = int(np.ceil(num_frames / frames_per_clip))
    clips = []
    for i in range(num_clips):
        start = i * frames_per_clip
        end = min((i + 1) * frames_per_clip, num_frames)
        clip_feat = arr[start:end].mean(axis=0)
        clips.append(clip_feat)
    return np.stack(clips, axis=0)

# 输入输出文件路径
input_dir = "/root/autodl-tmp/int_results/ovis_valid/clip/ViT-B_32"
output_dir = "/root/autodl-tmp/outputs/ovis_valid_clip"
os.makedirs(output_dir, exist_ok=True)

# 遍历所有 _clip.npz 文件
for filename in os.listdir(input_dir):
    if not filename.endswith("_clip.npz"):
        continue

    input_path = os.path.join(input_dir, filename)
    # 输出文件名去掉 "_clip"
    output_filename = filename.replace("_clip", "")
    output_path = os.path.join(output_dir, output_filename)

    # 加载 npz 文件
    data = np.load(input_path)
    new_data = {}

    # 遍历 npz 内所有数组，做聚合
    for key in data.keys():
        arr = data[key]
        print(f"  数组 {key} 聚合前 shape: {arr.shape}")
        arr_clips = frame_to_clip_features(arr, frames_per_clip=2)
        print(f"  数组 {key} 聚合后 shape: {arr_clips.shape}")
        new_data[key] = arr_clips

    # 保存为新的 npz
    np.savez(output_path, **new_data)
    print(f"聚合完成：{input_path} -> {output_path}")