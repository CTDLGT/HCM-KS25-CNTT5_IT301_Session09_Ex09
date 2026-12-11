# Bài 9 · Tính giá hậu tố Tiki

## Đầu vào và đầu ra

| Hàm | Đầu vào | Kết quả |
|---|---|---|
| `evaluate` | Chuỗi công thức hậu tố, mỗi token là số nguyên hoặc một toán tử | Trả số nguyên. Báo `ValueError` khi rỗng, thiếu hoặc thừa số, chia 0 hoặc ký hiệu sai. |
| `price_message` | Chuỗi công thức | Trả chuỗi `Giá: …đ` với dấu phân cách hàng nghìn. Lỗi được đổi thành chuỗi `Lỗi công thức: …`. |

## Chạy tay công thức mẫu

| Token | Stack sau lần xử lý, từ đáy đến đỉnh |
|---|---|
| `500000` | [500000] |
| `500000` | [500000, 500000] |
| `10` | [500000, 500000, 10] |
| `*` | [500000, 5000000] |
| `100` | [500000, 5000000, 100] |
| `/` | [500000, 50000] |
| `-` | [450000] |

Toán hạng phải được đưa lên stack sau nên được lấy ra trước. Nếu đảo thứ tự, `10 3 -` cho −7 thay vì 7, còn `10 3 /` cho 0 thay vì 3. Phép chia dùng `//` để làm tròn xuống. Ví dụ `-10 // 3` là −4. Công thức `(120000 - 15000) * 2` viết thành `120000 15000 - 2 *`, cho 210.000đ.

## Vị trí phát hiện lỗi

- Tách chuỗi xong mà không có token thì báo công thức rỗng.
- Trong vòng lặp, token không khớp số nguyên và không thuộc bốn toán tử thì báo ký hiệu không hợp lệ.
- Gặp toán tử, kiểm tra có đủ hai số trước khi lấy.
- Sau khi lấy đúng hai số, kiểm tra toán hạng phải trước phép chia.
- Hết công thức mà stack còn nhiều hơn một giá trị thì báo thừa số.

## Kiểm thử

| Công thức | Mong đợi | Chạy thực tế |
|---|---|---|
| `10 3 -` | Giá: 7đ | Giá: 7đ |
| `-10 3 /` | Giá: -4đ | Giá: -4đ |
| ` 7 -2 * ` | Giá: -14đ | Giá: -14đ |
| `120000 * 2` | Thiếu số cho phép tính * | Đúng thông báo |
| `120000 2 3 *` | Thừa số, công thức chưa hoàn chỉnh | Đúng thông báo |
| `100000 0 /` | Chia cho 0 | Đúng thông báo |
| `120000 2 x` | Ký hiệu không hợp lệ: x | Đúng thông báo |
| Chỉ có khoảng trắng | Công thức rỗng | Đúng thông báo |
| `120000 15000 - 2 *` | Giá: 210.000đ | Giá: 210.000đ |
| `"1 " + "1 + " * 50000` | 50.001 với 100.001 token | 50.001 |

Chạy `python -B cong_thuc_gia.py` cho đúng chín dòng mẫu. `python -B -m pytest -q -p no:cacheprovider` đạt **8/8 test**.

## Độ phức tạp

Với n token và giả sử chi phí xử lý số nguyên là hằng số, hàm xử lý từng token một lần trong O(n). Stack có thể giữ n số trên đầu vào chỉ toàn số, hoặc xấp xỉ n/2 trên đầu vào hợp lệ có toàn bộ toán hạng đứng trước các toán tử. Cả hai là O(n) bộ nhớ phụ theo số token. `split()` còn giữ toàn bộ token. Nếu độ dài token thay đổi, bước tách chuỗi phụ thuộc tổng số ký tự và phép toán còn phụ thuộc kích thước số nguyên.
