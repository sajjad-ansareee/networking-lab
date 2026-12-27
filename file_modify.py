def modify_file_content(file_name):
	with open(file_name, 'r') as file:
		old_lines=file.readlines()

	new_lines=[]
	for line in old_lines:
		if 's' in line:
			new_line=line[:-1]+'\tdon\n'
			new_lines.append(new_line)
		else:
			new_lines.append(line)

	with open(file_name, 'w') as file:
		file.writelines(new_lines)
