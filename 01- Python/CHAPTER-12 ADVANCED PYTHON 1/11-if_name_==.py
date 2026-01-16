'''
IF_ _NAME_ _ = = _ _MAIN _ _IN PYTHON
__name__ evaluates to the name of the module in python from where the program is ran.
If the module is being run directly from the command line, the ‘__name__’ is set to string “__main__”. Thus, this behaviour is used to check where is module is run directly to another file.

-----connect main.py
'''
def myFun():
    print("Hello world!")


if __name__ == "__main__" :
# if this code is directly executed by running 
# the file present in
    print("We are directly running this code ")
    myFun()
    print(__name__) #maine jaha se isko connect kiya hai 
                #mujhe use file ka name milega terminal me 

