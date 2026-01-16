# Python offers a 'finally' claue which ensures exception of a piece of code inspective of the exception.
def main():
    try:
      a=int(input("Enter a numbe :"))
      print(a)
      return
    
    except Exception as e :
      print(e)
      return

    finally:
      print("Hey I am inside of finally ")  

main()