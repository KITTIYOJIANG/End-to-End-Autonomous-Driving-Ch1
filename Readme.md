# 🚗 挑战3个月：从零手搓端到端自动驾驶 (End-to-End Autonomous Driving)

[![Author](https://img.shields.io/badge/Author-%E9%87%8E%E7%94%9F%E9%92%A2%E9%93%81%E4%BE%A0-blue)](https://kittiyojiang.github.io/)
[![Status](https://img.shields.io/badge/Status-Chapter_1_Completed-success)]()

欢迎来到我的造车车间！🤖 
本项目是记录我（一名北理工自动化在读学生）**“3个月硬核通关特斯拉 FSD 端到端自动驾驶技术”** 的全过程开源代码仓。

这里是 **第一章：编程与机器学习前置基础** 的所有硬核实操代码。
我们拒绝做“调包侠”，本章节代码**完全不依赖任何深度学习框架**，纯靠基础 Python 和 NumPy 从零手搓 AI 的底层逻辑！

## 📂 第一章源码目录结构

- **`01_Python_NumPy_Basics/`**
  - `day1_radar_speedup.py`：用 NumPy 向量化运算，将 100 万个雷达点云处理提速 100 倍。
  - `day1_auto_brake.py`：纯 Python 手写的极简紧急防撞逻辑 (AEB)。
- **`02_Pandas_Data_Analysis/`**
  - `day3_car_log_visual.py`：用 Pandas 揪出危险行车记录，并绘制车速折线图。
- **`03_Machine_Learning_Core/`**
  - `day4_mse_loss.py`：手撕均方误差 (MSE) 损失函数逻辑。
  - `day5_optimizer_step.py`：极简梯度下降与学习率更新（瞎子下山模拟）。
- **`04_Final_Project/`**
  - `day7_pure_numpy_ai.py`：**【第一章期末大考】**纯手工用 NumPy 搭建的 AI 跟车闭环（包含前向预测、算误差、求梯度、更新参数）。

## 🛠️ 食用指南

1. **环境依赖**：无需安装 PyTorch！只需要基础的 Python 环境，并安装 `numpy`, `pandas`, `matplotlib` 即可。
   ```bash
   pip install numpy pandas matplotlib