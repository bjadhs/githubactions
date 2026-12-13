import os, sys
import json  

def   calculate_Total( a,b ):
    unused_variable = 42 
    if a == None: 
        print( "Missing value" )
        return
    
    # Line too long (E501)
    result = a + b + 1000000000000000000000000000000000000000000000000000000000000000000000000000
    
    try:
        return result / 0
    except: 
        return 0
