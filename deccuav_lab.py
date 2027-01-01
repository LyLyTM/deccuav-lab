"""Kiểm chứng định lượng headline DECC-UAV (arXiv:2612.48270) từ abstract.

Mọi phép tính dùng Fraction để kết quả chính xác tuyệt đối với các con số
đã in: 128 UAV mô phỏng, va chạm tiềm năng -69,1%, năng lượng -16,9%,
hiệu quả cảm biến -2,7% so với baseline không nhận biết va chạm;
4 UAV thật ngoài trời chỉ báo định tính.
"""
from fractions import Fraction as F

COLLISION_CUT = F(691, 1000)
ENERGY_CUT = F(169, 1000)
SENSING_CUT = F(27, 1000)
N_SIM = 128
N_FIELD = 4


def remaining(cut):
    """Phần còn lại sau khi giảm `cut` (tỉ lệ tương đối)."""
    return 1 - cut


def absolute_after(baseline, cut):
    return F(baseline) * remaining(cut)


def tradeoff_per_sensing_point():
    """Mức giảm va chạm / năng lượng ứng với mỗi 1% hiệu quả cảm biến mất."""
    return COLLISION_CUT / SENSING_CUT, ENERGY_CUT / SENSING_CUT


def per_energy_ratios():
    """Tỉ lệ trên mỗi đơn vị năng lượng, đọc headline theo nghĩa tương đối."""
    sensing_per_energy = remaining(SENSING_CUT) / remaining(ENERGY_CUT)
    collisions_per_energy = remaining(COLLISION_CUT) / remaining(ENERGY_CUT)
    return sensing_per_energy, collisions_per_energy


def sensing_two_readings(baseline_pct):
    """'Giảm 2,7%' khi hiệu quả cảm biến là một tỉ lệ phần trăm.

    Trả về (đọc tương đối, đọc điểm phần trăm) theo đơn vị %.
    """
    b = F(baseline_pct)
    return b * remaining(SENSING_CUT), b - F(27, 10)


def total_sensing_if_efficiency_is_per_energy():
    """Nếu 'hiệu quả cảm biến' đã là cảm biến/năng lượng thì tổng cảm biến
    = hiệu quả x năng lượng, không phải chỉ -2,7%."""
    return remaining(SENSING_CUT) * remaining(ENERGY_CUT)


def reinvest_saved_energy():
    """Tái đầu tư năng lượng tiết kiệm vào thời gian bay/cảm biến:
    hệ số thời gian và cảm biến ròng nếu cảm biến tỉ lệ với thời gian."""
    time_factor = 1 / remaining(ENERGY_CUT)
    return time_factor, remaining(SENSING_CUT) * time_factor


def pairs(n):
    return n * (n - 1) // 2


def pair_ratio():
    return F(pairs(N_SIM), pairs(N_FIELD))


def smallest_integer_baseline(cut, limit=100000):
    """Baseline nguyên nhỏ nhất B sao cho tồn tại số nguyên còn lại R với
    (B-R)/B làm tròn 1 chữ số thập phân phần trăm bằng cut đã in."""
    target = cut * 1000  # phần nghìn của phần trăm, vd 691
    for b in range(1, limit + 1):
        # R nguyên: cut in [target/1000 - 1/2000, target/1000 + 1/2000)
        lo = b * (1 - (target * 2 + 1) / 2000)  # R > lo (biên trên loại trừ)
        hi = b * (1 - (target * 2 - 1) / 2000)  # R <= hi
        r = int(hi)
        if r >= 0 and F(r) > lo and r <= b:
            return b, r
    return None


def vs_stronger_baseline(stronger_fraction, cut):
    """DECC so với baseline mạnh hơn mà headline không so: baseline mạnh
    đã ở mức `stronger_fraction` của baseline ngây thơ. Trả tỉ lệ DECC/mạnh."""
    return remaining(cut) / F(stronger_fraction)


def poisson_z(total_baseline_collisions):
    """z minh họa nếu tổng va chạm tiềm năng baseline là N sự kiện Poisson
    độc lập và DECC còn 0,309N: z = (N-0,309N)/sqrt(N+0,309N)."""
    import math
    n = float(total_baseline_collisions)
    return (n - 0.309 * n) / math.sqrt(n + 0.309 * n)


def pooled_vs_mean_of_ratios():
    """Đồ chơi: hai kịch bản cùng giảm trung bình 69,1% theo tỉ lệ
    (90% và 48,2%) nhưng pooled khác nhau tùy trọng số baseline."""
    # kịch bản A baseline 1000 còn 100 (-90%), B baseline 100 còn 51,8 (-48,2%)
    pooled_a = 1 - (F(100) + F(518, 10)) / 1100
    # đảo trọng số: A baseline 100 còn 10, B baseline 1000 còn 518
    pooled_b = 1 - F(10 + 518) / 1100
    mean_ratio = (F(9, 10) + F(482, 1000)) / 2
    return mean_ratio, pooled_a, pooled_b
