# 作業編號：HW11
# 姓名：尤瑞德
# 學號：D1483979

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# 原始資料
N = 100 + S
CPA_LIMIT = 80 + S
CTR_MIN = 0.02
ads = [
    {"id": f"{student_id}-A", "impressions": 0,       "clicks": 0,           "spend": 0,                         "orders": 0},
    {"id": f"{student_id}-B", "impressions": 100 * N, "clicks": 2 * N,       "spend": CPA_LIMIT,                 "orders": 0},
    {"id": f"{student_id}-C", "impressions": 100 * N, "clicks": 2 * N,       "spend": 2 * CPA_LIMIT,             "orders": 2},
    {"id": f"{student_id}-D", "impressions": 100 * N, "clicks": N * (1 + S % 2), "spend": CPA_LIMIT,             "orders": 2},
    {"id": f"{student_id}-E", "impressions": 100 * N, "clicks": 3 * N,       "spend": 2 * CPA_LIMIT + 2 * (S % 3 - 1), "orders": 2},
]

# 測試一
print("\n學號", student_id, "測試一", "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)
for ad in ads:
    if ad["impressions"] == 0:
        ctr = None
        cpa = None
        decision = "尚無曝光"
    else:
        ctr = ad["clicks"] / ad["impressions"]
        if ad["orders"] > 0:
            cpa = ad["spend"] / ad["orders"]
        else:
            cpa = None

        if ctr >= CTR_MIN and ad["orders"] > 0 and cpa <= CPA_LIMIT:
            decision = "加碼"
        elif ctr >= CTR_MIN:
            decision = "改落地頁"
        else:
            decision = "換素材"
    print(ad["id"], "CTR:", ctr, "CPA:", cpa, "決策:", decision)

# 測試二
CTR_MIN = 0.025
print("\n學號", student_id, "測試二", "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)
for ad in ads:
    if ad["impressions"] == 0:
        ctr = None
        cpa = None
        decision = "尚無曝光"
    else:
        ctr = ad["clicks"] / ad["impressions"]
        if ad["orders"] > 0:
            cpa = ad["spend"] / ad["orders"]
        else:
            cpa = None

        if ctr >= CTR_MIN and ad["orders"] > 0 and cpa <= CPA_LIMIT:
            decision = "加碼"
        elif ctr >= CTR_MIN:
            decision = "改落地頁"
        else:
            decision = "換素材"
    print(ad["id"], "CTR:", ctr, "CPA:", cpa, "決策:", decision)