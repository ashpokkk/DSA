class ShoppingCart:
   def __init__(self, prices):
      if not prices:
         raise ValueError("prices must not be empty")

      self.prices = prices


class BillCalculator(ShoppingCart):
   
   def total(self):
      total = 0
      for i in range(len(self.prices)):
         total = total + self.prices[i]

      return total

   def average(self):
        average = 0
        for  i in range(len(self.prices)):
             average = self.total() / len(self.prices)

        return average

class Discount(BillCalculator):
     discount = 0.1
     def apply_discount(self, total):
         discount = total * self.discount
         print("Discount: ", discount)
         discount_total = total - discount
         
         return discount_total





def main():
  arr = []
  arr = list(map(int , input("Enter the prices: ").split())) 
  prices = ShoppingCart(arr)
  print("Total: ", BillCalculator(arr).total())
  print("Average:", BillCalculator(arr).average())
  print("Discounted Total:", Discount(arr).apply_discount(BillCalculator(arr).total()))




if  __name__ == "__main__":
    main()