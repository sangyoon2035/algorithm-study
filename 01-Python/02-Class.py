"""
Python Class (Part 2, pp. 8-12)
핵심 아이디어: 생성자와 self를 이용하여 객체별 데이터를 관리한다.
시간복잡도: adder, Point 덧셈 O(1) (고정 크기 수치 연산 기준, 코드 분석)
"""

class Calculator:
    def __init__(self):
        self.result = 0

    def adder(self, num):
        self.result += num
        return self.result


class Point:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __str__(self):
        return "({0},{1})".format(self.x, self.y)

    def __add__(self, other):
        x = self.x + other.x
        y = self.y + other.y
        return Point(x, y)


if __name__ == '__main__':
    cal1 = Calculator()
    print(cal1.adder(3))
    print(cal1.adder(4))

    cal2 = Calculator()
    print(cal2.adder(3))
    print(cal2.adder(7))

    p1 = Point(2, 3)
    p2 = Point(-1, 2)
    print(p1 + p2)
