import operator

def do_algebra(operator, operand):
    if len(operator) != len(operand) - 1 or len(operator) < 1 or len(operand) < 2:
        raise ValueError('Invalid input lists')
    def recursive_function(op_list, op_list_index, operand_list, operand_list_index):
        if op_list_index == len(op_list):
            return operand_list[-1]
        else:
            if op_list[op_list_index] == '+':
                return operand_list[operand_list_index] + recursive_function(op_list, op_list_index + 1, operand_list, operand_list_index + 1)
            elif op_list[op_list_index] == '-':
                return operand_list[operand_list_index] - recursive_function(op_list, op_list_index + 1, operand_list, operand_list_index + 1)
            elif op_list[op_list_index] == '*':
                return operand_list[operand_list_index] * recursive_function(op_list, op_list_index + 1, operand_list, operand_list_index + 1)
            elif op_list[op_list_index] == '//':
                return operand_list[operand_list_index] // recursive_function(op_list, op_list_index + 1, operand_list, operand_list_index + 1)
            elif op_list[op_list_index] == '**':
                return operand_list[operand_list_index] ** recursive_function(op_list, op_list_index + 1, operand_list, operand_list_index + 1)
    return recursive_function(operator, 0, operand, 0)