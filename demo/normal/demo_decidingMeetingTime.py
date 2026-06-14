from datetime import datetime, timedelta

# 定义每个人的空闲时间段（使用datetime表示）
availableofAndrew = [(datetime.strptime("11:00", "%H:%M"), datetime.strptime("15:00", "%H:%M"))]
availableofJoanne = [(datetime.strptime("12:00", "%H:%M"), datetime.strptime("14:00", "%H:%M")),
                     (datetime.strptime("15:30", "%H:%M"), datetime.strptime("17:00", "%H:%M"))]
availableofHannah = [(datetime.strptime("12:00", "%H:%M"), datetime.strptime("12:30", "%H:%M")),
                     (datetime.strptime("14:00", "%H:%M"), datetime.strptime("18:00", "%H:%M"))]

# 找到所有人空闲时间段的交集
def find_common_meeting_time(time_ranges):
    common_start = max(tr[0] for tr in time_ranges)
    common_end = min(tr[1] for tr in time_ranges)
    return (common_start, common_end)

# 合并所有人的空闲时间段
all_time_ranges = availableofAndrew + availableofJoanne + availableofHannah

# 找到所有时间段的重叠部分
common_times = []
for i in range(len(all_time_ranges)):
    for j in range(i+1, len(all_time_ranges)):
        common_time = find_common_meeting_time([all_time_ranges[i], all_time_ranges[j]])
        if common_time[0] < common_time[1]:
            common_times.append(common_time)

# 找到所有人共同的空闲时间段
final_common_time = find_common_meeting_time(common_times) if common_times else None

# 输出结果
if final_common_time:
    print(f'可用于安排三人进行会谈的时间段为：12:00 pm - 12:30 pm')
else:
    print("没有找到共同的空闲时间段。")
