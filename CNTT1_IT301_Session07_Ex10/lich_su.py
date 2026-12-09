"""Lịch sử nghe gần đây: danh sách liên kết đôi, bài vừa nghe nằm ở đầu. Mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class RecentHistory:
    def __init__(self, limit=4):
        self.head = None      # bài vừa nghe gần nhất
        self.tail = None      # bài nghe lâu nhất
        self.size = 0         # số bài trong lịch sử
        self.limit = limit    # số bài tối đa được giữ

    def record(self, code, title):
        """Ghi nhận một lượt nghe. Trả về thông báo (xem đề, mục 2.1)."""
        song_str = f"{code.strip().upper()} - {title.strip()}"
        tmp = self.head
        exists = False
        if self.head is not None and self.head.value.split(" - ")[0] == code.strip().upper():
            return f"Bài {code.strip().upper()} đang ở đầu lịch sử."
        while tmp is not None:
            if tmp.value.split(" - ")[0]==code.strip().upper():
                exists = True
                if tmp.prev is not None:
                    tmp.prev.next = tmp.next
                else:
                    self.head = tmp.next
                if tmp.next is not None:
                    tmp.next.prev = tmp.prev
                else:
                    self.tail = tmp.prev
                self.size-=1
                break
            tmp = tmp.next
        new_node = Node(song_str)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        self.size+=1
        if exists:
            return f"Đã đưa lên đầu: {song_str}"
        if self.size>self.limit:
            oldest = self.tail.value
            self.tail = self.tail.prev
            if self.tail is not None:
                self.tail.next = None
            else:
                self.head = None
            self.size-=1
            return f"Đã ghi: {song_str} (bỏ bài cũ nhất: {oldest})"
        return f"Đã ghi: {song_str}"
    def remove_song(self, code):
        """Xóa một bài khỏi lịch sử. Trả về thông báo (xem đề, mục 2.2)."""
        tmp = self.head
        while tmp is not None:
            tmp_val = tmp.value.split(" - ")[0]
            if tmp_val == code.strip().upper():
                song_str = tmp.value
                if tmp.prev is not None:
                    tmp.prev.next = tmp.next
                else:
                    self.head = tmp.next
                if tmp.next is not None:
                    tmp.next.prev = tmp.prev
                else:
                    self.tail = tmp.prev
                tmp.prev = None
                tmp.next = None
                self.size-=1
                return f"Đã xóa khỏi lịch sử: {song_str}"
            tmp = tmp.next
        return f"Không tìm thấy bài {code.strip().upper()} trong lịch sử."

    def to_lines(self):
        """Trả về list các dòng, bài vừa nghe gần nhất đứng trước (xem đề, mục 2.3)."""
        if self.head is None:
            return ["Chưa có lịch sử nghe."]            
        tmp = self.head
        lst = []
        index = 1
        while tmp is not None:
            lst.append(f"{index}. {tmp.value}")
            tmp = tmp.next
            index+=1
        return lst

    def to_lines_oldest_first(self):
        """Trả về list các dòng, bài nghe lâu nhất đứng trước, đi từ tail theo prev (xem đề, mục 2.4)."""
        if self.tail is None:
            return ["Chưa có lịch sử nghe."]            
        tmp = self.tail
        lst = []
        index = 1
        while tmp is not None:
            lst.append(f"{index}. {tmp.value}")
            tmp = tmp.prev
            index+=1
        return lst



if __name__ == "__main__":
    history = RecentHistory(limit=4)
    print(history.record("ZM001", "Bình minh trên phố"))
    print(history.record("  zm002 ", " Mưa đêm "))
    print(history.record("ZM003", "Đường về nhà"))
    print(history.record("zm001", "Bình minh trên phố"))
    print(history.record("ZM001", "Bình minh trên phố"))
    print(history.record("ZM004", "Phố cũ"))
    print(history.record("ZM005", "Gió qua thềm"))
    for line in history.to_lines():
        print(line)
    print("Từ cũ đến mới:")
    for line in history.to_lines_oldest_first():
        print(line)
    print("Số bài trong lịch sử:", history.size)
    print(history.remove_song("ZM999"))
    print(history.remove_song("zm003"))
    print(history.remove_song("ZM005"))
    for line in history.to_lines():
        print(line)
    print("Bài cũ nhất:", history.tail.value)
