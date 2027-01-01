"""In các bảng kiểm chứng headline DECC-UAV. Chạy: python3 benchmark.py"""
from fractions import Fraction as F

import deccuav_lab as d


def pct(x):
    return f"{float(x) * 100:.2f}%"


print("== 1. Số tuyệt đối trống ==")
for base in (10, 100, 1000, 10000):
    print(f"va chạm tiềm năng baseline {base}: còn {float(d.absolute_after(base, d.COLLISION_CUT)):.2f}")

print("\n== 2. Đánh đổi theo mỗi 1% cảm biến mất ==")
c, e = d.tradeoff_per_sensing_point()
print(f"va chạm -{float(c):.2f}% và năng lượng -{float(e):.2f}% cho mỗi 1% hiệu quả cảm biến")

print("\n== 3. Trên mỗi đơn vị năng lượng ==")
s, col = d.per_energy_ratios()
print(f"cảm biến/năng lượng {float(s):.4f}x ({pct(s - 1)}), va chạm/năng lượng {float(col):.4f}x")

print("\n== 4. 'Giảm 2,7%' hai cách đọc ==")
for base in (20, 50, 90):
    rel, pts = d.sensing_two_readings(base)
    print(f"baseline {base}%: tương đối -> {float(rel):.2f}%, điểm % -> {float(pts):.2f}%")

print("\n== 5. Nếu hiệu quả cảm biến đã là cảm biến/năng lượng ==")
tot = d.total_sensing_if_efficiency_is_per_energy()
print(f"tổng cảm biến còn {pct(tot)} (giảm {pct(1 - tot)}), không phải giảm 2,7%")

print("\n== 6. Tái đầu tư năng lượng tiết kiệm ==")
t, s = d.reinvest_saved_energy()
print(f"thời gian bay {float(t):.4f}x, cảm biến ròng {float(s):.4f}x nếu tỉ lệ với thời gian")

print("\n== 7. Quy mô 128 UAV mô phỏng vs 4 UAV thật ==")
print(f"cặp UAV: {d.pairs(128)} vs {d.pairs(4)}, tỉ lệ {float(d.pair_ratio()):.1f}x")

print("\n== 8. Baseline nguyên nhỏ nhất khớp -69,1% ==")
b, r = d.smallest_integer_baseline(d.COLLISION_CUT)
print(f"baseline {b} va chạm tiềm năng -> còn {r} (giảm {float(F(b-r,b)*100):.3f}%)")

print("\n== 9. So với baseline mạnh hơn không được so ==")
for f in (F(1, 2), F(309, 1000), F(1, 5)):
    print(f"baseline mạnh ở {pct(f)} mức ngây thơ: DECC/mạnh = {float(d.vs_stronger_baseline(f, d.COLLISION_CUT)):.3f}x")

print("\n== 10. n trống: z Poisson minh họa theo tổng va chạm baseline ==")
for n in (10, 50, 100, 1000):
    print(f"N={n}: z={d.poisson_z(n):.2f}")

print("\n== 11. Trung bình tỉ lệ vs pooled ==")
m, a, bb = d.pooled_vs_mean_of_ratios()
print(f"mean tỉ lệ {pct(m)}, pooled trọng số A {pct(a)}, pooled trọng số B {pct(bb)}")
