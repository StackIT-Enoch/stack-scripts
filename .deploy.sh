#!/bin/bash

DEST_SERV="oracle@onprem.stack-clixx.com"
DEST_PATH="/home/oracle/scripts/practicedir_eno_jan26/BIN"
CODE_LANG=$1
CODE_FILES=$2

echo "${CODE_FILES}" > ~/devops/app/tmp/deploy_files.txt
echo

echo "--- NOTE: This script will deploy code to $DEST_SERV ---"
echo "Path: $DEST_PATH/${CODE_LANG^^}/"
echo "## Make sure that you are deploying ONLY files you have touched. ##"
echo "If you are unsure, please review the list of files to be deployed and confirm before proceeding."
echo

BRANCH=$(git branch --show-current)
echo "Deploying from current branch: $BRANCH"
if [[ $BRANCH == "master" || $BRANCH == "development" ]]; then
    echo "Warning: You can only deploy from feature branches. \
    Please switch to a feature branch before deploying."
fi

files_to_sync=""
for file in $CODE_FILES; do
    file_path="../${CODE_LANG^^}/$file"
    if [[ ! -f ${file_path} ]]; then
        echo "Error: File ${file_path} does not exist."
        exit 1
    fi
    files_to_sync+=" ${file_path}"
done
echo ${files_to_sync}
echo

echo "NOTICE: This code is being deployed to $DEST_SERV for testing purposes ONLY."
echo "DO NOT deploy any code that is not intended for testing or that may cause issues on the server."
echo

<<comment
echo "Dry running to show what would be deployed..."
echo "The following file(s) will be deployed:"
rsync -avzic --delete --dry-run \
    -e "ssh -o BatchMode=no -o HostKeyAlgorithms=+ssh-rsa -o PubkeyAcceptedAlgorithms=+ssh-rsa" \
    ${files_to_sync} ${DEST_SERV}:${DEST_PATH}/${CODE_LANG^^}/
echo

echo "Please confirm that only the intended files are being deployed."
read -p "Continue with deployment? (y/n) " deploy_ok
[[ $deploy_ok == "y" ]] || exit 1
echo "Deploying to onprem.stack-clixx.com..."

rsync -avzic --delete \
    -e "ssh -o BatchMode=no -o HostKeyAlgorithms=+ssh-rsa -o PubkeyAcceptedAlgorithms=+ssh-rsa" \
    ${files_to_sync} ${DEST_SERV}:${DEST_PATH}/${CODE_LANG^^}/
comment

scp -o HostKeyAlgorithms=+ssh-rsa -o PubkeyAcceptedAlgorithms=+ssh-rsa -o PubkeyAcceptedKeyTypes=+ssh-rsa \
    ${files_to_sync} ${DEST_SERV}:${DEST_PATH}/${CODE_LANG^^}/

echo "Deployment complete!"
