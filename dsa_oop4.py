class Check:
  def __init__(self, marks):
     if not marks:
        raise ValueError("There are no marks add marks")

     self.marks = marks

class CalculateMark(Check):
   def total(self):
      total = 0
      for i in range(len(self.marks)):
         total = total + self.marks[i]

      return total
   def average(self):
       average = 0
       for i in range(len(self.marks)):
          average = self.total / len(self.marks)

       return average
      
    
         
class Result( CalculateMark ):
   def your_scroll(self, average):
     if average>100 or average<0:
           raise ValueError("Banday kay putar ban keh sahi marks dalo")
          
     if average >= 90:
            print("Your grade is A")
     elif average >= 70 or average <= 80:
            print("Your grade is B")
     elif average >= 60 or average <= 69:
            print("Your grade is C")
     elif average >= 50 or average <= 59:
             print("Your grade is D")
     else:
         print("You're fail. Go study again")
             




def main():
  m = []
  m = list(map(int, input("Enter your marks:"). split()))
  mark = Check(m)
  print("The results: ", Result(m).your_scroll())


if __name__ == "__main__":
        main()