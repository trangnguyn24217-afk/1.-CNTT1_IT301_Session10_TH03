
PAIRS = {
    ")": "(",
    "]": "[",
    "}": "{"
}


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedStack:

    def __init__(self):
        self.head = None
        self._size = 0

    def push(self, value):
        new_node = Node(value, self.head)
        self.head = new_node
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")

        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        return value

    def peek(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")

        return self.head.value

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size


def check_template(text):
    stack = LinkedStack()
    in_quotes = False
    quote_position = None

    for index, char in enumerate(text, start=1):

        if char == '"':
            if not in_quotes:
                in_quotes = True
                quote_position = index
            else:
                in_quotes = False
                quote_position = None

            continue

        if in_quotes:
            continue

        if char in "([{":
            stack.push((char, index))

        elif char in ")]}":

            if stack.is_empty():
                return f"Vị trí {index}: dấu '{char}' không có dấu mở"

            open_char, open_position = stack.peek()

            if open_char != PAIRS[char]:
                return (
                    f"Vị trí {index}: dấu '{char}' không khớp "
                    f"với '{open_char}' ở vị trí {open_position}"
                )

            stack.pop()

    if in_quotes:
        return f"Vị trí {quote_position}: dấu nháy kép chưa được đóng"

    if not stack.is_empty():
        open_char, open_position = stack.peek()
        return f"Vị trí {open_position}: dấu '{open_char}' chưa được đóng"

    return None


def is_balanced(text):
    return check_template(text) is None


def clean(text):
    text = text.strip()

    if not 1 <= len(text) <= 200:
        raise ValueError("Mẫu in phải có từ 1 đến 200 ký tự")

    return text


def add_template(templates, text):
    text = clean(text)

    error = check_template(text)

    if error is not None:
        raise ValueError(error)

    templates.append(text)
    return text


def make_templates():
    return [
        "Khách: {ten_khach} - Đơn [ma_don]",
        "Tổng tiền: (tong_tien) đồng",
        'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}'
    ]
