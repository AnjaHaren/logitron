from ..utility.Utility import TruthPossibility 
from ..operation.Operation import Operation
#Private function
def FindAndChangeOneBitDifference(_a,_b):
    difference = 0
    differenceIndex = 0
    c = []
    for i in range(len(_a)):
        if(_a[i]!=_b[i]):
            difference = difference + 1
            differenceIndex = i
    c = list(_a)
    if difference==1:
        c[differenceIndex] = 2
    return difference==1,c

def findEquivalent(_possibilityListTrue):
    resultList = []
    totalSame = 0
    for i in range(len(_possibilityListTrue)):
        same = 0
        for j in range(0,len(_possibilityListTrue)):
            isOneBitDifferent,result = FindAndChangeOneBitDifference(_possibilityListTrue[i],_possibilityListTrue[j])
            if(isOneBitDifferent):
                same = same+1
                totalSame = totalSame + 1
                resultList.append(result)   
        if same == 0:
            resultList.append(_possibilityListTrue[i])
    return resultList,totalSame>0

def findAllEquivalent(_possibilityListTrueParam):
    _possibilityListTrue = []
    for elm in _possibilityListTrueParam:#manala ny duplicate
        if elm not in _possibilityListTrue:
            _possibilityListTrue.append(elm)
    #print(_possibilityListTrue)
    result,isIterable = findEquivalent(_possibilityListTrue)
    if(isIterable):
        return findAllEquivalent(result)
    else:
        return _possibilityListTrue

def AndNotParser(_term = [],_var_list = []):
    op = None
    for i in range(len(_term)-1,-1,-1):
        if op!=None:
            if(_term[i]==0):
                op1_tmp = Operation(_var_list[i],"BIN")
                op1 = Operation("NOT OP","NOT",op1_tmp,op1_tmp)
                tmp_op = Operation("AND OP","AND",op1,op)
                op = tmp_op
            elif(_term[i]==1):
                op1 = Operation(_var_list[i],"BIN")
                tmp_op = Operation("AND OP","AND",op1,op)
                op = tmp_op
            elif(_term[i]==2):
                pass
        else:
            if(_term[i]==0):
                op1 = Operation(_var_list[i],"BIN")
                op = Operation("NOT OP","NOT",op1,op1)
            elif(_term[i]==1):
                op = Operation(_var_list[i],"BIN")
            elif(_term[i]==2):
                pass
    return op

#Public function
def Analyse(truth_table):#return Operation
    possibility_list = TruthPossibility(len(truth_table.variable_list),isInt=True)
    result_list = truth_table.result_list["result_list"]
    minterm = []
    for i in range(len(possibility_list)):
        if result_list[i]:
            minterm.append(possibility_list[i])
    
    minimized_minterm = findAllEquivalent(minterm)

    operation_result = None
    for i in range(len(minimized_minterm)-1,-1,-1):
        if operation_result!=None:
            new_op = Operation("OR OP","OR",AndNotParser(minimized_minterm[i],truth_table.variable_list),operation_result)
            operation_result = new_op
        else:
           operation_result = AndNotParser(minimized_minterm[i],truth_table.variable_list)
    operation_result.UpdateName(truth_table.name)
    return operation_result
    
def PrintTruthTable(_truth_table):
        variable = _truth_table.variable_list
        possibility = TruthPossibility(len(variable))
        result_array = _truth_table.result_list["result_list"]
        for i in range(len(variable)):
            if(i!=len(variable)-1): 
                print(variable[i], end=" | ")
            else:
                print(variable[i], end=" | ")
                print(_truth_table.result_list["name"])
        for i in range(len(variable)):
            if(i!=len(variable)-1): 
                print("_", end="_|_")
            else:
                print("_", end="_|_")
                print("_")
        for i in range(len(result_array)):
            column = possibility[i]
            for j in range(len(column)):
                print("1" if column[j] else "0",end=" | ")
            print("1" if result_array[i] else "0")