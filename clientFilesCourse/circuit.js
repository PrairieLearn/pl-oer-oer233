define(["underscore"], function(_) {

    function NumberSet(rand, range) {
        this.rand = rand;
        this.range = range;
        this.used = [];
    };
    NumberSet.prototype.get = function() {
    	if ((2 * this.used.length) > this.range) { this.range *= 2; }
    	while (true) {
    	    num = this.rand.randInt(1, this.range - 1);
    	    if (this.used.indexOf(num) == -1) {
    	        this.used.push(num);
    	        return num;
            }
        }
    };

    function Generator(rand) {
        var numset = new NumberSet(rand, 100);
 	this.reset(numset, 1);
 	this.offsets = [[0], [-10, 10], [-15, 0, 15], [-15, -5, 5, 15]];
 	this.or_offsets = [[0], [5, 5], [3, 7, 3], [3, 6, 6, 3]];
 	this.lanes = {"x": 8, "y": 16, "z": 24, "wire": 30};
 	this.rails = {"x": 20, "y": 40, "z": 60};
    };

    Generator.prototype.reset = function(numset, family) {
	this.numset = numset;
	this.gates = [];
	this.wires = [];
	this.family = family;
    };

    Generator.prototype.generate_circuit = function(graph, output) {
	graph.output = output;
	graph.level = 0;
	this.traverse(graph, this.generate, 0);
    };

    Generator.prototype.traverse = function(graph, fun, level) {
    	// console.log(JSON.stringify(graph));			 
	fun.call(this, graph, level);
	var left = graph.left();
	if (left !== undefined) { this.traverse(left, fun, level+1); }
	var right = graph.right();
	if (right !== undefined) { this.traverse(right, fun, level+1); }
    };

    Generator.prototype.get_wire = function() {
        var num = this.numset.get();
	var name = (num < 10 ? "w0" : "w") + num;
	this.wires.push(name);
	return name;
    };

    Generator.prototype.add_child = function(gate, child) {
	var next_level = gate[5] + 1;
	if (child.type == "terminal") {
		gate.push(child.x);
        }
	// if this and its child are the same type (not nand/nor), then merge
	else if ((gate[3] == child.type && (gate[3] != "nand" && gate[3] != "nor")) || child.type == "buf") {
	    var left = graph.left();
	    if (left !== undefined) { 
	        this.add_child(gate, left); 
	    	left.level = next_level;
	    }
	    var right = graph.right();
	    if (right !== undefined) { 
	        this.add_child(gate, right); 
	    	right.level = next_level;
	    }
        } else {
	    var wire = this.get_wire();
	    child.output = wire;
	    child.level = next_level;
	    gate.push(wire);
        }
    }

    Generator.prototype.generate = function(node, level) {
	var node_type = node.type;
	if (node_type == "terminal") { return; }

	var number = this.numset.get();
	var name = node_type[0] + number;
	var gate = [number, name, node_type, node.delay, node.output, node.level];  

	var left = node.left();
	if (left !== undefined) { this.add_child(gate, left); }
	var right = node.right();
	if (right !== undefined) { this.add_child(gate, right); }

	this.gates.push(gate);
    }


    Generator.prototype.generate_verilog = function(name, output, inputs) {
	var verilog = [];
	verilog.push("module " + name + "(" + output + ", " + inputs + ");");
	verilog.push("   output "+ output + ";");
	verilog.push("   input  " + inputs + ";");
	if (this.wires.length > 0) {
	    this.wires.sort();
	    verilog.push("   wire   " + this.wires.join(", ") + ";");
        }
	verilog.push("");
	for (var i = 0 ; i < this.gates.length ; i ++) {
    	    var gate = this.gates[i];
	    if (gate[2] == "terminal") { continue; }
	    string = "   " + gate[2] + " " + gate[1] + "(" + gate[4];
	    for (var j = 6 ; j < gate.length ; j ++) {
		string += ", " + gate[j];
            }
	    verilog.push(string + ");");
        }
	verilog.push("endmodule // " + name);
	verilog.push("");
	return verilog
    }

    Generator.prototype.generate_schematic = function() {
	var terminal_wires = {"x":[-1, 0, 0], "y":[-1, 0, 0], "z":[-1, 0, 0]};  // (j, cheight_mod, offset) coordinates of previous attach
	var wires = {};
	// var schematic = "";
	// var gates = {"buf":"", "not":"", "and":"", "or ":"", "nand":"", "nor":""};
	var levels = [[], [], [], [], [], []];
        var objs = [];
        var lines = [];
        var joints = [];
	var gate_height = 50, gate_width = 60;

	for (var g = 0 ; g < this.gates.length ; g ++) {  // assign gates to levels
	    var gate = this.gates[g];
	    var level = gate[5];
	    levels[level].push(gate);
        }

	var cheight = 0, cwidth = 0;

	for (var i = 0 ; i < 6 ; i ++) {
	    var level = levels[i];
	    var num = level.length;
	    if (num > 0) {
		cwidth = i*100 + 150;
		cheight = Math.max(cheight, (num + 1) * 100);
	    }

	    for (var j = 0 ; j < num ; j ++) {
		var gate = level[j];
		var cheight_mod = (j+1.0)/(num+1);
		var cwidth_mod = 100*(i+1); 

		// draw the gate
		objs.push([gate[2].toUpperCase(), cwidth_mod, cheight_mod, gate[3]]);
		// gates[gate[2]] += "context.drawImage(%s, cwidth - %s, %s*cheight - gate_height/2, gate_width, gate_height);\n" % (string.upper(gate[2]), cwidth_mod, cheight_mod)

		// draw the wire coming out of this gate, if it is not the final output.
		// since we're drawing the circuit from right to left, we already know
		// where the wire goes to (the 3rd segment has already been drawn).
		// also, we know (by construction of these circuits) it only has 1 sink.
		if (gate[4][0] == "w") {   
		    var wire = wires[gate[4]];
		    lines.push([[2 + cwidth_mod - gate_width, cheight_mod, 0], 
		                [cwidth_mod - 100 + wire[0], cheight_mod, 0], 
		                [cwidth_mod - 100 + wire[0], wire[1], wire[2]]]);

		    // draw the horizontal segment
		    // gates[gate[2]] += "draw_line(context, cwidth + gate_width - 2 - %s , %s*cheight, cwidth - %s , %s*cheight);\n" % (cwidth_mod, cheight_mod, cwidth_mod - 100 + wire[0] - 1, cheight_mod)

		    // draw the vertical segment
		    // schematic += "draw_line(context, cwidth - %s , %s*cheight, cwidth - %s , %s*cheight + %s);\n" % (cwidth_mod - 100 + wire[0], cheight_mod, cwidth_mod - 100 + wire[0], wire[1], wire[2])
		} else {
		    lines.push([[cwidth_mod - gate_width + 3, cheight_mod, 0], 
		                [1, 0.5, 0]]);
		    // gates[gate[2]] += "draw_line(context, cwidth-100+gate_width-3, cheight/2, cwidth, cheight/2);\n"
		}

		// draw wires for the gate's inputs
		var nextlane = this.lanes["wire"];   // first non-terminal lane
		var num_inputs = gate.length - 6;
		for (var ii = 0 ; ii < num_inputs ; ii ++) {
		    var inp = gate[6+ii];
		    var offset = this.offsets[num_inputs-1][ii];
		    var flush = (gate[3] != 3) ? 2 : (2 + this.or_offsets[num_inputs-1][ii]);
		    
		    if (inp[0] != "w") {  // is a terminal (e.g., x, y, or z)
		    	// for these wires, we need to figure out if we need to draw rails
		    	// (the horizontal lines from the left hand edge) or put in joints
		    	var lane = this.lanes[inp];
		    	if (terminal_wires[inp][0] == -1) {  // first wire, draw rail and label
		    	    lines.push([[0, 0, this.rails[inp]], 
		                        [cwidth_mod+lane, 0, this.rails[inp]]]);

		    		// schematic += "draw_line(context, 0, %s, cwidth - %s, %s);\n" % (this.rails[inp], cwidth_mod+lane, this.rails[inp])
		    		
		    	} else if (terminal_wires[inp][0] != i) { // need to put a joint on rail
		    		// schematic += "draw_circle(context, cwidth - %s, %s, 2);\n" % (cwidth_mod+lane, this.rails[inp])
				joints.push([cwidth_mod+lane, 0, this.rails[inp]]);
		    	} else { // need to put a joint on line from rail at the previous gate
		    		// schematic += "draw_circle(context, cwidth - %s, %s*cheight + %s, 2);\n" % (cwidth_mod+lane, terminal_wires[inp][1], terminal_wires[inp][2])
				joints.push([cwidth_mod+lane, terminal_wires[inp][1], terminal_wires[inp][2]]);

		        }

		    	terminal_wires[inp] = [i, cheight_mod, offset];
		    		
		    	// draw vertical wire (might be redundant if overlapped by later wire)
		    	lines.push([[cwidth_mod+lane, 0, this.rails[inp]], 
		                    [cwidth_mod+lane, cheight_mod, offset]]);
		    	// schematic += "draw_line(context, cwidth - %s, %s, cwidth - %s, %s*cheight + %s);\n" % (cwidth_mod+lane, this.rails[inp], cwidth_mod+lane, cheight_mod, offset+1)
		    
		    } else { // not a terminal
		    	if (wires[inp] !== undefined) {
		    	    lane = wires[inp][0];  // this shouldn't happen...  wire has 2 sinks
		    	} else { // assign it a lane, and record it so that we can connect to it
		    	    lane = nextlane;
		    	    wires[inp] = [lane, cheight_mod, offset]
		    	    nextlane += 6;
                        }
		    }
		    // draw horizontal wire going into gate's input
		    lines.push([[cwidth_mod+lane+1, cheight_mod, offset], 
		                [cwidth_mod-flush, cheight_mod, offset]]);
		    // gates[gate[2]] += "draw_line(context, cwidth - %s, %s*cheight + %s, cwidth - %s, %s*cheight + %s);\n" % (cwidth_mod+lane+1, cheight_mod, offset, cwidth_mod-flush, cheight_mod, offset);
		}
 	    }
        }

	// var size = "var cwidth = %s;\n var cheight = %s;\n" % (cwidth, cheight);
	// var canvas = "canvas.width  = cwidth; canvas.height = cheight - 50;\n";
	var t = 0;

	var terminal_pairs = [["x", 1], ["y", 2], ["z", 4]];
	for (var i = 0 ; i < terminal_pairs.length ; i ++) {
            var pair = terminal_pairs[i];
	    if (terminal_wires[pair[0]][0] != -1) {
	    	t += pair[1];
            }
	    // terms = "var draw_terminals = %s;\n" % t
	}

	// for gate in gates.keys():
	// 	schematic += "%s.onload = function() {\n" % string.upper(gate)
	// 	schematic += gates[gate]
	// 	schematic += "}\n"
		
	// return size + canvas + terms + schematic;
	return {"cwidth": cwidth, "cheight": cheight, "terms": t, "lines": lines, "objs": objs, "joints": joints};
    };

    return Generator;
});
