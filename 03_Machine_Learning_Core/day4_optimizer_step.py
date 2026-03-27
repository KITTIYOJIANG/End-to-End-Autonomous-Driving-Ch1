# 假设现在的方向盘参数是 -5度，测出来的误差倾斜度（梯度）是 -20
current_weight = -5.0
gradient = -20.0

# 设定步子大小（学习率）
learning_rate = 0.1# 见证魔法：调整参数！# 新参数 = 老参数 - (步子大小 * 倾斜度)
new_weight = current_weight - (learning_rate * gradient)

print(f"AI 调整后的新方向盘参数: {new_weight}")