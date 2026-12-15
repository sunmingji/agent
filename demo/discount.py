def calc_discount(price, rate):
    """计算折后价：rate 为 0~1 之间的折扣率"""
    return price * (1 - rate)


def average(values):
    total = 0
    for v in values:
        total += v
    return total / len(values)
