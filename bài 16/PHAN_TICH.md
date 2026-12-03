Phân tích và thiết kế: số cách chọn hộp quà
1. Input / Output
Hàm	Đầu vào (kiểu dữ liệu)	Trả về khi hợp lệ	Trả về trong các bẫy
choose_count_v1(n, k)	n: int, k: int	Số nguyên (int), ví dụ 5, 2 -> 10	k == 0 hoặc k == n (n >= 0): 1; k < 0 hoặc k > n: 0; 300, 150: số nguyên lớn (int)
choose_count_v2(n, k)	n: int, k: int	Số nguyên (int), ví dụ 5, 2 -> 10	k == 0 hoặc k == n (n >= 0): 1; k < 0 hoặc k > n: 0; 300, 150: số nguyên lớn (int)
prize_message(n, k)	n: int, k: int	"Có <số cách> cách chọn <k> ô trong <n> ô."	k > n (n > 0): "Không đủ ô: cần chọn <k> ô nhưng chỉ có <n> ô."; n <= 0 hoặc k <= 0: "Dữ liệu trò chơi không hợp lệ."; 40, 20 và 300, 150: xong trong dưới 2 giây
2. Giải pháp 1
Ý tưởng: Đệ quy xét hộp cuối cùng, hoặc chọn hộp đó hoặc không chọn (giảm n đi 1), rồi cộng hai kết quả lại.
Minh họa trên ví dụ ở mục 1: 5 hộp chọn 2 tách thành 4 hộp chọn 1 cộng 4 hộp chọn 2, tính dần tới trường hợp dừng ra 10 cách.
Mã giả:
hàm choose_count_v1(n, k):
    nếu k < 0 hoặc k > n: trả về 0
    nếu k == 0 hoặc k == n: trả về 1
    trả về choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)
Ba câu hỏi kiểm tra (nếu là đệ quy); độ sâu call stack lớn nhất: Cơ sở là k < 0 hoặc k > n trả 0, và k == 0 hoặc k == n trả 1. Phần ghép là cộng hai lời gọi nhỏ hơn. Mỗi lần gọi n giảm 1 nên tiến về cơ sở. Độ sâu call stack lớn nhất là n.
3. Giải pháp 2
Ý tưởng: Đệ quy có ghi nhớ (@lru_cache) theo cặp (n, k) để lưu kết quả đã tính và dùng lại khi gặp lại cặp đó.
Minh họa trên ví dụ ở mục 1: Khi tính 5 hộp chọn 2, gặp lại (3, 1) thì lấy kết quả đã nhớ thay vì tính lại, ra 10 cách.
Mã giả:
@lru_cache
hàm choose_count_v2(n, k):
    nếu k < 0 hoặc k > n: trả về 0
    nếu k == 0 hoặc k == n: trả về 1
    trả về choose_count_v2(n - 1, k - 1) + choose_count_v2(n - 1, k)
Ba câu hỏi kiểm tra (nếu là đệ quy); độ sâu call stack lớn nhất: Cơ sở là k < 0 hoặc k > n trả 0, và k == 0 hoặc k == n trả 1. Phần ghép là cộng hai nhánh nhỏ và lưu kết quả theo (n, k). Mỗi lần gọi n giảm 1 nên tiến về cơ sở. Độ sâu call stack lớn nhất là n.
4. Đo thời gian và số lời gọi
Kích thước	Giải pháp 1 (giây)	Giải pháp 2 (giây)	Số lời gọi GP1	Số lời gọi GP2
n=16, k=8			25738	65
n=18, k=9			97238	82
n=20, k=10			369510	101
n=22, k=11			1411578	122
Phiên bản Python và máy đo:
5. So sánh
Tiêu chí	Giải pháp 1	Giải pháp 2
Thời gian (Big-O)	$O(2^n)$	$O(n \cdot k)$
Bộ nhớ phụ, kể cả call stack (Big-O)	$O(n)$	$O(n \cdot k)$
Kết quả đo	Số lời gọi tăng nhanh khi n tăng, chậm với bản đồ lớn	Số lời gọi ít hơn nhiều, chạy nhanh
Dễ đọc, dễ bảo trì	Ngắn gọn, dễ hiểu	Dễ đọc, thêm @lru_cache vào đệ quy
Phù hợp với bối cảnh	Không đạt 2 giây với 40 chọn 20 và 300 chọn 150	Đạt dưới 2 giây với 300 chọn 150, không dùng số thực
Giải pháp được chọn và lý do: Chọn Giải pháp 2 cho prize_message(n, k) vì chạy nhanh dưới 2 giây với 40 chọn 20 và 300 chọn 150, không RecursionError và giữ nguyên số nguyên lớn.
6. Chạy tay
Bước	Giải pháp 1	Giải pháp 2
1	Gọi (5, 2) -> (4, 1) + (4, 2)	Gọi (5, 2) -> (4, 1) + (4, 2)
2	(4, 1) -> (3, 0) + (3, 1) = 1 + 3 = 4	(4, 1) -> tính (3, 0)=1, (3, 1)=3 = 4
3	(4, 2) -> gọi lại (3, 1) + (3, 2) = 3 + 3 = 6	(4, 2) -> lấy (3, 1)=3 từ cache, tính (3, 2)=3 = 6
4	4 + 6 = 10	4 + 6 = 10
Bài toán con bị tính lặp lại; tổng số lời gọi: (3, 1)  bị tính lặp ở GP1; tổng số lời gọi của GP1 với (5, 2) là 19, còn GP2 chỉ tính mới mỗi trạng thái một lần nhờ cache.