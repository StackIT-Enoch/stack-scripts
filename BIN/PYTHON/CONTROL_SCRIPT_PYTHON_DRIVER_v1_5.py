#!/usr/bin/python

import STACK_MODULES as sm
import sys

FUNCTIONS=["backup_f_d","backup_db"]

# Check if function name and arguments are provided
if len(sys.argv) < 2 or sys.argv[1] not in FUNCTIONS:
	print("Usage: {} <function_name> <args>" .format(sys.argv[0]))
	print("Available functions:\n")
	print(FUNCTIONS)
	exit(1)

# Call the function
try:
	if sys.argv[1] == "backup_f_d":
		if len(sys.argv) != 4:
			print("Usage: {} backup_f_d <source> <destination>".format(sys.argv[0]))
			exit(1)
		sm.backup_f_d(sys.argv[2], sys.argv[3])
	elif sys.argv[1] == "backup_db":
		if len(sys.argv) != 6:
			print("Usage: {} backup_db <RUNNER> <DBNAME> <SCHEMA> <DIRECTORY>".format(sys.argv[0]))
			exit(1)
		sm.backup_db(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
except:
	print("Error occurred while calling function {}!" .format(sys.argv[1]))
	exit(1)