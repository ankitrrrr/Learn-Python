# write a python program using function to convert celcius to fehrenheit.

# celcius to fehrenheit formulae : c = 5*(f-32)/9

def f_to_c(f):
    return 5*(f-32)/9

f=int(input("Enter temperature in F :"))
c=f_to_c(f)
print(f"{round(c,2)} °C")
