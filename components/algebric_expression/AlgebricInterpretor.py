import re
from ..operation.Operation import Operation
from ..error_handler.ErrorHandler import ExceptError
def SyntaxChecker(s=""):
    pattern = r'^[A-Za-z0-9\+\-\*\(\)]+$'
    if re.match(pattern, s):
        pass
    else:
        ExceptError("Syntax error")
def IsPeelable(s=""):
    layer = 0
    if s[0] == "(":
        for i in range(0,len(s)):
            if s[i]=="(":
                layer = layer + 1
            elif s[i]==")":
                layer = layer - 1
            if layer==0:
                if i == len(s)-1:
                    return True
                else:
                    break
    else:
        pass
    return (False)

def Peel(s=""):
    while IsPeelable(s):
        s = s[1:len(s)-1]
    return s

def OperatorParser(s=""):
    operatorWeight = ["+","*","!"]
    haveOperator = True
    layer = 0
    if s.find("*")>=0 or s.find("+")>=0 or s.find("!")>=0:
        haveOperator = True
    else:
        haveOperator = False
    if(haveOperator):
        s = Peel(s)
        for j in range(0,len(operatorWeight)):
            for i in range(0,len(s)):
                if s[i]=="(":
                    layer = layer + 1
                elif s[i]==")":
                    layer = layer - 1
                if(layer==0):
                    if s[i]=="+" and j==0:
                        return {"operator":"OR","x":s[0:i],"y":s[i+1:len(s)]}
                    elif s[i]=="*" and j==1:
                        return {"operator":"AND","x":s[0:i],"y":s[i+1:len(s)]}
                    elif s[i]=="!" and j==2:
                        return {"operator":"NOT","x":s[i+1:len(s)],"y":s[i+1:len(s)]}
                
        return {"operator":"BIN","name":s,"x":s,"y":s}
    else:
        #print(s)
        return {"operator":"BIN","name":s,"x":s,"y":s}

def OperationParser(s=""):
    aboutOperation = OperatorParser(s)
    #print(aboutOperation)
    if aboutOperation["operator"]!="BIN":
        opX = OperationParser(aboutOperation["x"])
        opY = OperationParser(aboutOperation["y"])
        operation = Operation(s,aboutOperation["operator"],opX,opY)
        return operation
    else:
        operation = Operation(aboutOperation["name"],aboutOperation["operator"])
        return operation
    

