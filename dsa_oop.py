class NumberCollection:
    def __init__(self, arr):
        if not arr:
            raise ValueError("arr must not be empty")
        self.arr = arr


class Largest(NumberCollection):
    def find(self):
        current_largest = self.arr[0]
        for i in range(len(self.arr) - 1):
            if current_largest < self.arr[i + 1]:
                current_largest = self.arr[i + 1]


        return current_largest
               


class Smallest(NumberCollection):
    def find(self):
        current_smallest = self.arr[0]
        for i in range(len(self.arr)-1):
            if current_smallest > self.arr[i + 1]:
                current_smallest = self.arr[i + 1]
        return current_smallest


def main():
    print("Input an array to find the largest and smallest number")
    arr = []
    arr = list(map(int , input("Enter the numbers separated by space: ").split()))
    
    print("The largest number is:", Largest(arr).find(),"\n")
    print("The smallest number is:", Smallest(arr).find())


if __name__ == "__main__":
    main()
