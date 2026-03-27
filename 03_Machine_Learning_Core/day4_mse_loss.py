import numpy as np

# 1. 定义我们的“严厉教练” —— MSE 损失函数
def calculate_mse_loss(predictions, targets):
    """
    计算均方误差
    :param predictions: 模型预测的转角数组
    :param targets: 老司机的真实转角数组
    :return: 算出的 Loss 值
    """

    # 核心魔法：NumPy 的向量化运算！
    # (predictions - targets) 会瞬间算出 5 个误差
    # ** 2 表示求平方
    # np.mean() 会把这 5 个平方误差加起来求平均
    loss = np.mean((predictions - targets) ** 2)
    return loss

# ----------------- 实战测试 -----------------

# 老司机的真实操作（Ground Truth）：直行，稍微左转，继续左转，回正，直行
true_steering = np.array([0.0, 10.0, 15.0, 0.0, 0.0])

# AI 第一天的瞎猜预测（Untrained Model）：纯纯马路杀手
ai_pred_day1 = np.array([5.0, -5.0, 0.0, 10.0, -5.0])

# AI 训练了一周后的预测（Trained Model）：开始有点像样了
ai_pred_day7 = np.array([0.5, 9.0, 14.0, 1.0, 0.0])

# 计算并打印 Loss
loss_day1 = calculate_mse_loss(ai_pred_day1, true_steering)
loss_day7 = calculate_mse_loss(ai_pred_day7, true_steering)

print(f"🔴 AI 第一天的预测: {ai_pred_day1}")
print(f"教练打分 (Loss): {loss_day1:.2f} (分太高了，被教练骂死！)\n")

print(f"🟢 AI 第七天的预测: {ai_pred_day7}")
print(f"教练打分 (Loss): {loss_day7:.2f} (分数降下来了，AI 正在变强！)")