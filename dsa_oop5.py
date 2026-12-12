class Check:
    def __init__(self, nums):
        if not nums:
            raise ValueError("Add numbers")

        self.n = nums

class Largest(Check):
     def large(self):
        current_largest = self.n[0]
        for i in range (1,len(self.n)):
            if current_largest < self.n[i]:
               current_largest = self.n[i]

        return current_largest




class Second_Largest(Largest):
    def second_large(self, current_largest):
        second_largest = self.n[0]
        for i in range (1,len(self.n) - 1):
         if current_largest != self.n[i] and second_largest < self.n[i]:
               second_largest = self.n[i]


        return second_largest



             
def main():
 
 n = []
 n = list(map(int, input("Enter the numbers seperated by space:").split()))
 s = Second_Largest(n)
## l = Largest(n)
 print("The second largest number is:", s.second_large(s.large()))
## print("The current largest number is:", l.large())


 


if __name__ == "__main__":
    main()
