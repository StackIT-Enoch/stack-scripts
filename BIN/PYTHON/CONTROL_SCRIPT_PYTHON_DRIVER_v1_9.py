#!/usr/bin/python

import STACK_MODULES_v1_9 as sm
import sys

FUNCTIONS=["gzipp", "backup_f_d", "backup_db", "import_db"]

def usage():
	print("Usage: python {} <function_name> <args>" .format(sys.argv[0]))
	print("Available functions:\n")
	print(FUNCTIONS)
	print(" ")

def prompts(function):
	if function == "gzipp":
		# Prompt for args
		filename=input("Enter filename to compress: ")
		option=input("Enter option (zip/unzip): ")
		
		# Call the function
		sm.gzipp(filename, option)

	elif function == "backup_f_d":
		# Prompt for args
		source=input("Enter source file/full path: ")
		destination=input("Enter destination directory: ")

		# Call the function
		sm.backup_f_d(source, destination)

	elif function == "backup_db":
		# Prompt for args
		runner=input("Enter runner name: ")
		dbname=input("Enter database name: ")
		schema=input("Enter schema name: ")
		directory=input("Enter directory name: ")

		# Call the function
		sm.backup_db(runner, dbname, schema, directory)

	elif function == "import_db":
		# Prompt for args
		runner=input("Enter runner name: ")
		dbname=input("Enter database name: ")
		schema=input("Enter schema name: ")
		directory=input("Enter directory name: ")
		zipfile=input("Enter zip file name/path: ")

		# Call the function
		sm.import_db(runner, dbname, schema, directory, zipfile)

	else:
		print("Invalid function name. Exiting...")
		sys.exit(1)

# Check if function name and arguments are provided
if len(sys.argv) < 2:
	usage()

	# Provide help option
	help_wanted=input("Do you need help? (y/n): ")
	if help_wanted == "y":
		function=input("Enter function name: ")
		prompts(function)
	else:
		print("Exiting...")
		sys.exit(1)

# Check if function name is provided but no arguments
elif sys.argv[1] in FUNCTIONS and len(sys.argv) == 2:
	function=sys.argv[1]

	print("Function {} selected, but provided no arguments.".format(function))
	print("Please provide the required arguments\n")
	prompts(function)

else:
	# Call the function
	try:
		function=sys.argv[1]

		if function == "gzipp":
			if len(sys.argv) != 4:
				print("Usage: {} gzipp <filename> <option>".format(sys.argv[0]))
				prompts(function)
			else:
				# Call the function
				print("Calling gzipp with filename: {} and option: {}...".format(sys.argv[2], sys.argv[3]))
				sm.gzipp(sys.argv[2], sys.argv[3])

		elif function == "backup_f_d":
			if len(sys.argv) != 4:
				print("Usage: {} backup_f_d <source> <destination>".format(sys.argv[0]))
				prompts(function)
			else:
				# Call the function
				print("Calling backup_f_d with source: {} and destination: {}...".format(sys.argv[2], sys.argv[3]))
				sm.backup_f_d(sys.argv[2], sys.argv[3])

		elif function == "backup_db":
			if len(sys.argv) != 6:
				print("Usage: {} backup_db <RUNNER> <DBNAME> <SCHEMA> <DIRECTORY>".format(sys.argv[0]))
				prompts(function)
			else:
				# Call the function
				print("Calling backup_db with the following: {}, {}, {}, {}".format(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]))
				sm.backup_db(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])

		elif function == "import_db":
			if len(sys.argv) != 7:
				print("Usage: {} import_db <RUNNER> <DBNAME> <SCHEMA> <DIRECTORY> <ZIPFILE>".format(sys.argv[0]))
				prompts(function)
			else:
				# Call the function
				print("Calling import_db with the following: {}, {}, {}, {}, {}".format(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6]))
				sm.import_db(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6])

		else:
			print("Cannot find {} in FUNCTIONS. Exiting...".format(sys.argv[1]))
			usage()
			prompts(function)
			sys.exit(1)

	except Exception as e:
		print("Error occurred while calling function {}!".format(function))
		print("Error: {}".format(e))
		sys.exit(1)