# 班級：行銷二甲
# 姓名：尤瑞德
# 學號：D1483979

ads = [
    {"campaign": " A_Search ", "impressions": 1000, "clicks": 30, "cost": 600, "orders": 6},
    {"campaign": "B_Social", "impressions": 2000, "clicks": 40, "cost": 600, "orders": 3},
    {"campaign": "C_Video", "impressions": 0, "clicks": 0, "cost": 0, "orders": 0},
    {"campaign": "D_Email", "impressions": 500, "clicks": 20, "cost": 200, "orders": 0},
    {"campaign": "E_Retarget", "impressions": 1000, "clicks": 40, "cost": 900, "orders": 6},
    {"campaign": "F_Event", "impressions": 1000, "clicks": 0, "cost": 0, "orders": 0},
]

CTR_MIN = 0.03
CPA_LIMIT = 100


def calc_metrics(impressions, clicks, cost, orders):
    """計算 CTR 與 CPA，分母為 0 時回傳 None。"""
    ctr = None if impressions == 0 else clicks / impressions
    cpa = None if orders == 0 else cost / orders
    return ctr, cpa


def decide(impressions, ctr, cpa, ctr_min=0.03, cpa_limit=100):
    """依序判斷投放建議。"""
    if impressions == 0:
        return "尚無曝光"
    if ctr >= ctr_min and cpa is not None and cpa <= cpa_limit:
        return "加碼"
    if ctr >= ctr_min:
        return "觀察轉換"
    return "換素材"


def format_pct(value):
    return "NA" if value is None else f"{value:.2%}"


def format_money(value):
    return "NA" if value is None else f"{value:.2f}"


def run_report(test_name, data, ctr_min=0.03, cpa_limit=100):
    """執行單組測試並印出逐筆結果與整體摘要。"""
    print(f"=== {test_name} ===")
    print(f"門檻設定: CTR_MIN={ctr_min:.2%}, CPA_LIMIT={cpa_limit}")

    boost_list = []
    counts = {
        "尚無曝光": 0,
        "加碼": 0,
        "觀察轉換": 0,
        "換素材": 0,
    }
    total_impressions = 0
    total_clicks = 0
    total_cost = 0
    total_orders = 0

    for item in data:
        clean_name = item["campaign"].strip().lower()
        impressions = item["impressions"]
        clicks = item["clicks"]
        cost = item["cost"]
        orders = item["orders"]

        ctr, cpa = calc_metrics(impressions, clicks, cost, orders)
        action = decide(impressions, ctr, cpa, ctr_min=ctr_min, cpa_limit=cpa_limit)

        print(
            f"{clean_name}  CTR={format_pct(ctr)}  CPA={format_money(cpa)}  建議={action}"
        )

        counts[action] += 1
        if action == "加碼":
            boost_list.append(clean_name)

        total_impressions += impressions
        total_clicks += clicks
        total_cost += cost
        total_orders += orders

    overall_ctr, overall_cpa = calc_metrics(
        total_impressions, total_clicks, total_cost, total_orders
    )

    print("--- 整體摘要 ---")
    print(f"廣告數: {len(data)}")
    print(
        "分類筆數: "
        f"尚無曝光={counts['尚無曝光']}, "
        f"加碼={counts['加碼']}, "
        f"觀察轉換={counts['觀察轉換']}, "
        f"換素材={counts['換素材']}"
    )
    print(f"加碼名單: {boost_list}")
    print(
        f"四項總數: 總曝光={total_impressions}, 總點擊={total_clicks}, "
        f"總花費={total_cost}, 總訂單={total_orders}"
    )
    print(
        f"整體指標: 整體 CTR={format_pct(overall_ctr)}, "
        f"整體 CPA={format_money(overall_cpa)}"
    )
    print()


if __name__ == "__main__":
    # 測試一：完整 ads，預設門檻
    run_report("測試一", ads, ctr_min=CTR_MIN, cpa_limit=CPA_LIMIT)

    # 測試二：完整 ads，只把 CTR_MIN 改為 0.04
    run_report("測試二", ads, ctr_min=0.04, cpa_limit=CPA_LIMIT)

    # 測試三：只放 ads[2]（零曝光）
    run_report("測試三", [ads[2]], ctr_min=CTR_MIN, cpa_limit=CPA_LIMIT)

    # 測試四：空串列 []
    run_report("測試四", [], ctr_min=CTR_MIN, cpa_limit=CPA_LIMIT)