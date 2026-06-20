define(["underscore"], function(_) {

    // code:
    // 1 = remove the terminal
    // 2 = remove both the terminal and its complement
    // 3 = select a terminal whose complement is still in the pool
    // 4 = select a terminal whose complement is still in the pool & remove term.
    // 5 = select any terminal
    // 6 = remove the complement of the terminal
    // 7 = select a negated terminal
    
    // family = [And, Or, Not]
    // num_terminals = 2
    var equation_templates11 = [["5", "2+5", "25", "21+5"],                 // level0
                                ["(1+4)(1+5)", "14+15", "(25)'", "(2+5)'"]];// level1

    // num_terminals = 3
    var equation_templates12 = [["5", "2+5", "25", "1+25", "225"],          // level0
                                ["13+225", "2(1+45)", "2(2+5)", "2+2+5"]];  // level1
    
    // family = 2, 3: [Nand], [Nand, Not]
    // num_terminals = 2
    var equation_templates31 = [["5", "2^5", "(2^5)'"],          // level0
                                ["6^(2^5)", "(6^(2^5))'"]];      // level1
    // num_terminals = 3
    var equation_templates32 = [["2^(2^5)", "(2^(2^5))'"],       // level3
                                ["2^(2^5)'", "(2^(2^5)')'"]];    // level4
    
    // family = 4, 5: [Nor], [Nor, Not]
    // num_terminals = 2
    var equation_templates51 = [["7", "2/5", "(2/5)'"],          // level0
                                ["6/5", "(2/5)'"],               // level1
                                ["6/5", "(2/5)'"]];      // level2 theseneedhelp
                           // (6/(2/5)')' --> x + y' --> draws complicated solution
                           // x'/(y'/x')' --> xy --> VERY complicated solution especially family=4
    // num_terminals = 3
    var equation_templates52 = [["2/(2/5)", "(2/(2/5))'"],       // level3
                                ["2/(2/5)'", "(2/(2/5)')'"]];    // level4
    
    var equation_templates = {0: [equation_templates11, equation_templates12], 
                              1: [equation_templates31, equation_templates32], 
                              2: [equation_templates51, equation_templates52]};
    
    // this helper class keeps track of which terminals are still available
    // complements of terminals are stored as capital letters.
    // only supports terminal sets of up to 6 terminals

    var terminals1 = ["x", "X", "y", "Y", "z", "Z", "w", "W", "v", "V", "u", "U"];
    function Terminals(num_terminals, rand) {
        this.terminals = terminals1.slice(0, 2*num_terminals);
	this.rand = rand;
    }

    Terminals.prototype.get_random = function() {
        return this.rand.randElem(this.terminals);
    };
    Terminals.prototype.remove = function(term) {
        var index = this.terminals.indexOf(term);
        if (index != -1) {
            this.terminals.splice(index, 1);
        }
    };
    Terminals.prototype.output = function(term) {
        if (term == term.toUpperCase()) {
            return term.toLowerCase() + "'";
        }
        return term;
    };
    Terminals.prototype.complement = function(term) {
        if (term == term.toUpperCase()) {
            return term.toLowerCase();
        }
        return term.toUpperCase();
    };
    Terminals.prototype.get_random_has_complement = function() {
        var terms = this.terminals.slice(0);
        while (terms.length > 0) {
            var term = this.rand.randElem(terms);
            var index = terms.indexOf(this.complement(term));
            if (index != -1) {
                return term;
            }
            terms.splice(terms.indexOf(term), 1);
        }
        console.log("COULDN'T FIND A TERMINAL");
        return "g";
    };
    Terminals.prototype.remove_complement = function() {
        var term = this.rand.randElem(this.terminals);
        this.remove(this.complement(term));
        return term;
    };
    Terminals.prototype.select_complement = function() {
    	var term = rand.randElem(this.terminals);
    	if (term == term.toUpperCase()) {
    	    return term;
        }
    	return term.toUpperCase();
    };
    
// populates an expression template with terminals

    function expression() {
    };

    expression.prototype.getExpression = function(num_terminals, level, family, rand) {
        var etemplates = equation_templates[0];
        var etemplate_set = etemplates[num_terminals-2][level];
        var etemplate = rand.randElem(etemplate_set);
	// console.log(etemplate);
        var output = "";
        var terms = new Terminals(num_terminals, rand);
	// console.log(JSON.stringify(terms));
        // print etemplate
        for (var i = 0 ; i < etemplate.length ; i ++) {
            var c = etemplate[i];
            if (c == "1" || c == "2") {
                var term = terms.get_random();
                terms.remove(term);
                if (c == "2") {
                    terms.remove(terms.complement(term));
                }
                output += terms.output(term);
            } else if (c == "3" || c == "4") {
                var term = terms.get_random_has_complement();
                if (c == "4") {
                    terms.remove(term);
                }
                output += terms.output(term);
            } else if (c == '5') {
                output += terms.output(terms.get_random());
            } else if (c == '6') {
                term = terms.remove_complement();
                output += terms.output(term);
            } else if (c == '7') {
            	output += terms.output(terms.select_complement());
            } else {
                output += c;
            }
        }
        return output;
    };

    return new expression();
});
