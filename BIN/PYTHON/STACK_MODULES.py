#!/usr/bin/python

import os
import shutil

def backup_f_d(a,b):
	print("Copying {} to {}...\n" .format(a,b))

	try:
		if os.path.isfile(a):
			shutil.copy2(a,b)
		else:
			dst_path=os.path.join(b,os.path.basename(a))
			if os.path.isdir(dst_path):
				shutil.rmtree(dst_path)
			shutil.copytree(a,dst_path)
	except Exception as e:
		print("Error occurred while copying {} to {}: {}!" .format(a,b,e))
		exit(1)

	print("Copied {} to {}!\n" .format(a,b))
	print("Showing contents of {}" .format(b))
	os.system('ls -ltr {}'.format(b))

def backup_db(RUNNER,DBNAME,SCHEMA,DIRECTORY):	
	# Variable definitions
	dumpfile="expdp_{}_{}.dmp" .format(SCHEMA,RUNNER)
	logfile="expdp_{}_{}.log" .format(SCHEMA,RUNNER)
	parfile="expdp_{}_{}.par" .format(SCHEMA,RUNNER)

	# Check if database exists
	if os.system("grep -q {} /etc/oratab" .format(DBNAME)) != 0:
		print("Database {} not found on this server!" .format(DBNAME))
		print("Exiting...")
		exit(1)

	# Check if database is running
	if os.system("ps -ef | grep -q pmon | grep -q {}" .format(DBNAME)) != 0:
		print("Database {} is not running on this server!" .format(DBNAME))
		print("Exiting...")
		exit(1)

	# Check if database is open
	os.system("""sqlplus -s /@enoch_apexdb << 'EOF'
spool dbcheck.log
select status from v$instance;
spool off
exit;
EOF""")
	if os.system("grep -q OPEN dbcheck.log") != 0:
		print("Database {} is not open!" .format(DBNAME))
		print("Exiting...")
		exit(1)

	print("Database {} is running and open on this server!\n" .format(DBNAME))
	print("Backing up database {} for schema {}...\n" .format(DBNAME,SCHEMA))

	# Describe par file content
	par_content="""USERID=/@enoch_apexdb
DUMPFILE={}
LOGFILE={}
SCHEMAS={}
DIRECTORY={}""".format(dumpfile,logfile,SCHEMA,DIRECTORY)

	# Write dynamically into par file
	fh=open("{}".format(parfile),'w+')
	fh.write("{}".format(par_content))
	fh.close()

	# Run expdp command with par file
	ENVFILE="/home/oracle/scripts/oracle_env_{}.sh".format(DBNAME)
	if os.system("source {} && expdp parfile={}".format(ENVFILE,parfile)) != 0:
		print("Error occurred while running expdp command!")
		exit(1)

	print("")
	print("Database backup completed!")

# Main function to prevent direct execution of this module
if __name__=="__main__":
	print("This is a module. Import it via the driver script.")
	exit(1)