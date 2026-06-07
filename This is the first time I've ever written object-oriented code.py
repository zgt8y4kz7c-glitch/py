
def main():
    class APpleISANBLueSCarf:
        def __init__(self, name, age):
            self.name = name
            self.age = age

        def greet(self):
            return (f"Hello, my name is {self.name} and I am {self.age} years old.")

    # Create an instance of the APpleISANBLueSCarf class
    a = input("What is your name?")
    b = int(input("What is your age?"))
    scarf = APpleISANBLueSCarf(a, b)
    print(scarf.greet())
if __name__ == "__main__":    main()