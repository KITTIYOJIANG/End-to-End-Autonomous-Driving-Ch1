import numpy as np

# 1. 收集老司机的经验数据
x_speed = np.array([30.0, 60.0, 90.0])
y_safe_dist = np.array([15.0, 30.0, 45.0])

# 2. 随机初始化 AI 的大脑参数
w = 0.1
learning_rate = 0.0001

print("🚀 === 纯手工 AI 特训开始 ===")

# 3. 开启 100 次的驾校地狱特训！
for epoch in range(100):
    # 下面这 5 行代码，前面必须有 4 个空格的缩进！
    y_pred = w * x_speed
    loss = np.mean((y_pred - y_safe_dist) ** 2)
    gradient = np.mean(2 * x_speed * (y_pred - y_safe_dist))
    w = w - learning_rate * gradient

    # if 也要缩进 4 个空格，和上面的 y_pred 保持对齐
    if epoch % 20 == 0:
        # print 这里要缩进 8 个空格！
        print(f"第 {epoch} 次练习 | 误差 Loss: {loss:.2f} | 脑参数 w: {w:.4f}")

print(f"✅ 特训结束！AI 悟出的黄金跟车系数: {w:.2f} (完美答案是 0.5)")