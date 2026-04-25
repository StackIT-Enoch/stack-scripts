#!/bin/bash

source /home/oracle/scripts/oracle_env_HERC.sh
DEST_DPUMP=/backup/AWSJAN26/DATAPUMP
DIRECTORY=DATA_PUMP_DIR
DEST_DB=HERC
SERV_NAME=ec2-54-152-190-208.compute-1.amazonaws.com
TS=04_14_2026_20_30_54
RUNNER=ENOCH
TAR_LIST="expdp_STACK_TEMP_ENOCH_04_14_2026_20_30_54.tar
expdp_STACK_AYA_JAN26_ENOCH_04_14_2026_20_30_54.tar"
PRAC_DIR=/home/oracle/scripts/practicedir_eno_jan26/BIN/BASH
TEMP_DIR="/home/oracle/scripts/practicedir_eno_jan26/BIN/BASH/tmp"
SCHEMALIST="/home/oracle/scripts/practicedir_eno_jan26/BIN/BASH/tmp/schemas.lst"
DB_USER=stack_temp
DB_PASS=stackinc
		
if ( ! grep ${DEST_DB} /etc/oratab )
then
   echo "The ${DEST_DB} database does not exist on this server."
   exit 1
fi

if ( ps -ef | grep pmon | grep ${DEST_DB} )
then
   echo "The ${DEST_DB} database instance is up and running."
else
   echo "THE ${DEST_DB} DATABASE IS DOWN!!!"
   exit 1
fi

DBCHECKLOG="${PRAC_DIR}/dbcheck.log"

sqlplus ${DB_USER}/${DB_PASS} << SQLEOF > ${DBCHECKLOG}
set echo on feedback on term on pagesize 0
select status from v\$instance;
exit
SQLEOF

if ( grep "OPEN" ${DBCHECKLOG} )
then
   echo "The database is open for import."
else
   echo "The database is not open. Import cannot occur."
   exit 1
fi
echo

cd ${DEST_DPUMP}/${DEST_DB}
	
for tar_file in ${TAR_LIST}
do
	dump_file=$(tar -tf ${tar_file} | grep '\.dmp')
	echo "Extracting ${dump_file}..."
	tar -xzf ${tar_file} ${dump_file}
	if [ $? -ne 0 ]
	then
		echo "Failed to extract ${tar_file}"
		exit 1
	fi
	echo "${dump_file} extracted.->>"
	rm ${tar_file}
done

echo "Extracted all dump files."
echo

while read -r schema
do
	echo "Importing schema: ${schema}"
	
	IMPDP_LOG="impdp_${schema}_${RUNNER}_${TS}.log"
	PARFILE="${PRAC_DIR}/impdp_${schema}_${RUNNER}_${TS}.par"
	DUMP_FILE="expdp_${schema}_${RUNNER}_${TS}.dmp"

	echo "userid=${DB_USER}/${DB_PASS}" > ${PARFILE}
	echo "schemas=${schema}" >> ${PARFILE}
	echo "remap_schema=${schema}:${schema}_${RUNNER}" >> ${PARFILE}
	echo "dumpfile=${DUMP_FILE}" >> ${PARFILE}
	echo "logfile=${IMPDP_LOG}" >> ${PARFILE}
	echo "table_exists_action=replace" >> ${PARFILE}
	echo "directory=${DIRECTORY}" >> ${PARFILE}	
	
	impdp parfile=${PARFILE}

	echo "Imported schema: ${schema}"
	find ${DEST_DPUMP} -maxdepth 1 -name "*${schema}_${RUNNER}*" -mtime +1 -exec rm {} \;
done < ${SCHEMALIST}

echo "Exported all schemas!"
echo
echo "-----------Import complete---------------"
