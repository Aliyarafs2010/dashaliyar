
#print(x)

x=10

try:
	print(x)

except:
	print("errrorrr")


try:
	print(y)
except NameError:
	print("name error")
except SyntaxError:
	print("syntax errors")
except:
	print("other errors")
else:
	print("no errors")
finally:
	print("error hnadler is done!")
x = 10

#if x>0
#    raise Exception("error!!!, cant be positive")

if not type(x) is float:
	raise TypeError("just float is ok!!!")




print("hello artin shoul")
