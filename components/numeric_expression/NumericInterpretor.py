from ..error_handler.ErrorHandler import ExceptError
from ..truth_table.TruthTable import TruthTable
from ..utility.Utility import TruthPossibility
def GetDefinitionList(s=""):
    s = s.replace(" ","")
    functionName = ""
    functionExpression = ""
    definedExpression = ""
    undefinedExpression = ""
    error = ""
    definedList = []
    undefinedList = []
    try:
        for i in range(0,len(s)):
            if(i == len(s)-1):
                ExceptError("Numeric-Intepretor: Invalid expression")
            if s[i] == "=":
                functionName = s[0:i]
                functionExpression = s[i+1:]
                if(functionName.isalnum()==False):
                    ExceptError("Numeric-Intepretor: Name must be only alpha-num")
                break
            #definedExpression,op,undefinedExpression = functionExpression.partition("+")
        for i in range(0,len(functionExpression)):
            if(functionExpression[i] == "+"):
                definedExpression = functionExpression[0:i]
                undefinedExpression = functionExpression[i+1:]
        definedListString = definedExpression[2:len(definedExpression)-1]  
        definedListString = definedListString.replace(",","")
        undefinedListString = undefinedExpression[2:len(undefinedExpression)-1]
        undefinedListString = undefinedListString.replace(",","")
        for elm in definedListString:
            definedList.append(int(elm))
        for elm in undefinedListString:
            undefinedList.append(int(elm))
    except Exception:
        pass
    else:
        #print(definedList,undefinedList)
        return definedList,undefinedList,functionName

def FindTruthTable(s="",varlist = []):
    definedList,undefinedList,functionName = GetDefinitionList(s)
    truthPossibility = TruthPossibility(len(varlist))
    resultList = []
    for i in range(0,len(truthPossibility)):
        if i in definedList:
            resultList.append(1)
        else:
            resultList.append(0)
    return TruthTable(varlist,{"name":functionName,"result_list":resultList})