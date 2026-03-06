class Module:
    variable_list_input = []
    output = []
    def __init__(self,_output) -> None:
        self.output = _output
        for elm in self.output:
            variable_list = elm.FindAllBinVar()
            for variable in variable_list:
                if variable not in self.variable_list_input:
                    self.variable_list_input.append(variable)