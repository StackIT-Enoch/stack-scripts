#!/bin/bash

source /home/oracle/scripts/oracle_env_SAMD.sh

sqlplus stack_temp/stackinc << EOF 
spool /home/oracle/scripts/practicedir_eno_jan26/BIN/BASH/schema_check.log
select username from dba_users where username like '%MIKE4%';

spool off
EOF

cat /home/oracle/scripts/practicedir_eno_jan26/BIN/BASH/schema_check.log
if ( grep "STACK_TEMP_MIKE4" "/home/oracle/scripts/practicedir_eno_jan26/BIN/BASH/schema_check.log" )
then	
	echo "found schema and runner"
else
	echo "not found"
	exit 1
fi
