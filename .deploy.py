#!/usr/bin/python

import subprocess as sp
import sys, os, argparse
from pathlib import Path

def parse_args():
    parser = argparse.ArgumentParser(description='Parse and deploy scripts.')
    parser.add_argument('--remote_destination', required=True, help='Remote server/destination')
    parser.add_argument('--code_lang', required=True, help='Language code is written in')
    parser.add_argument('--code_files', required=True, nargs='+', help='Files to be sent to remote server')
    parser.add_argument('--dry_run', required=False, action='store_true', help='Dry Run?')
    return parser.parse_args()

def get_current_branch():
    try:
        result=sp.run(['git','branch','--show-current'], capture_output=True, text=True)
        return result.stdout.strip()
    except sp.CalledProcessError:
        return None
    
def validate_files(code_files,code_lang):
    files_to_sync=[]

    for file in code_files:
        file_path=Path("..")/code_lang.upper()/file

        if not os.path.isfile(file):
            print(f"Error: {file} not found")
            sys.exit(1)
        
        files_to_sync.append(str(file_path))

        return files_to_sync
    
def dry_run(files_to_sync,remote_destination):
    command = [
        "scp",
        "-o", "HostKeyAlgorithms=+ssh-rsa",
        "-o", "PubkeyAcceptedAlgorithms=+ssh-rsa",
        "-o", "PubkeyAcceptedKeyTypes=+ssh-rsa",
        *files_to_sync,
        remote_destination
    ]

    print("\n--- DRY RUN ---")
    print("The following command would be executed:")
    print(" ".join(command))
    print("----------------\n")
    return command

def deploy_files(files_to_sync,remote_destination):
    command = [
        "scp",
        "-o", "HostKeyAlgorithms=+ssh-rsa",
        "-o", "PubkeyAcceptedAlgorithms=+ssh-rsa",
        "-o", "PubkeyAcceptedKeyTypes=+ssh-rsa",
        *files_to_sync,
        remote_destination
    ]

    try:
        result=sp.run(command, check=True, capture_output=True, text=True)
        print("All files deployed successfully")
        return result.stdout
    except sp.CalledProcessError as e:
        print(f"Deploy failed with code: {e.returncode}")
        if e.stderr:
            print(f"Error output: \n {e.stderr}")
        sys.exit(e.returncode)

if __name__=="__main__":
    args=parse_args()

    current_branch=get_current_branch()
    if current_branch:
        print(f"Active Git branch: {current_branch}")

    files_to_sync=validate_files(args.code_files,args.code_lang)

    if args.dry_run:
        dry_run(files_to_sync,args.remote_destination)
    else:
        deploy_files(files_to_sync,args.remote_destination)