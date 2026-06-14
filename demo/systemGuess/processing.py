import random
import math  # <-- 1. 导入math模块
import pandas as pd


# --- 1. 定义工序类 ---
class Workstation:
    def __init__(self, name, failure_rate, avg_repair_time):
        self.name = name
        self.failure_rate = failure_rate  # λ, 每小时故障率
        self.avg_repair_time = avg_repair_time  # 1/μ, 平均修复时间
        self.is_broken = False
        self.time_to_failure = 0
        self.repair_end_time = 0
        self.total_downtime = 0
        self.failure_count = 0
        self.start_repair_event_time = 0  # 记录每次维修的开始时间

    def schedule_next_failure(self, current_time):
        """根据指数分布安排下一次故障时间"""
        # 指数分布的随机变量 X = -ln(U) / λ
        time_until_failure = -math.log(random.random()) / self.failure_rate  # <-- 2. 使用math.log()
        self.time_to_failure = current_time + time_until_failure

    def start_repair(self, current_time):
        """开始修复，安排修复完成时间"""
        self.is_broken = True
        self.failure_count += 1
        self.start_repair_event_time = current_time  # 记录维修开始时间
        # 修复时间也服从指数分布
        repair_duration = -math.log(random.random()) * self.avg_repair_time  # <-- 2. 使用math.log()
        self.repair_end_time = current_time + repair_duration

    def check_repair(self, current_time):
        """检查是否修复完成"""
        if self.is_broken and current_time >= self.repair_end_time:
            self.is_broken = False
            self.schedule_next_failure(current_time)
            return True  # 修复完成
        return False  # 仍在修复


# --- 2. 定义生产线类 ---
class ProductionLine:
    def __init__(self, sim_duration):
        self.sim_duration = sim_duration
        self.workstations = []
        self.current_time = 0
        self.total_downtime = 0
        self.next_event_time = 0

    def add_workstation(self, ws):
        self.workstations.append(ws)

    def run_simulation(self):
        """运行模拟主循环"""
        # 初始化所有工序，安排第一次故障
        for ws in self.workstations:
            ws.schedule_next_failure(0)

        while self.current_time < self.sim_duration:
            # 1. 找到下一个最近的事件（故障或修复完成）
            next_failure_times = [ws.time_to_failure for ws in self.workstations if not ws.is_broken]
            next_repair_times = [ws.repair_end_time for ws in self.workstations if ws.is_broken]

            all_event_times = next_failure_times + next_repair_times
            if not all_event_times: break  # 如果没有未来事件，则结束

            self.next_event_time = min(all_event_times)

            # 2. 计算这段时间内生产线是否运行
            time_until_next_event = self.next_event_time - self.current_time
            is_any_broken = any(ws.is_broken for ws in self.workstations)

            if is_any_broken:
                self.total_downtime += time_until_next_event

            # 3. 推进时间到下一个事件点
            self.current_time = self.next_event_time

            # 4. 处理事件
            # 先处理所有可能完成的修复
            for ws in self.workstations:
                ws.check_repair(self.current_time)

            # 再处理新发生的故障
            for ws in self.workstations:
                if not ws.is_broken and ws.time_to_failure <= self.current_time:
                    ws.start_repair(self.current_time)

    def get_results(self):
        """获取并格式化模拟结果"""
        # (1) 生产效率
        efficiency = 1 - (self.total_downtime / self.sim_duration)

        # (2) 瓶颈工序分析
        analysis_data = []
        for ws in self.workstations:
            # 在事件驱动模型中，我们可以精确计算每个工序的总停机时间
            # 但为了简化，这里使用估算值，也足够说明问题
            estimated_downtime = ws.avg_repair_time * ws.failure_count

            analysis_data.append({
                "工序": ws.name,
                "故障次数": ws.failure_count,
                "总修复时间(估算)": estimated_downtime,
                "平均修复时间(理论)": ws.avg_repair_time  # 理论值
            })

        df_analysis = pd.DataFrame(analysis_data)

        return efficiency, df_analysis


# --- 3. 主程序：设置参数并运行 ---
if __name__ == "__main__":
    # 设置模拟参数
    SIMULATION_DURATION = 1000  # 模拟1000小时

    # 工序数据: (名称, 故障率, 平均修复时间)
    station_data = {
        "工序1": (0.02, 2),
        "工序2": (0.015, 1.5),
        "工序3": (0.03, 3),
        "工序4": (0.01, 1),
        "工序5": (0.025, 2.5),
    }

    # 创建生产线并添加工序
    production_line = ProductionLine(SIMULATION_DURATION)
    for name, (rate, time) in station_data.items():
        production_line.add_workstation(Workstation(name, rate, time))

    # 运行模拟
    print(f"开始模拟 {SIMULATION_DURATION} 小时...")
    production_line.run_simulation()
    print("模拟完成。")

    # 获取并打印结果
    efficiency, bottleneck_analysis = production_line.get_results()

    print("\n--- 模拟分析结果 ---")
    # (1) 生产线的生产效率
    print(f"\n(1) 生产线的生产效率: {efficiency:.2%}")

    # (2) 瓶颈工序的故障率和修复时间
    print("\n(2) 各工序故障与修复情况分析:")
    print(bottleneck_analysis.to_string(index=False))

    # 分析瓶颈
    if not bottleneck_analysis.empty:
        bottleneck_ws = bottleneck_analysis.loc[bottleneck_analysis['总修复时间(估算)'].idxmax()]
        print(f"\n结论：瓶颈工序是 '{bottleneck_ws['工序']}'，它对生产线的总停机时间贡献最大。")

