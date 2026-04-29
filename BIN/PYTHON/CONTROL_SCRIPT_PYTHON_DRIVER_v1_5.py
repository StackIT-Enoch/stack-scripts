#!/usr/bin/python

import STACK_MODULES as sm
import sys

# Functions dictionary
FUNCTIONS={
	"backup_f_d": 		{"func": sm.backup_f_d, "args": 2},
	"backup_db":		{"func": sm.backup_db, "args": 4}
}

# Check if function name and arguments are provided
if len(sys.argv) < 2 or sys.argv[1] not in FUNCTIONS:
	print("Usage: {} <function_name> <args>" .format(sys.argv[0]))
	print("Available functions:")
	for func in FUNCTIONS:
		print(func)
	exit(1)

# Get the function arguments
func_args=sys.argv[2:]
num_args=FUNCTIONS[sys.argv[1]]["args"]

if len(func_args) != num_args:
	print("Function {} requires {} arguments!" .format(sys.argv[1], num_args))
	print("Usage: {} <function_name> <args>" .format(sys.argv[0]))
	exit(1)

# Call the function
try:
	FUNCTIONS[sys.argv[1]]["func"](*func_args)
except:
	print("Error occurred while calling function {}!" .format(sys.argv[1]))
	exit(1)