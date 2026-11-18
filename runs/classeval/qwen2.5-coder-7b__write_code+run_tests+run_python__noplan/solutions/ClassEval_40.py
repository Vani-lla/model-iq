class FitnessTracker:
    def __init__(self, height, weight, age, sex) -> None:
        self.height = height
        self.weight = weight
        self.age = age
        self.sex = sex
        self.BMI_std = [
            {"male": [20, 25]},
            {"female": [19, 24]}
        ]

    def get_BMI(self):
        return self.weight / (self.height ** 2)

    def condition_judge(self):
        bmi = self.get_BMI()
        if self.sex == "male":
            if bmi < self.BMI_std[0]["male"][0]:
                return -1
            elif bmi > self.BMI_std[0]["male"][1]:
                return 1
            else:
                return 0
        elif self.sex == "female":
            if bmi < self.BMI_std[1]["female"][0]:
                return -1
            elif bmi > self.BMI_std[1]["female"][1]:
                return 1
            else:
                return 0

    def calculate_calorie_intake(self):
        if self.sex == "male":
            BMR = 10 * self.weight + 6.25 * self.height - 5 * self.age + 5
        elif self.sex == "female":
            BMR = 10 * self.weight + 6.25 * self.height - 5 * self.age - 161
        condition = self.condition_judge()
        if condition == -1:
            return BMR * 1.6
        elif condition == 1:
            return BMR * 1.2
        else:
            return BMR * 1.4
