
class Check:
    def __init__(self,arr):
        if not arr:
            raise ValueError("arr must not be empty")
        self.arr = arr

class Reverse(Check):
    """Reverse of an array with for loop"""
    def find(self):
        reverse_arr =[]

        for i in range( len(self.arr)):
            last_index = -i - 1
            last_element = self.arr[last_index]
            reverse_arr.append(last_element)
           
    
        return reverse_arr

class Reverse_Slicing(Check):
    """Reverse of an array with slicing"""
    def find(self):
        return self.arr[::-1]






def main():
    """Reverse of an array in simple way"""

    arr = [2,3,4,5]
    print ("The reverse of the array is:", Reverse_Slicing(arr).find())
    print ("The reverse of the array using for loop is:", Reverse(arr).find())


if __name__ == "__main__":
    main()