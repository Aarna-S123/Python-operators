print ("Enter percentages of the following subjects")

Computer =int(input("Computer: "))
Math =int(input("Math: "))
English =int(input("English: "))
Art =int(input("Art: "))

sum = Computer+Math+English+Art

print ("The sum of the marks of all subjests: ",sum)

perc = (sum/400)*100

print (end="Percantage mark  =")

print (perc)