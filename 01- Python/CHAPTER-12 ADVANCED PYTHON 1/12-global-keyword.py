a=76     #this is global variable 

def fun():
    global a
    a=3
    print(a)  # ye a local vairiable hai is function ka 

print(a)

fun()
#global keyword change ker deta hai hai global variable ko