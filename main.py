# Lớp cha: Nhân vật cơ bản
class Character:
    def __init__(self, name: str, hp: int, attack_power: int):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

# Lớp con: Chiến binh cận chiến
class Warrior(Character):
    def __init__(self, name:str, hp: int, attack_power: int, bonus_armor: int):
        # Lỗi 1: Bỏ quên hàm super()
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self) -> int:
        """ tính toán tổng sức mạnh chiến đấu của chiến binh"""
        return self.attack_power + self.bonus_armor

    # Giải pháp 2: Nạp chồng toán tử lớn hơn (>) bằng Magic Method __gt__
    def __gt__(self, other: 'Warrior') -> bool:
        """So sánh tổng sức mạnh giữa chiến binh hiện tại (self) và chiến binh đối thủ (other)."""
        if not isinstance(other, Warrior):
            return NotImplemented
        return self.get_total_power() > other.get_total_power()
    
# --- KỊCH BẢN MATCHMAKING LỖI ---
# Tạo 2 đối tượng chiến binh
if __name__ == "__main__":
    # tổng sức mạnh là 250
    w1 = Warrior("Arthur", 1000, 150, 50)  # Sức mạnh tổng: 200
    w2 = Warrior("Lancelot", 900, 180, 10) # Sức mạnh tổng: 190

    # In thông báo xuất trận
    print(f"Chiến binh {w1.name} xuất trận!")

    # So sánh sức mạnh bằng toán tử >
    if w1 > w2:
        print(f"{w1.name} mạnh hơn {w2.name}!")
    else:
        print(f"{w2.name} mạnh hơn hoặc hòa!")