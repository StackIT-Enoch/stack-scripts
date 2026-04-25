#!/bin/bash

read -p "What database alias are you testing? " db_alias

DB_NAME=$(echo ${db_alias} | sed 's/enoch_//')

source "/home/oracle/scripts/oracle_env_${DB_NAME^^}.sh"

sqlplus /@${db_alias} << EOF 
select username from dba_users where username like '%STACK_TEMP_JAN26%';
exit
EOF


