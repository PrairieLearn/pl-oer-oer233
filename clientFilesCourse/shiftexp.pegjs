{
    var terminals = {z: false};
    var functions = {"or": function(o) { return o.x.eval() | o.y.eval(); },
                 "and": function(o) { return o.x.eval() & o.y.eval(); },
                 "lshift": function(o) { return (o.x.eval() << o.y.eval()); },
                 "rshift": function(o) { return (o.x.eval() >>> o.y.eval()); },
                 "number": function(o) { return o.x; },
                 "terminal": function(o) { return terminals[o.x]; },
    }

    function Expr(type, x, y) { this.type = type; this.x = x; this.y = y; };
    Expr.prototype.eval = function() {
        return functions[this.type](this);
    };
    Expr.prototype.left  = function() {
        return (this.type != "number" && this.type != "terminal") ? this.x : undefined;
    };
    Expr.prototype.right = function() {
        return (this.type != "number" && this.type != "terminal") ? this.y : undefined;
    };
    
}

start
  = orarg:orarg { return [terminals, orarg]; }

orarg
  = left:andarg "|" right:orarg { return new Expr("or", left, right); }
  / andarg

andarg
  = left:shiftitive "&" right:andarg { return new Expr("and", left, right); }
  / shiftitive

shiftitive
  = left:primary "<<" right:shiftitive { return new Expr("lshift", left, right); }
  / left:primary ">>" right:shiftitive { return new Expr("rshift", left, right); }
  / primary

primary
  = integer
  / terminal
  / "(" orarg:orarg ")" { return orarg; }

integer "integer"
  = "0x"digits:$[0-9a-f]+ { return new Expr("number", parseInt(digits, 16)); }
  / digits:$[0-9]+ { return new Expr("number", parseInt(digits, 10)); }
terminal
  = letter:[z] { return new Expr("terminal", letter); } 