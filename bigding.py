import time
import numpy
f=input("Type your filename you want to open: ")
#Jee!
variables={"pi()":numpy.pi,
"e()":numpy.e,
"tau()":numpy.pi * 2,
"False":"False",
"True":"True",
"version":"1.21.0"}
if f.lower().endswith(".bgd"):
	try:
		with open(f, "r") as fil:
			code = fil.read()
	except FileNotFoundError:
		print("that file doesn't exist!")
		time.sleep(2)
		v=False
	except PermissionError:
		print("Access denied.")
		v=False
		time.sleep(2)
	except Exception as error:
		print("An unexpected error occurred:", error)
		v=False
	else:
		v=True
elif not f.lower().endswith(".bgd"):
	try:
		with open(f, "r") as fil:
			fil.read()
	except FileNotFoundError:
		print("that file doesn't exist and also has a second error, check it below: ")
	print("Invalid bigding file, if your code is valid bigding, please rename your file to .bgd")
	v=False
else:
	print("something unknown went wrong, the compiler is saying there's .bd at the end, and both not .bgd at the end, i don't know what to do.")
if v: 
	for line in code.splitlines():
		if line.strip() and not line.rstrip().endswith(";"):
			print("SyntaxError : missing semicolon (;)")
		line=line.strip()
		if (line.startswith("printed(\"") or line.startswith("printed('")) and line.endswith(");"):
			print(line[9:-3])
		if not line.find("=")==-1 and line.endswith(";"):
			num=line.find("=")
			h=line[:num].find('"')
			if h==-1:
				h1=line[:num].find("'")
				if h1==-1:
					variables[line[:num].strip()]=line[num+3:-2].strip()
		if (line.startswith("printer(")) and line.endswith(");"):
			try:
				print(str(variables[line[8:-2]]).strip())
			except KeyError:
				print(f"No such variable as {line[8:-2].strip()}")
		if (line.startswith("/&")):
			if not line.endswith("&/;"):
				print("invalid comment!")
			if line.endswith("&/;"):
				False
		if line=="newline();":
			print()
