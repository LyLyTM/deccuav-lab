# deccuav-lab

Kiểm chứng định lượng headline của paper *How Collision-Aware Multi-UAV
Coordination Influences Operational Performance* (Liu, Qin, Pournaras,
arXiv:2612.48270, nộp 30/12/2026), chỉ từ abstract chính thức — không
chạy hệ gốc.

Abstract: DECC-UAV đưa nhận biết va chạm vào phân bổ nhiệm vụ phi tập
trung trước khi cất cánh (mỗi UAV sinh nhiều tuyến thay thế ghi vị trí
theo khe thời gian, học tập thể phi tập trung chọn tuyến, khớp tổng
chiếm dụng không gian-thời gian với yêu cầu cảm biến). Mô phỏng 128 UAV:
va chạm tiềm năng giảm **69,1%**, năng lượng giảm **16,9%** so với
baseline không nhận biết va chạm, hiệu quả cảm biến chỉ giảm **2,7%**.
Thí nghiệm ngoài trời 4 UAV thật được báo định tính (an toàn hơn, ít
năng lượng hơn, chi phí cảm biến nhỏ) — không con số nào. Abstract
không in số va chạm/năng lượng/hiệu quả cảm biến tuyệt đối, định nghĩa
"va chạm tiềm năng" và "hiệu quả cảm biến", số lượt chạy/seed, CI, hay
cách gộp qua các kịch bản.

## Phát hiện chính

- **Số tuyệt đối trống**: baseline 10 va chạm tiềm năng còn 3,09;
  baseline 10.000 còn 3.090 — cùng headline −69,1%, ý nghĩa vận hành
  khác nhau hoàn toàn. Baseline nguyên nhỏ nhất khớp −69,1% làm tròn
  một thập phân là 55 → 17.
- **Đánh đổi rất đẹp trên giấy**: mỗi 1% hiệu quả cảm biến mất đổi
  −25,59% va chạm tiềm năng và −6,26% năng lượng. Trên mỗi đơn vị năng
  lượng, cảm biến là 0,973/0,831 = **1,1709× (+17,09%)** và va chạm
  0,309/0,831 = 0,3718× — nhưng chỉ đúng nếu "hiệu quả cảm biến" không
  phải đã là cảm biến/năng lượng.
- **Định nghĩa "hiệu quả cảm biến" lật kết luận**: nếu hiệu quả đã là
  cảm biến trên năng lượng thì tổng cảm biến còn 0,973×0,831 = 80,86%,
  tức giảm **19,14%** chứ không phải 2,7%. Ngược lại, tái đầu tư năng
  lượng tiết kiệm vào thời gian bay cho 1/0,831 = 1,2034× thời gian và
  cảm biến ròng 1,1709× nếu cảm biến tỉ lệ với thời gian — abstract
  không nói ngân sách năng lượng có được giữ nguyên khi đo hay không.
- **"Giảm 2,7%" hai cách đọc**: baseline hiệu quả 50% → 48,65% (tương
  đối) hay 47,30% (điểm phần trăm); baseline 20% → 19,46% hay 17,30%
  (−13,5% tương đối). Chênh lệch lớn nhất đúng ở baseline thấp.
- **4 UAV thật không kiểm chứng được con số 128 UAV**: số cặp UAV là
  8.128 so với 6, chênh 1.354,7×; va chạm tiềm năng là hiện tượng theo
  cặp nên thí nghiệm 4 UAV gần như không có mật độ để đo mức giảm
  69,1%, và abstract cũng không in số nào cho thí nghiệm này.
- **Baseline là baseline ngây thơ**: so với baseline mạnh hơn đã ở 50%
  mức va chạm của baseline ngây thơ, DECC chỉ còn giảm 38,2%
  (0,309/0,5 = 0,618×); hòa vốn ở 30,9%; baseline mạnh ở 20% thì DECC
  thua 54,5%. "Va chạm tiềm năng" cũng không phải va chạm thật: tránh
  né phản ứng lúc bay có thể đưa va chạm thật về 0 ở cả hai phía.
- **n trống**: z Poisson minh họa theo tổng va chạm tiềm năng baseline
  N là 1,91 / 4,27 / 6,04 / 19,10 tại N = 10/50/100/1.000 — không có
  N, số lượt chạy hay seed thì không tách được nhiễu. Cách gộp cũng
  trống: hai kịch bản giảm 90% và 48,2% cho trung bình tỉ lệ 69,1%
  nhưng pooled là 86,20% hay 52,00% tùy trọng số baseline.

## Chạy

```bash
python3 -m unittest -v   # 12 test, Fraction chính xác
python3 benchmark.py     # 11 bảng kiểm chứng
```

Thư viện chuẩn thuần, không phụ thuộc ngoài.

## English summary

Quantitative audit of the DECC-UAV headline (arXiv:2612.48270) from the
official abstract only: 128 simulated UAVs, potential collisions
−69.1%, energy −16.9%, sensing efficiency −2.7% vs a collision-unaware
baseline; the 4-UAV field experiment is reported only qualitatively.
Exact Fraction arithmetic shows the absolute counts are unconstrained
(10→3.09 vs 10,000→3,090), sensing per unit energy is 1.1709× only if
"sensing efficiency" is not already per-energy (otherwise total sensing
falls 19.14%), the 4-UAV test covers 6 UAV pairs vs 8,128 at scale, and
the gain vanishes against a baseline already at 30.9% of the naive
collision level.
