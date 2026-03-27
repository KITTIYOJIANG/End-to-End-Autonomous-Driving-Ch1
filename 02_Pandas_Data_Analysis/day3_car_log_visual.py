import pandas as pd
import matplotlib.pyplot as plt

car_log = {
    'time' : ['10:00:01','10:00:02','10:00:03','10:00:04','10:00:05'],
    'speed' : [60,75,89,90,70],
    'brake' : [False,False,True,False,True]
}

# 创建超级表格
df = pd.DataFrame(car_log)

# ---- 优化的画图代码 ----
# 1. 交换 x 和 y，时间在横轴，速度在纵轴
# 2. kind='line' 画折线图，marker='o' 在数据点上画个圆圈更直观
# 3. title 添加标题，color 换成红色
df.plot(x='time', y='speed', kind='line', marker='o', title='Speed Curve', color='red')

# 加上 Y 轴的单位标签
plt.ylabel('Speed (km/h)')
# 加上网格线，方便老板看具体数值
plt.grid(True)

# 必须要加这一句，图片才会弹出来显示哦！
plt.show()