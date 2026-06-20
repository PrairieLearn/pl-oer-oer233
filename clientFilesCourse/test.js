var _ = require("underscore");
var requirejs = require("requirejs");
var expression = requirejs("expression");
var eparser = requirejs("eparser");
var Generator = requirejs("circuit");

var rand = {};
rand.randInt = function(min, max, step) { 
    min = (min === undefined) ? 0 : min;
    max = (max === undefined) ? 10 : max;
    step = (step === undefined) ? 1 : step;
    var n = (max - min) / step + 1;
    /* jshint camelcase: false */
    var i = Math.floor(Math.random() * n);
    return min + i * step;
};
rand.randElem = function(arr, probs) {
    var n = arr.length;
    var i = this.randInt(0, n - 1);
    return arr[i];
};

var nt = rand.randInt(2,3);
var level = rand.randInt(0, 1);
var exp = expression.getExpression(nt, level, 1, rand);
exp = "x'y+xy'"; // "(xy)+x'";
console.log("equation: (" + nt + ", " + level + ") " + exp);

var tuple = eparser.parse(exp);
var terminals = tuple[0];
var graph = tuple[1];

    function NumberSet(rand, range) {
        this.rand = rand;
        this.range = range;
        this.used = [];
    };
    NumberSet.prototype.get = function() {
    	if ((2 * this.used.length) > this.range) { this.range *= 2; }
    	while (true) {
    	    num = rand.randInt(0, this.range-1);
    	    if (!this.used.indexOf(num) != -1) {
    	        this.used.push(num);
    	        return num;
            }
        }
    };

var ns = new NumberSet(rand, 100);
var num = ns.get();

console.log(JSON.stringify(graph));

var gen = new Generator(rand);
gen.generate_circuit(graph, "out");
console.log(JSON.stringify(gen));

//var verilog = gen.generate_verilog("circuit", "out", "x, y");
var schematic = gen.generate_schematic();


console.log(JSON.stringify(schematic));
// console.log(verilog);

