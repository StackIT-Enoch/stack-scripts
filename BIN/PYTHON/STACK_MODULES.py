#!/usr/bin/python

import os
import sys
import shutil

def backup_f_d(a,b):
	print("Copying {} to {}...\n" .format(a,b))

	if os.path.isfile(a):
		new_path=shutil.copy2(a,b)
	else:
		if os.path.isdir(os.path.join(b,a)):
			os.system('rm -r {}' .format(os.path.join(b,a),b))

		new_path=shutil.copytree(a,os.path.join(b,a))

	print("Copied {} to {}!\n" .format(a,b))
	print("Showing contents of {}" .format(b))
	os.system('ls -ltr {}' .format(b))

if __name__=="__main__":
	arg_count=len(sys.argv) - 1
	if arg_count < 2:
		print("Usage: {} <src> <dst>" .format(sys.argv[0]))
		exit()

	src=sys.argv[1]
	dst=sys.argv[2]
	backup_f_d(src,dst)
