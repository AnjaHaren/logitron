import sys
import argparse
from components.operation.OperationUtility import CalculateTruthTable

from components.algebric_expression.AlgebricInterpretor import OperationParser,SyntaxChecker

from components.truth_table.TruthTableUtility import Analyse,PrintTruthTable

from components.module.Module import Module
from components.module.ModuleUtility import PrintModuleTruthTable

from components.numeric_expression.NumericInterpretor import FindTruthTable

from components.utility.Utility import TruthPossibility

from components.error_handler.ErrorHandler import CustomException
print("Input Function")
a = input()
try:
    SyntaxChecker(a)
    PrintTruthTable(CalculateTruthTable(OperationParser(a)))
    print(Analyse(CalculateTruthTable(OperationParser(a))).FindAlgebricExpression())
except CustomException:
    print('err')
    pass
""""
op0 = Analyse(FindTruthTable("CS0=D{0}+S{}",["A","B","C"]))
op1 = Analyse(FindTruthTable("CS1=D{1}+S{}",["A","B","C"]))
op2 = Analyse(FindTruthTable("CS2=D{2}+S{}",["A","B","C"]))
op3 = Analyse(FindTruthTable("CS3=D{3}+S{}",["A","B","C"]))
op4 = Analyse(FindTruthTable("CS4=D{4}+S{}",["A","B","C"]))
op5 = Analyse(FindTruthTable("CS5=D{5}+S{}",["A","B","C"]))
op6 = Analyse(FindTruthTable("CS6=D{6}+S{}",["A","B","C"]))
op7 = Analyse(FindTruthTable("CS7=D{7}+S{}",["A","B","C"]))
mod = Module([op0,op1,op2,op3,op4,op5,op6,op7])
PrintModuleTruthTable(mod)
print(op0.name+" = "+op0.FindAlgebricExpression())
print(op1.name+" = "+op1.FindAlgebricExpression())
print(op2.name+" = "+op2.FindAlgebricExpression())
print(op3.name+" = "+op3.FindAlgebricExpression())
print(op4.name+" = "+op4.FindAlgebricExpression())
print(op5.name+" = "+op5.FindAlgebricExpression())
print(op6.name+" = "+op6.FindAlgebricExpression())
print(op7.name+" = "+op7.FindAlgebricExpression())
"""
