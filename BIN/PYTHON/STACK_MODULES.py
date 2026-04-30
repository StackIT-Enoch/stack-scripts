#!/usr/bin/python

import os
import shutil

def backup_f_d(a,b):
	print("Copying {} to {}...\n" .format(a,b))

	if os.path.isfile(a):
		new_path=shutil.copy2(a,b)
	else:
		if os.path.isdir(os.path.join(b,a)):
			os.system('rm -r {}' .format(os.path.join(b,a),))

		new_path=shutil.copytree(a,os.path.join(b,a))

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

	try:
		ENVFILE="/home/oracle/scripts/oracle_env_{}.sh".format(DBNAME)
		os.system("source {} && expdp parfile={}".format(ENVFILE,parfile))
	except:
		print("Error occurred while running expdp command!")
		exit(1)

	print("")
	print("Database backup completed!")

if __name__=="__main__":
	print("This is a module. Import it via the driver script.")
	exit(1)