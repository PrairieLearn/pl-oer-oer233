define(["clientCode/PrairieBinary", "underscore"], function(PrairieBinary, _) {

    function PrairieMIPS() { }

    /*****************************************************************************/

    PrairieMIPS.prototype.numeric_registers = _.object(_.map(_.range(2, 32), 
        function(val) { return ["\\$"+val, val]; })
    );

    PrairieMIPS.prototype.named_registers = {
        // I'm not going to include $ra, as it is only really used for jr $ra,
        // and jr isn't one of the valid instructions
        "\\$v0":2, "\\$v1":3, "\\$a0":4, "\\$a1":5, "\\$a2":6, "\\$a3":7,
	"\\$t0":8,  "\\$t1":9,  "\\$t2":10, "\\$t3":11, 
        "\\$t4":12, "\\$t5":13, "\\$t6":14, "\\$t7":15,
	"\\$s0":16, "\\$s1":17, "\\$s2":18, "\\$s3":19, 
        "\\$s4":20, "\\$s5":21, "\\$s6":22, "\\$s7":23,
 	"\\$t8":24, "\\$t9":25,
        // Since there is no reason to do most functions with $sp (like
        // 'sll $t0, $sp, 4'), I will just leave it out until I come up with
        // a better solution
        // "$sp": 29
    };

    PrairieMIPS.prototype.pre_named_registers = {
        // I'm not going to include $ra, as it is only really used for jr $ra,
        // and jr isn't one of the valid instructions
        "$v0":2, "$v1":3, "$a0":4, "$a1":5, "$a2":6, "$a3":7,
	"$t0":8,  "$t1":9,  "$t2":10, "$t3":11, 
        "$t4":12, "$t5":13, "$t6":14, "$t7":15,
	"$s0":16, "$s1":17, "$s2":18, "$s3":19, 
        "$s4":20, "$s5":21, "$s6":22, "$s7":23,
 	"$t8":24, "$t9":25,
        // Since there is no reason to do most functions with $sp (like
        // 'sll $t0, $sp, 4'), I will just leave it out until I come up with
        // a better solution
        // "$sp": 29
    };

    PrairieMIPS.prototype.registerFormats = {
        "rtype": ["rd:11","rs:21","rs:16"], 
        "shift": ["rd:11","rs:16","sh:6"], 
        "ld": ["rd:16","mm:21"], 
        "st": ["rs:16","mm:21"], 
	"imm": ["rd:16","rs:21","im:0"], 
        "jr": ["rs:21"],
        "j": ["la:0"],
        "b": ["rs:21", "rs:21", "li:0"],
    };

    PrairieMIPS.prototype.instructions = [
        // R type instructions
        ["add", "rtype", 0, 0x20, "arith"],
        ["and", "rtype", 0, 0x24, "arith"],
        ["nor", "rtype", 0, 0x27, "arith"],
        ["or", "rtype", 0, 0x25, "arith"],
        ["sll", "shift", 0, 0x0, "arith"],
        ["srl", "shift", 0, 0x2, "arith"],
        ["sub", "rtype", 0, 0x22, "arith"],
        ["slt", "rtype", 0, 0x2a, "arith"],
        // I type instructions
        ["addi", "imm", 0x8, 0, "arith"],
        ["andi", "imm", 0xc, 0, "arith"],
        ["lw", "ld", 0x23, 0, "load"],
        ["lbu", "ld", 0x24, 0, "load"],
        ["ori", "imm", 0xd, 0, "arith"],
        ["sw", "st", 0x2b, 0, "store"],
        ["sb", "st", 0x28, 0, "store"],
        ["slti", "imm", 0xa, 0, "arith"],
        // J type instructions (and jr of course)
        // "j":["a"],
        // "jal":["a"],
        ["jr", "jr", 0, 0x08, "jump"],
        ["j", "j", 0x02, 0, "jump"],
        ["jal", "j", 0x03, 0, "jump"],
        ["beq", "b", 0x04, 0, "branch"],
        ["bne", "b", 0x05, 0, "branch"]
    ];

    /*****************************************************************************/

    /** Generate a random MIPS instruction

        @param {PrairieRandom} rand is a PrairieLearn random number generator
        @param {Array} instr_pool is an array of instruction objects, like this.instructions
        @param {Array} reg_pool is an array of register objects, like this.named_registers
        @return {Object} an object as shown in the comments below
    */
    PrairieMIPS.prototype.random_mips_instruction = function(rand, instr_pool, reg_pool, delimiter) {
        // Generates a random valid MIPS string along with dependence information. 
        // It will be something along the lines of
        // 
        // {instr: 'srl $a0, $s7, 2', dsts: ['$a0'], srcs: ['$s7'], bits: 0x00172082}
        // {instr: 'addi $t0, $t1, 10', dsts: ['$t0'], srcs: ['$t0'], bits: 0x2128000a}
        // 
        // etc...

        var instr = rand.randElem(instr_pool);
	var mnemonic = instr[0];
	var opcode = instr[2];
	var funct = instr[3];
	var inst_type = instr[4];
	var bits = 0;
	var args = this.registerFormats[instr[1]];
	var component = 0;
	delimiter = delimiter || "";

	var srcs = [];
	var dsts = [];
        var data = [];

        for (var i = 0 ; i < args.length ; i ++) {
            var datatype = args[i];
	    var bitShiftAmt = parseInt(datatype.slice(3));
            if (datatype[0] === 'r') {  // Register
                component = rand.randElem(Object.keys(reg_pool));
		if (datatype[1] == 's') {  srcs.push(component); }
		if (datatype[1] == 'd') {  dsts.push(component); }
 		bits = bits + (reg_pool[component] << bitShiftAmt);
            } else if (datatype[0] === 'i') { // Immediate (16 bits)
                component = rand.randInt(0, 255);
		bits = bits + (component << bitShiftAmt);
            } else if (datatype[0] === 'm') { // Memory (16 bits)
                component = rand.randInt(0, 255);
                register = rand.randElem(Object.keys(reg_pool));
		srcs.push(register); 
 		bits = bits + (reg_pool[register] << bitShiftAmt) + component;
		component = component + "(" + register + ")";
            } else if (datatype[0] === 'h') { // Shift Amount (5 bits)
                component = rand.randInt(0, 31);
		bits = bits + (component << bitShiftAmt);
            } else if (datatype[0] === 'l') { // Address (26 bits)
	        // Note: JAL don't treat $ra as a dest because we never track dependences on $ra.
                component = (datatype[1] == 'a') ? rand.randInt(0, 33554431) : rand.randInt(0, 63231);
		bits = bits + (component << bitShiftAmt);
		component = 'label' + rand.randInt(0, 100);
            }
            data.push(component);
        }
	bits |= (funct << 0);
	as_bits = PrairieBinary.asBinary(opcode, 6) + 
                  PrairieBinary.asBinary(bits, 26);
        data_string = data.join(", ");
        return { 'instr': mnemonic + '  ' + delimiter + data_string + delimiter, 
                 'bits': as_bits, 'dsts': dsts, 'srcs': srcs, 'type': inst_type};
    };


    /*****************************************************************************/

    return new PrairieMIPS();
});
