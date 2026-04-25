#!/bin/bash

source /home/oracle/scripts/oracle_env_HERC.sh
DEST_DPUMP=/backup/AWSJAN26/DATAPUMP
DIRECTORY=DATA_PUMP_DIR
DEST_DB=HERC
SERV_NAME=ec2-54-152-190-208.compute-1.amazonaws.com
TS=04_05_2026_02_17_10
RUNNER=ENOCH
TAR_LIST="expdp_STACK_TEMP_JAN26_1_ENOCH_04_05_2026_01_33_57.tar
expdp_STACK_AYA_JAN26_ENOCH_04_05_2026_01_47_30.tar
expdp_STACK_TEMP_JAN26_1_ENOCH_04_05_2026_02_17_10.tar
expdp_STACK_AYA_JAN26_ENOCH_04_05_2026_02_17_10.tar"
PRAC_DIR=/home/oracle/scripts/practicedir_eno_jan26/BIN/BASH
TEMP_DIR="/home/oracle/scripts/practicedir_eno_jan26/BIN/BASH/tmp"
SCHEMALIST="/schemas.lst"
		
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

	echo "userid=stack_temp/stackinc" > ${PARFILE}
	echo "schemas=${schema}" >> ${PARFILE}
	echo "remap_schema=${schema}:${schema}_${RUNNER}" >> ${PARFILE}
	echo "dumpfile=${DUMP_FILE}" >> ${PARFILE}
	echo "logfile=${IMPDP_LOG}" >> ${PARFILE}
	echo "table_exists_action=replace" >> ${PARFILE}
	echo "directory=${DIRECTORY}" >> ${PARFILE}	
	
	impdp parfile=${PARFILE}

	echo "Imported schema: ${schema}"
done < ${SCHEMALIST}

echo "Exported all schemas!"
echo
echo "-----------Import complete---------------"
