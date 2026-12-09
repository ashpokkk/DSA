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
         discount = total * discount
         print("Discount: ", discount)
         discount_total = total - discount

         
         return discount_total





def main():
  arr = [560,367,987,900,400]
  prices = ShoppingCart(arr)
  print("Total: ", BillCalculator().total())
  print("Average:", BillCalculator().average())
  print("Discounted Total:", Discount().apply_discount(BillCalculator(prices).total()))




if  __name__ == "__main__":
    main()