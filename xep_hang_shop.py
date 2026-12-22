
"""Bảng xếp hạng shop theo điểm đánh giá trên Lazada."""


def normalize(code):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ hoa."""
    return code.strip().upper()


def is_valid_code(code):
    """Có sẵn. Mã shop hợp lệ: SL và đúng 3 chữ số, ví dụ SL101."""
    return len(code) == 5 and code[:2] == "SL" and code[2:].isdigit()


class SellerRanking:
    def __init__(self):
        self.board = []

    def add(self, code, rating):
        """Thêm shop mới với điểm rating (0 đến 5); trả về thông báo."""
        code = normalize(code)

        if not is_valid_code(code):
            return f"Mã không hợp lệ: {code}"

        if rating < 0 or rating > 5:
            return f"Điểm không hợp lệ: {rating}"

        for shop in self.board:
            if shop[0] == code:
                return f"Shop đã có: {code}"

        new_shop = [code, rating]

        i = 0
        while i < len(self.board):
            if rating > self.board[i][1]:
                break
            if rating == self.board[i][1] and code < self.board[i][0]:
                break
            i += 1

        self.board.insert(i, new_shop)

        return f"Đã thêm {code}: {rating} sao"

    def update(self, code, rating):
        """Đổi điểm của shop đã có, giữ bảng đúng thứ tự."""
        code = normalize(code)

        if rating < 0 or rating > 5:
            return f"Điểm không hợp lệ: {rating}"

        for i in range(len(self.board)):
            if self.board[i][0] == code:
                old_rating = self.board[i][1]

                self.board.pop(i)

                new_shop = [code, rating]

                j = 0
                while j < len(self.board):
                    if rating > self.board[j][1]:
                        break
                    if rating == self.board[j][1] and code < self.board[j][0]:
                        break
                    j += 1

                self.board.insert(j, new_shop)

                return f"Đã cập nhật {code}: {old_rating} -> {rating} sao"

        return f"Không có shop {code}"

    def top(self, k):
        """List k dòng đầu bảng dạng '1. SL103 4.9 sao'."""
        if k <= 0:
            return []

        result = []

        for i in range(min(k, len(self.board))):
            code, rating = self.board[i]
            result.append(f"{i + 1}. {code} {rating} sao")

        return result

    def rank_of(self, code):
        """Thông báo hạng của shop."""
        code = normalize(code)

        for i in range(len(self.board)):
            if self.board[i][0] == code:
                return f"{code} đứng thứ {i + 1}/{len(self.board)}"

        return f"Không có shop {code}"


if __name__ == "__main__":
    ranking = SellerRanking()
    for code, rating in (("SL101", 4.6), ("SL102", 4.9), (" sl103 ", 4.6), ("SL1A4", 4.0),
                         ("SL104", 5.3), ("SL101", 3.0), ("SL105", 3.8)):
        print(ranking.add(code, rating))
    print("\n".join(ranking.top(3)))
    print(ranking.update("SL105", 4.95))
    print(ranking.update("SL999", 4.0))
    print(ranking.rank_of("sl103"), "|", ranking.rank_of("SL105"))
    print(ranking.top(0), len(ranking.top(10)))