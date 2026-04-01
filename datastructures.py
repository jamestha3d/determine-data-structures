from sys import argv
import ast

DATA_STRUCTURES={'Queue', 'Stack', 'PriorityQueue'}

OPERATIONS = ('insert', 'pop')


# trace_list = [('insert', 5), ('pop', 5),('insert', 0), ('pop', 0)]
trace_list = [('insert', 5), ('insert', 10), ('insert', 20), ('insert', 1), ('pop', 5)]

tmp = []

def identify_data_structure(traces: list[tuple[str, int]]):
	for action, number in traces:
		if action == 'insert':
			# do this
			tmp.append(number) #[5, 10]

		if action == 'pop':
			if tmp:
				if number != tmp[0]:
					DATA_STRUCTURES.remove('Queue')
					
	
				if number != tmp[-1]:
					DATA_STRUCTURES.remove('Stack')
	
				if number != min(tmp):
					DATA_STRUCTURES.remove('PriorityQueue')
	
				tmp.pop()



class TraceValidator:
	def __init__(self, traces):
		self.traces = traces

	def validate_traces(self):
		for action, number in self.traces:
			if action not in OPERATIONS:
				raise ValueError(f"Invalid operation: {action}")
			if not isinstance(number, int):
				raise ValueError(f"Invalid number: {number}")
			

if __name__ == "__main__":
	if len(argv) <= 1 :
		traces = trace_list
	else:
		traces = argv[1]
		while True:
			try:
				TraceValidator(traces).validate_traces()
				break
			except ValueError as e:
				print(e)
			traces = input("Enter the traces: ")
			traces = ast.literal_eval(traces) # convert from string to list of tuples
			
		
	identify_data_structure(traces)
	print("Possible data structures:", DATA_STRUCTURES)

