# Nếu để thuộc tính points tự do (public), hậu quả đối với cơ sở dữ liệu và các phép toán cộng trừ điểm sau này là gì?
# Điểm tích lũy có thể trở thành số âm
# Điểm tích lũy có thể bị gán thành chuỗi
# Khi ta che giấu points thành __points, người dùng không thể gán giá trị được nữa. Để tạo ra một "bộ lọc" kiểm tra dữ liệu trước khi cho phép gán giá trị mới vào __points (ví dụ: bắt buộc phải là số int và >= 0), ta cần sử dụng Decorator nào của Python (Lesson 05)?
# Dùng @points.setter
# Quan sát hàm is_eligible_for_voucher. Tại sao việc truyền tham số self vào hàm này lại bị coi là dư thừa và thiết kế tồi?
# Vì chỉ kiểm tra bill_amount >= 200000
# Để hàm is_eligible_for_voucher hoạt động như một hàm tiện ích độc lập (utility function) bên trong Class — tức là có thể gọi trực tiếp bằng MemberCard.is_eligible_for_voucher(250000) mà không cần tạo object — ta cần dùng Decorator nào? Sự khác biệt giữa Decorator này và @classmethod là gì?
# @staticmethod

class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        self.points = points

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        if not isinstance(value, int) or value < 0:
            print("Dữ liệu điểm không hợp lệ!")
            return

        self.__points = value

    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000

card1 = MemberCard("Le Van C", 100)
print("Điểm ban đầu:", card1.points)

card1.points = -50

print("Điểm sau khi gán sai:", card1.points)

result = MemberCard.is_eligible_for_voucher(250000)

print(f"Khách hàng: {card1.customer_name}")
print(f"Điểm hiện tại: {card1.points}")
print(f"Hóa đơn 250000 có được tặng Voucher không? {result}")