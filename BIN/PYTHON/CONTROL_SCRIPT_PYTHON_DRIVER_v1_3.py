#!/usr/bin/python

import STACK_MODULES as sm
import os
import sys

arg_count=len(sys.argv) - 1
if arg_count < 1:
	print("This script has %s number of comand line args" %(arg_count))
	print("exiting this script")
	exit ()

src,dst=sys.argv[1],sys.argv[2]

sm.backup_f_d(src,dst)
