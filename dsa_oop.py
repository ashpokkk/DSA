def largest(arr):
     max_num = arr[0]
     for i in range(1, len(arr)):
        if arr[i] >= max_num:
           max_num = arr[i]


     print("The largest number is:",max_num)



def main():
 arr = [6,7,8,9]
 largest(arr)

if __name__ == "__main__":
    main()