from abc import ABC,abstractmethod

class Employee(ABC):
    def __init__(self, employee_id, name):
        self.employee_id = employee_id
        self.name = name

    def display_info(self):
        print(f"Mã NV: {self.employee_id} | Họ tên: {self.name} | ",end="")
    
    @abstractmethod
    def calculate_salary(self):
        pass

    @staticmethod
    def display_salaries(employees):
        for data in employees:
            print(f"{data.employee_id} | {data.name} | Lương: {data.calculate_salary():,.0f}VNĐ")

class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, base_salary, bonus):
        super().__init__(employee_id,name)
        self.base_salary = base_salary
        self.bonus = bonus
        # self.base_salary = base_salary
        # self.bonus = bonus

    def display_info(self):
        super().display_info()
        print("Loại: Full-time")
        # print("Lương cơ bản: ",self.base_salary)
        # print("Bonus: ",self.bonus)
    
    def calculate_salary(self):
        return self.base_salary + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, employee_id, name, working_hours, hourly_rate):
        super().__init__(employee_id,name)
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate

    def display_info(self):
        super().display_info()
        print("Loại: Part-time")
        # print("Giờ làm việc: ",self.working_hours)
        # print("Lương/giờ: ",self.hourly_rate)
    
    def calculate_salary(self):
        return self.working_hours * self.hourly_rate

class InternEmployee(Employee):
    def __init__(self, employee_id, name, allowance):
        super().__init__(employee_id,name)
        self.allowance = allowance

    def display_info(self):
        super().display_info()
        print("Loại: Intern")
        # print("Lương: ",self.allowance)
    
    def calculate_salary(self):
        return self.allowance
    

employees = [
    FullTimeEmployee("E001", "Nguyen Van A", 15000000, 3000000),
    PartTimeEmployee("E002", "Tran Thi B", 80, 50000),
    InternEmployee("E003", "Le Van C", 3000000)
]


while True:
    select = input("""
=== EMPLOYEE SALARY MANAGER ===
1. Xem danh sách nhân viên
2. Tính lương toàn bộ nhân viên
3. Thoát chương trình
================================
Chọn chức năng (1-3): """)
    
    match select:
        case "1":
            for data in employees:
                data.display_info()
        case "2":
            Employee.display_salaries(employees)
        case "3":
            print("Cảm ơn bạn đã sử dụng Employee Salary Manager!")
            break