import numpy as np
import time

# 模拟雷达瞬间扫出的 100 万个距离数据（0-100米）
radar_data = np.random.uniform(0, 100, 1000000)

# ❌ 新手写法：用 for 循环找小于 2 米的危险点
start = time.time()
danger_1 = []
for d in radar_data:
    if d < 2.0:
        danger_1.append(d)
print(f"新手写法耗时: {time.time() - start:.4f} 秒")

# ✅ 老司机写法：NumPy 降维打击（向量化运算）
start = time.time()
danger_2 = radar_data[radar_data < 2.0]
print(f"NumPy写法耗时: {time.time() - start:.4f} 秒")