# Phân tích và thiết kế: lịch sử "Nghe gần đây"

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `record(code, title)` | `code`: `str`, `title`: `str` | `"Đã ghi: MÃ_BÀI - TÊN_BÀI"` (`str`) | - Đã ở đầu danh sách: `"Bài MÃ_BÀI đang ở đầu lịch sử."`<br>- Đã có ở giữa/cuối: `"Đã đưa lên đầu: MÃ_BÀI - TÊN_BÀI"`<br>- Vượt quá `limit`: `"Đã ghi: MÃ_BÀI - TÊN_BÀI (bỏ bài cũ nhất: MÃ_CŨ - TÊN_CŨ)"` |
| `remove_song(code)` | `code`: `str` | `"Đã xóa khỏi lịch sử: MÃ_BÀI - TÊN_BÀI"` (`str`) | - Không tìm thấy mã bài: `"Không tìm thấy bài MÃ_BÀI trong lịch sử."` |
| `to_lines()` | Không có (`self`) | `list[str]` đánh số từ `1.` theo chiều từ mới nhất (`head`) đến cũ nhất (`tail`) | - Danh sách rỗng: `["Chưa có lịch sử nghe."]` |
| `to_lines_oldest_first()` | Không có (`self`) | `list[str]` đánh số từ `1.` theo chiều từ cũ nhất (`tail`) đến mới nhất (`head`) | - Danh sách rỗng: `["Chưa có lịch sử nghe."]` |

## 2. Giải pháp

Cách tổ chức mã để không lặp các đoạn sửa liên kết:
* Chuẩn hóa dữ liệu ngay đầu hàm bằng `.strip().upper()` cho `code` và `.strip()` cho `title` để tránh trùng lặp do khác khoảng trắng hoặc chữ hoa/thường.
* Khi gỡ một `node` bất kỳ (trong cả `record` khi đưa bài cũ lên đầu và `remove_song` khi xóa bài), thay vì chia 4 nhánh riêng biệt, chỉ dùng 2 khối kiểm tra độc lập cho chiều trước (`tmp.prev`) và chiều sau (`tmp.next`) để tự động bao phủ cả 4 vị trí.

Hình vẽ bốn trường hợp gỡ node và các liên kết phải sửa:

```text
1. Node ở đầu (tmp == head, tmp.prev == None):
   [head/tmp] <-> [B] <-> [C]   ===>   [head/B] <-> [C]  (head.prev = None)

2. Node ở giữa (tmp.prev != None, tmp.next != None):
   [A] <-> [tmp] <-> [B]        ===>   [A] <-> [B]

3. Node ở cuối (tmp == tail, tmp.next == None):
   [A] <-> [B] <-> [tail/tmp]   ===>   [A] <-> [tail/B]  (tail.next = None)

4. Node duy nhất (tmp == head == tail):
   [head/tail/tmp]              ===>   head = None, tail = None

| Trường hợp | Liên kết phải sửa |
|---|---|
| Node ở đầu | Cập nhật head = tmp.next, đặt head.prev = None|
| Node ở giữa | Nối thẳng hai node liền kề: tmp.prev.next = tmp.next và tmp.next.prev = tmp.prev|
| Node ở cuối | Cập nhật tail = tmp.prev, đặt tail.next = None|
| Node duy nhất | Cập nhật cả hai con trỏ đầu và cuối về rỗng: head = None và tail = None|

## 3. Mã giả của record (đủ bốn nhánh)
ÀM record(code, title):
    clean_code <- chuẩn hóa code (xóa khoảng trắng hai đầu, viết hoa)
    song_str <- ghép chuỗi "clean_code - title (đã xóa khoảng trắng)"

    // Nhánh 1: Bài vừa nghe đã nằm ngay ở đầu danh sách
    NẾU head != None VÀ mã bài tại head == clean_code:
        TRẢ VỀ "Bài {clean_code} đang ở đầu lịch sử."

    // Kiểm tra xem bài hát đã tồn tại ở các vị trí sau head chưa
    exists <- False
    duyệt tmp từ head đến cuối danh sách:
        NẾU mã bài tại tmp == clean_code:
            exists <- True
            gỡ tmp khỏi vị trí hiện tại (cập nhật liên kết prev/next, head/tail)
            size <- size - 1
            DỪNG vòng lặp

    // Chèn node mới lên đầu danh sách (head)
    new_node <- tạo Node(song_str)
    NẾU head == None:
        head <- tail <- new_node
    NGƯỢC LẠI:
        new_node.next <- head
        head.prev <- new_node
        head <- new_node
    size <- size + 1

    // Nhánh 2: Bài hát đã tồn tại ở giữa/cuối và vừa được đưa lên đầu
    NẾU exists == True:
        TRẢ VỀ "Đã đưa lên đầu: {song_str}"

    // Nhánh 3: Bài mới làm số lượng vượt quá giới hạn limit
    NẾU size > limit:
        oldest <- tail.value
        tail <- tail.prev
        NẾU tail != None:
            tail.next <- None
        NGƯỢC LẠI:
            head <- None
        size <- size - 1
        TRẢ VỀ "Đã ghi: {song_str} (bỏ bài cũ nhất: {oldest})"

    // Nhánh 4: Ghi nhận bài mới bình thường (chưa vượt limit)
    TRẢ VỀ "Đã ghi: {song_str}"
## 4. Big-O thời gian (n là số bài trong lịch sử)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `record` | $O(n)$| Phải duyệt tuyến tính từ head để kiểm tra xem mã bài hát đã tồn tại trong danh sách hay chưa trước khi chèn.|
| `remove_song` | $O(n)$| Phải duyệt tối đa toàn bộ $n$ node từ head để tìm đúng node có mã bài cần xóa; thao tác gỡ liên kết sau đó chỉ mất $O(1)$.|
| `to_lines` | $O(n)$| Duyệt qua toàn bộ $n$ node một lượt theo con trỏ next từ head đến tail để tạo danh sách kết quả.|
| `to_lines_oldest_first` | $O(n)$| Duyệt qua toàn bộ $n$ node một lượt theo con trỏ prev từ tail về head để tạo danh sách kết quả.|

Trong record: bước $O(n)$ là vòng lặp while duyệt từ head để tìm xem bài hát đã tồn tại trong lịch sử hay chưa, bước $O(1)$ là các thao tác gỡ node trùng (nếu có), chèn new_node lên đầu head và cắt bỏ tail khi vượt quá limit.
