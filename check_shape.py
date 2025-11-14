import os
import numpy as np

folder = "/root/autodl-tmp/outputs/ovis_valid_clip"
max_files = 20

count = 0
for filename in sorted(os.listdir(folder)):
    if filename.endswith(".npz"):
        filepath = os.path.join(folder, filename)
        data = np.load(filepath)
        print(f"文件名: {filename}")

        for key in data.files:
            arr = data[key]
            print(f"  数组名: {key}, shape: {arr.shape}")
            # 如果是 numpy.ndarray 就说明是在 CPU
            if isinstance(arr, np.ndarray):
                print("✅ 数据在 CPU 内存（NumPy 数组）")
            else:
                print("⚠️ 数据不是 NumPy 数组，可能是 GPU tensor 或其它类型")

        data.close()
        print("-" * 40)

        count += 1
        if count >= max_files:
            break