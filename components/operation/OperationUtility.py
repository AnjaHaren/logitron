from ..utility.Utility import TruthPossibility
from ..truth_table.TruthTable import TruthTable
#Array des column dans un table de verité
def CalculateTruthTable(operation,forModule = False,moduleVariable = []):
    variable = moduleVariable if forModule else operation.FindAllBinVar()
    result_list = []
    result_final = {}
    for column in TruthPossibility(len(variable)):
        variableFormated = {}
        for i in range(0,len(variable)):
            variableFormated[variable[i]] = column[i]
        result_list.append(operation.Res(variableFormated))
    result_final = {"name":operation.name,"result_list":result_list} 
    truth_table = TruthTable(variable,result_final)
    return truth_table