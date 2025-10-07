import math
def mean(number):
    total=sum(number)
    count=len(number)
    return total/count
def variance(number):
    m=mean(number)
    return sum((x-m)**2 for x in number)/len(number)
def standard_deviation(number):
    return math.sqrt(variance(number))
numbers=[100,2,50]
print("mean:",mean(numbers))
print("variance:",variance(numbers))
print("standard deviation:",standard_deviation(numbers))
                   
  
