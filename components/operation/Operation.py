class Operation:
    name = None
    x = None
    y = None
    operator = None
    varList = []
    def __init__(self,_name,_op,_x=None,_y=None) -> None:
        self.name = _name
        self.x = _x
        self.y = _y
        self.operator = _op
    def UpdateName(self,_name):
        self.name = _name
    def ResY():
        pass
    def FindAllBinVar(self):#listé les variable binaire present dans l'operation
        varList = []
        if(self.operator == "BIN"):
            if self.name not in varList:
                varList.append(self.name)
        else:
            x = self.x.FindAllBinVar()
            for elm in x:
                if elm not in varList:varList.append(elm)
            y = self.y.FindAllBinVar()
            for elm in y:
                if elm not in varList:varList.append(elm)
        return varList

    def FindAlgebricExpression(self):#trouver l'expression algebrique de l'operatiom
        if(self.operator=="OR"):
            return "("+self.x.FindAlgebricExpression()+"+"+self.y.FindAlgebricExpression()+")"
        elif(self.operator=="AND"):
            return self.x.FindAlgebricExpression()+"*"+self.y.FindAlgebricExpression()
        elif(self.operator=="NOT"):
            return "!"+self.x.FindAlgebricExpression()
        elif(self.operator=="BIN"):
            return self.name

    def Res(self,formatedVariable):#resoudre l'operation pour les variable fixé
        if(self.operator == "OR"):
            return self.x.Res(formatedVariable) | self.y.Res(formatedVariable)
        elif(self.operator == "AND"):
            return self.x.Res(formatedVariable) & self.y.Res(formatedVariable)
        elif(self.operator == "NOT"):
            return not self.x.Res(formatedVariable)
        elif(self.operator == "BIN"):
            return formatedVariable[self.name]
  
