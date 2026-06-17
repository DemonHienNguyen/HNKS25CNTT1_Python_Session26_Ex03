from abc import ABC, abstractmethod
from tabulate import tabulate

find_the_champion = lambda the_champiton_list, chamption_code: any(c.champion_id == chamption_code for c in the_champiton_list)
find_the_cham_by_id = lambda the_champiton_list, chamption_code: next((index for index, value in enumerate(the_champiton_list) if value.champion_id == chamption_code), -1)
class Champion(ABC):
    def __init__(self, champion_id , name, base_hp ,base_atk ) -> None:
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp 
        self.base_atk  = base_atk
    
    @abstractmethod
    def calculate_skill_damage(self) -> float:
        pass
    
    def get_combat_power(self):
        return self.base_hp + self.calculate_skill_damage() * 1.5
    
    def __add__(self, other):
        if isinstance(other, (int, float)):
            return self.get_combat_power() + other
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        return NotImplemented
    
    def __radd__(self, other):
        return self.__add__(other)
    
    def __gt__(self, other):
        if not isinstance(other, Champion):
            raise NotImplementedError("Lỗi điểm chiến lực không hợp lệ !")    
        return self.get_combat_power() > other.get_combat_power()
    
    def get_type(self):
        return self.__class__.__name__
    
    def get_the_info(self):
        print(f"{self.champion_id} - {self.name} | Hệ:  {self.get_type()} | Chiến lực {self.get_combat_power()}")

class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus ) -> None:
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus  = shield_bonus 
    def calculate_skill_damage(self) -> float:
        return self.base_atk * 2 + self.shield_bonus
    
class Mage(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power ) -> None:
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power 
    def calculate_skill_damage(self) -> float:
        return self.base_atk * self.ability_power

def show_champion(champion_pool):
    data = []
    for c in champion_pool:
            
        data.append([
                c.champion_id,
                c.name,
                c.get_type(),
                c.base_hp,
                c.base_atk,
                f"Armor: {c.shield_bonus}" if isinstance(c, Warrior) else f"Mana: {c.ability_power}",
                round(c.get_combat_power(), 2)
            ])
    print("--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
    print(tabulate(data, headers=["Mã", "Tên tướng", "Hệ", "HP", "ATK", "Chỉ số riêng", "Chiến lực"], tablefmt="github"))
    
    
    
def add_chamption(chamption_pool):
    try:
        choose_char = int(input("""==== CHỌN NHÂN VẬT ====
1. Warrior
2. Mage 
>>> Lựa chọn của bạn: """))
    except ValueError:
        print("Lỗi Lựa chọn nhân vật không phủ hợp !")
        return 
    if choose_char == 1:
        print("------ TẠO TƯỚNG WARRIOR ------")
    elif choose_char == 2:
        print("------ TẠO TƯỚNG MAGE ------")
        
        
    while True:
        chamption_code = input("Nhập mã tướng: ").strip().upper()
        if not chamption_code:
            print("Mã nhân vật không được để trống !")
            continue 
        if find_the_champion(chamption_pool, chamption_code):
            print("Mã nhân vật đã tồn tại !")
            continue 
        break 
    while True:
        charactor_name = input("Nhập tên tướng: ").strip()
        if not charactor_name:
            print("Tên tướng không được để trống !")
            continue 
        break
    
    while True:
        try:
            hp = int(input("Nhập HP: "))
        except ValueError:
            print("Máu người chơi nhập không phù hợp !")
            continue 
        if hp < 0 :
            print("Máu người chơi không được để âm !")
            continue 
        break 
    while True:
        try:
            atk = int(input("Nhập ATK: "))
        except ValueError:
            print("Tấn công người chơi không hợp lệ !")
            continue  
        if atk < 0:
            print("tấn công người chơi không được để âm !")
            continue 
        break 
    if choose_char == 1:
        while True:
            try:
                armor = int(input("Nhập Armor: "))
            except ValueError:
                print("Armor người chơi không hợp lệ !")
                continue  
            if armor < 0:
                print("Armor người chơi không được để âm !")
                continue 
            break
        chamption_pool.append(
            Warrior(chamption_code, charactor_name, hp, atk, armor)
        )
        print("Thêm tướng thành công !")
        chamption_pool[len(chamption_pool) - 1].get_the_info()
    elif choose_char == 2:
        while True:
            try:
                ap = int(input("Nhập AP: "))
            except ValueError:
                print("AP người chơi không hợp lệ !")
                continue  
            if ap < 0:
                print("AP người chơi không được để âm !")
                continue 
            break
        chamption_pool.append(
            Mage(chamption_code, charactor_name, hp, atk, ap)
        )
        print("Thêm tướng thành công !")
        chamption_pool[len(chamption_pool) - 1].get_the_info()
    else:
        print("Lựa chọn không phù hợp !")
def compare_two_char(champion_pool):
    print("--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")
    while True:
        the_first_char = input("Nhập mã tướng thứ nhất: ").strip().upper()
        if not the_first_char:
            print("Mã tướng không được để trống !")
            continue 
        if not find_the_champion(champion_pool, the_first_char):
            print("Mã nhân vật không tồn tại !")
            continue 
        break 
    while True:
        the_second_char = input("Nhập mã tướng thứ hai: ").strip().upper()
        if not the_second_char:
            print("Mã tướng không được để trống !")
            continue 
        if not find_the_champion(champion_pool, the_second_char):
            print("Mã nhân vật không tồn tại !")
            continue 
        break 
    the_first_index = find_the_cham_by_id(champion_pool, the_first_char)
    the_second_index = find_the_cham_by_id(champion_pool, the_second_char)
    
    get_char_01 = champion_pool[the_first_index]
    get_char_02 = champion_pool[the_second_index]
    print("Thông tin so sánh: ")
    get_char_01.get_the_info()
    get_char_02.get_the_info()
    if get_char_01.__gt__(get_char_02):
        print(f"Kết quả: {get_char_01.champion_id} - {get_char_01.name} Mạnh hơn {get_char_02.champion_id} - {get_char_02.name}")
    else:
        print(f"Kết quả: {get_char_02.champion_id} - {get_char_02.name} Mạnh hơn {get_char_01.champion_id} - {get_char_01.name}")

def show_total_power(chamption_pool):
    while True:
        chamption_input = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ").strip()
        if not chamption_input:
            print("Danh sách không được để trống !")
            continue
        break
    cham_code = chamption_input.split(",")
    total = 0
    print("Danh sách đội hình: ")
    for index, value in enumerate(cham_code):
        idx = find_the_cham_by_id(chamption_pool, value.strip())
        if idx == -1:
            print(f"Mã tướng '{value}' không tồn tại trong hệ thống! Bỏ qua...")
            continue
        char = chamption_pool[idx]
        print(f"{index + 1}. {char.champion_id} | Chiến lực: {char.get_combat_power()}")
        total = total +  char
    print(f"Tổng chiến lực đội hình: {round(total, 2)}")
def show_menu() -> str:
    return """ === GAME RIKKEI RPG ===
[1]. Hiển thị tướng 
[2]. Thêm quân cờ mới 
[3]. So sánh 2 quân cờ 
[4]. Tính tổng chiến lực đội hình ra sân  
[5]. Thoát chương trình
>>> Lựa chọn của bạn: """

def main() -> None:
    charactors = [
        Warrior("WAR01", "Tùng Thanh Mộ", 1200, 150, 150),
        Warrior("WAR02", "Elon Must", 1500, 250, 200),
        Mage("MAR01", "Diddy",800,500, 999)
    ]
    while True :
        try:
            match int(input(show_menu())):
                case 1:
                    print()
                    show_champion(charactors)
                    print()
                case 2:
                    print()
                    add_chamption(charactors)
                    print()
                case 3:
                    print()
                    compare_two_char(charactors)
                    print()
                case 4:
                    print()
                    show_total_power(charactors)
                    print()
                case 5:
                    print()
                    print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
                    print()
                    break 
                case _:
                    print()
                    print("Lỗi ! Chỉ được lựa chọn [1 -> 5]")
        except ValueError:
            print("Lỗi ! lựa chọn không phù hợp dữ liệu")
            continue 
            
if __name__ == "__main__":
    main()
    
""" 
    PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP: 
    MỐI QUAN HỆ KẾ THỪA GIỮA Champion, Warrior và Mage.
    
    PHÂN TÍCH ĐA HÌNH: hàm calculate_skill_damage() lại thể hiện tính Đa hình (Polymorphism)
    VÌ CÓ THỂ KHI TA THÊM TƯỚNG MỚI VÀO THÌ SẼ THỂ TÍNH ĐƯỢC CHUNG ĐƯỢC HÀM 
    calculate_skill_damage() VÀ CÓ THỂ MỞ RỘNG DỄ DÀNG HƠN

    CÁCH HOẠT ĐỘNG CỦA PHƯƠNG THỨC __ADD__ LÀ MỘT MAGIC METHOD GIÚP CHO
    ĐỐI TƯỢNG CÓ THỂ + VỚI GIÁ TRỊ KHÁC
    
""" 


