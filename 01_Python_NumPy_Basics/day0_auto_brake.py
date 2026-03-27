# 1. 定义一个“绝招”（函数）：自动防撞系统
def auto_brake_system(radar_data):
    speed = 60  # 当前车速 60 km/h

    # 2. 派一个检查员挨个看雷达数据（for循环）
    for dist in radar_data:
        # 3. 汽车的决策大脑（if条件判断）
        if dist < 2.0:
            print(f"⚠️ 危险！前方 {dist} 米处发现障碍物！")
            print("🛑 触发紧急刹车！车速归零！")
            speed = 0
            break  # 刹车后，后面的距离就不用看了

    # 4. 如果检查完了都没踩刹车，说明安全
    if speed == 60:
        print("✅ 前方道路通畅，保持 60 km/h 巡航。")


# --- 模拟实际上路测试 ---
# 假设车头雷达瞬间测到了4个距离（米）
current_radar = [5.5, 8.2, 1.5, 10.0]

# 启动防撞系统！
auto_brake_system(current_radar)