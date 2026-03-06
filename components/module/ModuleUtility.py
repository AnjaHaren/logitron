from ..operation.OperationUtility import CalculateTruthTable
from ..utility.Utility import TruthPossibility
def CalculateModuleTruthTable(_module):
    truthTableList = []
    for operation in _module.output:
        truthTableList.append(CalculateTruthTable(operation = operation,forModule=True,moduleVariable=_module.variable_list_input))
    return truthTableList
def PrintModuleTruthTable(_module):
    truthTableList = CalculateModuleTruthTable(_module)
    variable = _module.variable_list_input
    possibility = TruthPossibility(len(variable))
    for i in range(len(variable)):
        if(i!=len(variable)-1): 
            print(variable[i], end=" | ")
        else:
            print(variable[i], end=" | ")
            for j in range(0,len(truthTableList)):
                if(j!=len(truthTableList)-1): 
                    print(truthTableList[j].result_list["name"],end=" | ")
                else:
                    print(truthTableList[j].result_list["name"])
    for i in range(len(variable)):
        if(i!=len(variable)-1): 
            print("-", end="-+-")
        else:
            print("-", end="-+")
            for j in range(0,len(truthTableList)):
                for k in range(len(truthTableList[j].result_list["name"])):
                    if j!=len(truthTableList)-1:
                        if k!=len(truthTableList[j].result_list["name"])-1:print("-",end="")
                        else:print("-",end="--+")
                    else:
                        if k!=len(truthTableList[j].result_list["name"])-1:print("-",end="")
                        else:print("---")
    for i in range(len(truthTableList[0].result_list["result_list"])):
        column = possibility[i]
        for j in range(len(column)):
            print("1" if column[j] else "0",end=" | ")
        for j in range(0,len(truthTableList)):
            result_array = truthTableList[j].result_list["result_list"]
            if j!=len(truthTableList)-1 : 
                print("1" if result_array[i] else "0",end=" ")
                for k in range(0,len(truthTableList[j].result_list["name"])):
                    if k!=len(truthTableList[j].result_list["name"])-1:print("",end=" ")
                    else: print("",end="| ")
            else : 
                print("1" if result_array[i] else "0")

