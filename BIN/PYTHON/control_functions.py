#!/usr/bin/python

import python_functions as pf
import os
import sys

command_line_args=len(sys.argv) - 1 
if command_line_args<2:
	print("This script has %s number of command line args."%(command_line_args))
	print("You do not have enough command line args, exiting...")
	exit()

# variable declaration
fname,lname=sys.argv[1],sys.argv[2]

pf.myfunc1(fname,lname)
