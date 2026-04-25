#!/bin/bash

read -p "Please enter file/wildcard: " answer

for term in $answer; do
	files=$(ls -d *$term* 2>/dev/null)
	
	if [ -z $files ]; then
		echo "No matches for $term"
		continue
	fi

	echo "Matching files/directories for $term: "
	ls $files
	echo

	echo "Hiding files/directories..."

	for file in $files; do
		hidden=".$file"
		
		echo "Old file: $file"
		echo "New file: $hidden"

		mv $file $hidden
	done
	
	echo "All hidden: "
	ls -da .$term*
	echo
done

