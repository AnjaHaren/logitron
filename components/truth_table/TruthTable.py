class TruthTable:
    name = None
    variable_list = []#list of string [A,B,...]
    result_list = {}#list of dictionary {"name":"A+B","result":[0,1,0,...]}
    def __init__(self,_variable_list,_result_list) -> None:
        self.variable_list = _variable_list
        self.result_list = _result_list
        self.name = self.result_list["name"]
    def FindResult(self,_formated_variable,_result_name):
        pass