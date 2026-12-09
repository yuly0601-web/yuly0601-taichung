# 作業編號：HW11
# 姓名：尤瑞德
# 學號：D1483979

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# 原始資料
records = [
    {"id": f"{student_id}-R1", "visits": 40 + S, "raw_orders": str(4 + S % 3)},
    {"id": f"{student_id}-R2", "visits": 20 + S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30 + S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10 + S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10 + S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,      "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,      "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10 + S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10 + S, "raw_orders": str(2 + S % 2)},
]

# 測試一
print("\n學號", student_id, "測試一", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    rid = record["id"]
    visits = record["visits"]
    raw = record["raw_orders"]

    if raw is None:
        counts["缺漏"] += 1
        print(rid, "缺漏", "兌換次數:", None, "單筆轉換率:", None)
    else:
        try:
            orders = int(raw)
        except ValueError:
            counts["格式錯誤"] += 1
            print(rid, "格式錯誤", "兌換次數:", None, "單筆轉換率:", None)
        else:
            if not (0 <= orders <= visits):
                counts["範圍錯誤"] += 1
                print(rid, "範圍錯誤", "兌換次數:", None, "單筆轉換率:", None)
            else:
                counts["有效"] += 1
                total_visits += visits
                total_orders += orders
                if visits == 0:
                    rate = None
                else:
                    rate = orders / visits
                print(rid, "有效", "兌換次數:", orders, "單筆轉換率:", rate)

overall_rate = total_orders / total_visits if total_visits > 0 else None
print("各類筆數:", counts, "合計:", sum(counts.values()))
print("有效總到站人次:", total_visits, "有效總兌換次數:", total_orders, "加總轉換率:", overall_rate)

# 測試二
records[5]["visits"] = 3
print("\n學號", student_id, "測試二", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    rid = record["id"]
    visits = record["visits"]
    raw = record["raw_orders"]

    if raw is None:
        counts["缺漏"] += 1
        print(rid, "缺漏", "兌換次數:", None, "單筆轉換率:", None)
    else:
        try:
            orders = int(raw)
        except ValueError:
            counts["格式錯誤"] += 1
            print(rid, "格式錯誤", "兌換次數:", None, "單筆轉換率:", None)
        else:
            if not (0 <= orders <= visits):
                counts["範圍錯誤"] += 1
                print(rid, "範圍錯誤", "兌換次數:", None, "單筆轉換率:", None)
            else:
                counts["有效"] += 1
                total_visits += visits
                total_orders += orders
                if visits == 0:
                    rate = None
                else:
                    rate = orders / visits
                print(rid, "有效", "兌換次數:", orders, "單筆轉換率:", rate)

overall_rate = total_orders / total_visits if total_visits > 0 else None
print("各類筆數:", counts, "合計:", sum(counts.values()))
print("有效總到站人次:", total_visits, "有效總兌換次數:", total_orders, "加總轉換率:", overall_rate)