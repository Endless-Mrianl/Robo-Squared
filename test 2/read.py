def read_file(filename):
    with open(filename, 'r') as file:
        lines = file.readline()
        for line_number, line in enumerate(lines, start=1):
            line = line.strip()  # Remove trailing newline characters
            if line == '1':
                print(f"Line {line_number}: Value is 1")
            elif line == '0':
                print(f"Line {line_number}: Value is 0")
            else:
                print(f"Line {line_number}: Invalid value '{line}'")

# Example usage:
filename = 'meg.txt'  
read_file(filename)
