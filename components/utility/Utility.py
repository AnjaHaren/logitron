#mamoka liste de possibilité any variable binaire return ==> Array ana Array [[],[],...]
def TruthPossibility(n,res=[],isInt = False):
    fullArrayResult = []
    for i in range(0,2):
        result = []
        for j in range(0,len(res)):
            result.append(res[j])
        if n>0 :
            if isInt:
                result.append(i) 
            else:
                result.append(False) if(i==0) else result.append(True)
            fullArrayResult.extend(TruthPossibility(n-1,result,isInt=isInt))
        if n == 1:
            fullArrayResult.append(result)
    return fullArrayResult