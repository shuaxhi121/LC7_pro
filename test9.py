# calc_dsc_drop.py
# 用于计算 DSC 相对于 clean DSC 的性能下降率
# 公式：
# Drop(%) = (DSC_clean - DSC_current) / DSC_clean * 100

def calc_drop_rate(dsc_clean: float, dsc_values: list[float]) -> list[float]:
    if dsc_clean <= 0:
        raise ValueError("DSC(clean) 必须大于 0。")

    drop_rates = []
    for value in dsc_values:
        drop = (dsc_clean - value) / dsc_clean * 100
        drop_rates.append(drop)
    return drop_rates


if __name__ == "__main__":
    # 指定 clean 的 DSC
    dsc_clean = 0.8909

    # 需要计算下降率的 DSC 集合
    dsc_list = [
        0.7885,
    ]

    # 计算
    drop_results = calc_drop_rate(dsc_clean, dsc_list)

    # 输出结果（百分比，保留两位小数）
    print(f"DSC(clean) = {dsc_clean:.4f}\n")
    for i, (dsc, drop) in enumerate(zip(dsc_list, drop_results), start=1):
        print(f"第{i}个值: DSC = {dsc:.4f} -> 性能下降率 = {drop:.2f}%")