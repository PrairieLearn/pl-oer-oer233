{
    var terminals = {x: false, y: false, z: false};
    var functions = {"or": function(o) { return o.x.eval() || o.y.eval(); },
                 "and": function(o) { return o.x.eval() && o.y.eval(); },
                 "not": function(o) { return !o.x.eval(); },
                 "nor": function(o) { return !(o.x.eval() || o.y.eval()); },
                 "nand": function(o) { return !(o.x.eval() && o.y.eval()); },
                 "number": function(o) { return o.x; },
                 "terminal": function(o) { return terminals[o.x]; },
                 "buf": function(o) { return o.x.eval(); },
    }

    function Expr(type, x, y) { this.type = type; this.x = x; this.y = y; };
    Expr.prototype.getTerminals = function() { return terminals; }
    Expr.prototype.setTerminals = function(terms) { terminals = terms; }
    Expr.prototype.eval = function() {
        return functions[this.type](this);
    };
    Expr.prototype.left  = function() {
        return (this.type != "number" && this.type != "terminal") ? this.x : undefined;
    };
    Expr.prototype.right = function() {
        return (this.type != "number" && this.type != "terminal" && this.type != "not" && this.type != "buf") ? this.y : undefined;
    };
    Expr.prototype.latency = function() {
    	if (this.type == "number") { return [0, 0]; }
    	if (this.type == "terminal") { return terminals[this.x]; }
	var left = this.left();
	var right = this.right();
	var latency = [10000, -10000];
	if (left !== undefined) {
	   var l_latency = left.latency();
	   latency = [Math.min(l_latency[0], latency[0]), Math.max(l_latency[1], latency[1])];
	} 
	if (right !== undefined) {
	   var r_latency = right.latency();
	   latency = [Math.min(r_latency[0], latency[0]), Math.max(r_latency[1], latency[1])];
	}
	for (var i = 0 ; i < 2 ; i ++) { latency[i] += this.delay; }
	return latency;
    };
    Expr.prototype.assign_delays = function(rand) {
    	if (this.type == "number" || this.type == "terminal") { return; }
	this.delay = rand.randInt(2, 7);
	if (this.left() !== undefined) { this.x.assign_delays(rand); }
	if (this.right() !== undefined) { this.y.assign_delays(rand); }
    };
}

start
  = additive:additive { if (additive.type == "terminal") { additive = new Expr("buf", additive); }  return [terminals, additive]; }

additive
  = left:multiplicative "+" right:additive { return new Expr("or", left, right); }
  / left:multiplicative "/" right:additive { return new Expr("nor", left, right); }
  / multiplicative

multiplicative
  = left:primary "*" right:multiplicative { return new Expr("and", left, right); }
  / left:primary right:multiplicative { return new Expr("and", left, right); }
  / left:primary "^" right:multiplicative { return new Expr("nand", left, right); }
  / primary

primary
  = secondary:secondary "'" { return new Expr("not", secondary);; }
  / secondary:secondary     { return secondary; }
secondary
  = integer
  / terminal
  / "(" additive:additive ")" { return additive; }

integer "integer"
  = digits:[01] { return new Expr("number", [false, true][parseInt(digits, 10)]); }

terminal
  = letter:[xyz] { return new Expr("terminal", letter); } 