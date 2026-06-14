import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# 数据
processes = [1, 2, 4]
measured_speedup = [1.00, 1.86, 1.06]

# Amdahl 理论值（f=0.075）
f = 0.075
theoretical_speedup = [1.00, 1/(f + (1-f)/2), 1/(f + (1-f)/4)]

# 绘制
plt.figure(figsize=(8, 5))
plt.plot(processes, measured_speedup, 'o-', linewidth=2, markersize=8,
         label='实测加速比', color='#2E86AB')
plt.plot(processes, theoretical_speedup, 's--', linewidth=2, markersize=8,
         label='Amdahl 理论加速比', color='#A23B72')
plt.plot(processes, processes, ':', linewidth=1.5,
         label='理想线性加速', color='gray', alpha=0.7)

plt.xlabel('进程数 p')
plt.ylabel('加速比 S')
plt.title('MPI 并行数值积分 - 加速比对比图')
plt.legend()
plt.grid(True, alpha=0.3)
plt.xticks(processes)

# 保存
plt.savefig('speedup_plot.png', dpi=150, bbox_inches='tight')
plt.show()

print("图表已保存为 speedup_plot.png")