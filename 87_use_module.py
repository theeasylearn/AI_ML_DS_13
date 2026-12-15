# import module file 
import currency as c

rupees = int(input("Enter rupees"))

#call methods
result = c.toEuro(rupees)
print("Rupees to Euro = ", round(result,2))
print("Rupees to Euro = " + str(result))


print("Rupees to pound ",round(c.toPound(rupees),2))
print("Rupees to dollar ",round(c.toDollar(rupees),2))
# print("Value of dollar variable",c.dollar)