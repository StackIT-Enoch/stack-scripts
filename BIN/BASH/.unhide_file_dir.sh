#!/bin/bash

read -p "Please enter file/wildcard: " answer

for term in $answer; do
	files=$(ls -da ".$term"* 2>/dev/null)
	
	if [ -z $files ]; then
		echo "No matches for $term"
		continue
	fi

	echo "Matching files/directories for $term: "
	ls $files
	echo

	echo "Unhiding files/directories..."

	for file in $files; do
		new=$(echo "$file" | sed 's/\.//')
		
		echo "Old file: $file"
		echo "New file: $new"

		mv $file $new
	done
	
	echo "All unhidden: "
	ls -d *$term*
	echo
done

