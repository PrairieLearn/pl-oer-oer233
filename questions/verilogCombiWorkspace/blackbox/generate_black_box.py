from __future__ import print_function
import json
import random
import string
import os
import sys
from Parsing import *
from eparser import *
from expression import *
import math
import zlib
from functools import reduce
from collections import OrderedDict

def print_truth_table(graph, terminals, terminals_map):
    output = ''
    num_combinations = int(math.pow(2,len(terminals)))
    for c in terminals: 
        output += ("%s" % terminals_map[c].terminal)
        output += ' '

    output += ("output\n")
    for i in range(num_combinations):
        num_terminals = len(terminals)
        for j in range(num_terminals):
            val = (i>>(num_terminals-1-j)) & 1
            output += str(val) + ' '
            terminals_map[terminals[j]].val = val

        output += ("%d" % graph.evaluate())
    return output

def get_solution_array(graph, terminals, terminals_map):
    output = []
    num_combinations = int(math.pow(2,len(terminals)))

    for i in range(num_combinations):
        num_terminals = len(terminals)
        for j in range(num_terminals):
            val = (i>>(num_terminals-1-j)) & 1
            terminals_map[terminals[j]].val = val

        output.append(1 if graph.evaluate() else 0)
    return output

def print_empty_truth_table(graph, terminals, terminals_map):
    output = ''
    output += "# change only the ? to the value 0 or 1\n"
    num_combinations = int(math.pow(2,len(terminals)))
    for c in terminals: 
        output += ("%s" % terminals_map[c].terminal)
        output += ' '

    output += ("output\n")
    for i in range(num_combinations):
        num_terminals = len(terminals)
        for j in range(num_terminals):
            val = (i>>(num_terminals-1-j)) & 1
            output += str(val) + ' '
            terminals_map[terminals[j]].val = val

        output += "?\n"
    return output

class number_set:
    def __init__ (self):
        self.used = set()
        self.range = 100

    def get(self):
        if 2*len(self.used) > self.range:
            self.range *= 2
        while True:
            num = random.randrange(0, self.range)
            if num not in self.used:
                self.used.add(num)
                return num


class circuit_generator:
    def __init__ (self, numset = None):
        # see http://effbot.org/zone/default-values.htm for an explanation
        self.numset = numset if numset is not None else number_set()
        self.gates = []
        self.wires = []

    def generate_circuit(self, graph, output):
        graph.output = output
        self.traverse(graph, self.generate)

    def traverse(self, graph, fun):
        fun(graph)
        if hasattr(graph, 'term1'):
            self.traverse(graph.term1, fun)
        if hasattr(graph, 'term2'):
            self.traverse(graph.term2, fun)

    def get_wire(self):
        name = "w%s" % self.numset.get()
        if len(name) == 2:
            name = name[0] + "0" + name[1]
        self.wires.append(name)
        return name

    def add_child(self, gate, child):
        if hasattr(child, 'terminal'):
            gate.append(child.terminal)
        elif gate[3] == child.type or child.type == 0:  # if this and its child are the same type, then merge
            if hasattr(child, 'term1'):
                self.add_child(gate, child.term1)
            if hasattr(child, 'term2'):
                self.add_child(gate, child.term2)
        else:
            wire = self.get_wire()
            child.output = wire
            gate.append(wire)


    def generate(self, node):
        if not hasattr(node, "output"):
            return
        type_num = node.type
        node_type = ["error", "not", "and", "or "][type_num]
        number = self.numset.get()
        name = "%s%s" % (node_type[0], number)

        gate = [number, name, node_type, type_num, node.output]

        if hasattr(node, 'term1'):
            self.add_child(gate, node.term1)
        if hasattr(node, 'term2'):
            self.add_child(gate, node.term2)

        self.gates.append(gate)

class letter_set:
    def __init__ (self):
        self.letters = string.ascii_lowercase   # "abcdefghijklmnopqrstuvw"

    def get(self):
        l = random.choice(self.letters)
        self.letters = self.letters.replace(l, "")
        return l

####  build funky nasty circuit
def build_funky_nasty_circuit(seed):
    #set random seed from netid
    number = zlib.adler32(seed.encode())
    random.seed(number)

    terminals2 = "xy"
    parser2 = Parser(spec, terminals2)
    terminals3 = "xyz"
    parser3 = Parser(spec, terminals3)


    null_circuits = ["(x+x')(z + y'y)", "z + yy' + x'x", "z(x'+x) + yy'",
                     "(zy + zy')(x'+x)", "zxy' + xyz + x'(zy + y'z)"]

    # initialization stuff
    cg = circuit_generator()
    ls = letter_set()
    inputs = OrderedDict()
    intermediates = OrderedDict()
    output_wire = ls.get()
    name = "blackbox"

    # get connector circuit, connect its inputs to wires, its output to output
    circuit = random.choice(null_circuits)
    parser3.scan(circuit)
    graph = parser3.start[0].final
    terminals_map = parser3.terminals
    for key in sorted(list(terminals_map.keys())):
        inputs[key] = ls.get()
        intermediate = cg.get_wire()
        intermediates[key] = intermediate
        terminals_map[key].terminal = intermediate

    cg.generate_circuit(graph, output_wire)

    for key in list(intermediates.keys()):
        etemplate3 = equation_templates3[-1]
        exp = get_expression(3, etemplate3, random.randrange(100000))
        parser3.reset()
        parser3.scan(exp)
        graph = parser3.start[0].final
        terminals_map = parser3.terminals
        for k in list(inputs.keys()):
            terminals_map[k].terminal = inputs[k]

#        if key == 'z':
#            if operation == "s":
#                return print_truth_table(graph, terminals3, terminals_map)
        cg.generate_circuit(graph, intermediates[key])



    output = ''
    output += ("module %s(%s, %s, %s, %s);\n" % (name, output_wire, inputs['x'], inputs['y'], inputs['z']))
    output += ("    output %s;\n" % output_wire)
    output += ("    input  %s, %s, %s;\n" % (inputs['x'], inputs['y'], inputs['z']))
    wires = cg.wires
    wires.sort()
    output += ("    wire   " + reduce(lambda x, y: "%s, %s" % (x, y), wires) + ";\n")

    gates = cg.gates
    for gate in gates:
        string = "    %s %s(%s" % (gate[2], gate[1], gate[4])
        for i in gate[5:]:
            string += ", %s" % i
        output += (string + ");\n")
    output += ("endmodule // %s" % name)

    result = { 'terminals': ''.join([terminals_map[c].terminal for c in terminals3]),
               'solution': get_solution_array(graph, terminals3, terminals_map),
               'verilog': output }                           
    return result

if __name__ == "__main__":
    print(json.dumps(build_funky_nasty_circuit(sys.argv[1])))
