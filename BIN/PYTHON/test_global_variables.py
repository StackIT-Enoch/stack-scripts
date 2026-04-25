
#!/usr/bin/python

x='awesome'
y=10
print("the datatype for x is: {} " .format(type(x)))
print("the datatype for y is: {} " .format(type(y)))

def test_global_var():
	global x
	x='brilliant'
	print("python is {}" .format(x))

test_global_var()
print("python is {}" .format(x))
