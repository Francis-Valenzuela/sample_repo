class NumberProcessor:
    def __init__(self, number):
        self.number = number

    def process(self, twice_num, thrice_num):
        with open(self.number, "r") as number_file:
            numbers = number_file.read().split()

        with open(twice_num, "w") as twice_number_file:
            with open(thrice_num, "w") as thrice_number_file:

                for num in numbers:
                    num = num.strip()
                    num = int(num)

                    if num % 2 == 0:
                        twice_number_file.write(str(num) + "\n")
                    else:
                        thrice_number_file.write(str(num) + "\n")
        print("File Created Successfully")