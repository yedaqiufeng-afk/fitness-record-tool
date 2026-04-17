# 说明
# 这是基于ai创建的一个健身记录程序
# !/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
健身记录小程序 - 命令行版
功能：记录训练、查看今日记录、统计数据、体重管理、数据导出
存储：使用JSON文件，无需数据库
作者：AI Assistant
"""

import json
import os
from datetime import datetime

# ============ 配置 ============
# 数据文件路径，保存在程序同目录下
DATA_FILE = "fitness_data.json"


# ============ 数据操作函数 ============

def load_data():
    """
    从JSON文件加载数据
    如果文件不存在，返回空字典
    """
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}


def save_data(data):
    """
    保存数据到JSON文件
    参数：data - 要保存的字典数据
    """
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def get_today():
    """
    获取今天的日期字符串，格式：2024-01-15
    """
    return datetime.now().strftime("%Y-%m-%d")


# ============ 核心功能函数 ============

def add_record():
    """
    添加训练记录
    交互式输入：部位、动作、组数、重量
    """
    print("\n" + "=" * 40)
    print("📝 添加训练记录")
    print("=" * 40)

    # 获取用户输入
    body_part = input("训练部位（如：胸部、背部、腿部）: ").strip()
    if not body_part:
        print("❌ 部位不能为空！")
        return

    exercise = input("具体动作（如：卧推、深蹲）: ").strip()
    if not exercise:
        print("❌ 动作不能为空！")
        return

    # 组数和重量需要是数字，所以要转换
    try:
        sets = int(input("组数: "))
        weight = float(input("重量(kg): "))
    except ValueError:
        print("❌ 组数和重量必须是数字！")
        return

    # 加载现有数据
    data = load_data()
    today = get_today()

    # 如果今天还没有记录，创建一个空列表
    if today not in data:
        data[today] = []

    # 创建记录字典
    record = {
        "部位": body_part,
        "动作": exercise,
        "组数": sets,
        "重量": weight,
        "时间": datetime.now().strftime("%H:%M")
    }

    # 添加到今天的记录中
    data[today].append(record)

    # 保存到文件
    save_data(data)

    print(f"\n✅ 记录成功！{body_part}-{exercise}: {sets}组 x {weight}kg")


def view_today():
    """
    查看今天的所有训练记录
    """
    print("\n" + "=" * 40)
    print("📋 今日训练记录")
    print("=" * 40)

    data = load_data()
    today = get_today()

    # 检查今天是否有记录
    if today not in data or len(data[today]) == 0:
        print("今天还没有训练记录哦，快去锻炼吧！💪")
        return

    # 显示今天的记录
    print(f"\n日期: {today}")
    print("-" * 40)

    total_sets = 0  # 统计总组数

    for i, record in enumerate(data[today], 1):
        print(f"{i}. [{record['部位']}] {record['动作']}")
        print(f"   组数: {record['组数']}组 | 重量: {record['重量']}kg | 时间: {record['时间']}")
        total_sets += record['组数']

    print("-" * 40)
    print(f"今日总计: {len(data[today])} 个动作, {total_sets} 组")


def view_history():
    """
    查看历史记录（最近7天）
    """
    print("\n" + "=" * 40)
    print("📚 历史记录（最近7天）")
    print("=" * 40)

    data = load_data()

    if not data:
        print("还没有任何训练记录！")
        return

    # 按日期排序，取最近7天（排除weight键）
    sorted_dates = sorted([k for k in data.keys() if k != "weight"], reverse=True)[:7]

    if not sorted_dates:
        print("还没有任何训练记录！")
        return

    for date in sorted_dates:
        records = data[date]
        total_sets = sum(r['组数'] for r in records)

        print(f"\n📅 {date}")
        print(f"   动作数: {len(records)} | 总组数: {total_sets}")

        # 显示每个动作
        for r in records:
            print(f"   • {r['部位']}-{r['动作']}: {r['组数']}组 x {r['重量']}kg")


def statistics():
    """
    简单统计功能
    统计：总训练天数、总动作数、最常练的部位
    """
    print("\n" + "=" * 40)
    print("📊 训练统计")
    print("=" * 40)

    data = load_data()

    # 只取训练日期（排除weight）
    training_dates = [k for k in data.keys() if k != "weight"]

    if not training_dates:
        print("还没有数据可以统计！")
        return

    # 1. 总训练天数
    total_days = len(training_dates)

    # 2. 总动作数和总组数
    total_exercises = 0
    total_sets = 0
    body_part_count = {}  # 用于统计各部位训练次数

    for date in training_dates:
        records = data[date]
        total_exercises += len(records)
        for r in records:
            total_sets += r['组数']
            # 统计部位
            part = r['部位']
            if part not in body_part_count:
                body_part_count[part] = 0
            body_part_count[part] += r['组数']

    # 3. 找出最常练的部位
    favorite_part = max(body_part_count, key=body_part_count.get)

    # 显示统计结果
    print(f"\n💪 总训练天数: {total_days} 天")
    print(f"🏋️ 总动作数: {total_exercises} 个")
    print(f"📈 总组数: {total_sets} 组")
    print(f"⭐ 最常练部位: {favorite_part} ({body_part_count[favorite_part]}组)")

    # 显示各部位分布
    print(f"\n📋 各部位训练组数分布:")
    for part, count in sorted(body_part_count.items(), key=lambda x: x[1], reverse=True):
        bar = "█" * (count // 2)  # 简单的条形图
        print(f"   {part}: {bar} {count}组")


def delete_record():
    """
    删除今天的某条记录
    """
    print("\n" + "=" * 40)
    print("🗑️ 删除记录")
    print("=" * 40)

    data = load_data()
    today = get_today()

    if today not in data or len(data[today]) == 0:
        print("今天没有记录可以删除！")
        return

    # 显示今天的记录
    print(f"\n今天的记录:")
    for i, record in enumerate(data[today], 1):
        print(f"{i}. [{record['部位']}] {record['动作']} - {record['组数']}组 x {record['重量']}kg")

    # 选择要删除的
    try:
        choice = int(input("\n要删除第几条记录？(0取消): "))
        if choice == 0:
            print("已取消")
            return
        if choice < 1 or choice > len(data[today]):
            print("❌ 无效的编号！")
            return

        # 删除记录
        deleted = data[today].pop(choice - 1)

        # 如果今天没有记录了，删除这一天的key
        if len(data[today]) == 0:
            del data[today]

        save_data(data)
        print(f"✅ 已删除: [{deleted['部位']}] {deleted['动作']}")

    except ValueError:
        print("❌ 请输入数字！")


# ============ 新增功能：体重管理 ============

def add_weight():
    """
    记录今日体重
    """
    print("\n" + "=" * 40)
    print("⚖️ 记录体重")
    print("=" * 40)

    try:
        weight = float(input("请输入今日体重(kg): "))
    except ValueError:
        print("❌ 体重必须是数字！")
        return

    data = load_data()
    today = get_today()

    # 初始化体重数据
    if "weight" not in data:
        data["weight"] = {}

    data["weight"][today] = weight
    save_data(data)
    print(f"✅ 体重记录成功：{weight}kg")


def view_weight_history():
    """
    查看体重历史记录
    """
    print("\n" + "=" * 40)
    print("📉 体重历史记录")
    print("=" * 40)

    data = load_data()

    if "weight" not in data or not data["weight"]:
        print("还没有体重记录！")
        return

    # 按日期排序
    sorted_dates = sorted(data["weight"].keys(), reverse=True)

    print("\n日期       体重(kg)")
    print("-" * 20)
    for date in sorted_dates:
        print(f"{date}   {data['weight'][date]}kg")


# ============ 新增功能：数据导出 ============

def export_all_data():
    """
    导出所有训练和体重数据为TXT文件
    """
    print("\n" + "=" * 40)
    print("📤 导出所有数据")
    print("=" * 40)

    data = load_data()

    # 检查是否有数据
    has_training = any(k for k in data.keys() if k != "weight")
    has_weight = "weight" in data and data["weight"]

    if not has_training and not has_weight:
        print("没有数据可以导出！")
        return

    filename = f"健身数据完整备份_{get_today()}.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write("===== 健身数据完整备份 =====\n")
        f.write(f"导出日期：{get_today()}\n\n")

        # 导出训练记录
        if has_training:
            f.write("【训练记录】\n")
            for date, records in sorted(data.items()):
                if date == "weight":
                    continue
                f.write(f"\n📅 {date}\n")
                for r in records:
                    f.write(f"  • {r['部位']}-{r['动作']}: {r['组数']}组 x {r['重量']}kg ({r['时间']})\n")

        # 导出体重记录
        if has_weight:
            f.write("\n\n【体重记录】\n")
            for date, weight in sorted(data["weight"].items()):
                f.write(f"  {date}: {weight}kg\n")

    print(f"✅ 数据已导出到：{os.path.abspath(filename)}")


# ============ 新增功能：按日期查询 ============

def query_by_date():
    """
    按指定日期查询训练记录
    """
    print("\n" + "=" * 40)
    print("🔍 按日期查询记录")
    print("=" * 40)

    date = input("请输入要查询的日期（格式：2024-01-15）: ").strip()

    # 简单的日期格式检查
    if len(date) != 10 or date[4] != '-' or date[7] != '-':
        print("❌ 日期格式错误！请使用 2024-01-15 格式")
        return

    data = load_data()

    if date not in data or date == "weight":
        print(f"❌ {date} 没有训练记录！")
        return

    print(f"\n📅 {date} 的训练记录：")
    print("-" * 40)

    total_sets = 0
    for i, record in enumerate(data[date], 1):
        print(f"{i}. [{record['部位']}] {record['动作']}")
        print(f"   组数: {record['组数']}组 | 重量: {record['重量']}kg | 时间: {record['时间']}")
        total_sets += record['组数']

    print("-" * 40)
    print(f"总计: {len(data[date])} 个动作, {total_sets} 组")


# ============ 主程序 ============

def show_menu():
    """
    显示主菜单
    """
    print("\n" + "=" * 40)
    print("💪 健身记录小程序")
    print("=" * 40)
    print("1. 📝 添加训练记录")
    print("2. 📋 查看今日记录")
    print("3. 📚 查看历史记录")
    print("4. 📊 训练统计")
    print("5. 🗑️ 删除记录")
    print("6. ⚖️ 记录体重")
    print("7. 📉 查看体重历史")
    print("8. 📤 导出所有数据")
    print("9. 🔍 按日期查询记录")
    print("0. 🚪 退出程序")
    print("=" * 40)


def main():
    """
    主函数 - 程序入口
    """
    print("\n欢迎使用健身记录小程序！💪")
    print("数据保存在:", os.path.abspath(DATA_FILE))

    while True:
        show_menu()
        choice = input("请选择功能 (0-9): ").strip()

        if choice == "1":
            add_record()
        elif choice == "2":
            view_today()
        elif choice == "3":
            view_history()
        elif choice == "4":
            statistics()
        elif choice == "5":
            delete_record()
        elif choice == "6":
            add_weight()
        elif choice == "7":
            view_weight_history()
        elif choice == "8":
            export_all_data()
        elif choice == "9":
            query_by_date()
        elif choice == "0":
            print("\n感谢使用，坚持锻炼，加油！💪\n")
            break
        else:
            print("❌ 无效的选择，请重新输入！")


# ============ 程序启动 ============
# 当直接运行这个文件时，执行main()函数
if __name__ == "__main__":
    main()