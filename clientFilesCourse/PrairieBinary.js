define(["sylvester", "underscore", "numeric"], function(Sylvester, _, numeric) {
    var $V = Sylvester.Vector.create;
    var $M = Sylvester.Matrix.create;
    var Vector = Sylvester.Vector;
    var Matrix = Sylvester.Matrix;

    function PrairieBinary() { 
    }

    /*****************************************************************************/

    /** Example constant
     */
    PrairieBinary.prototype.exampleConstant = 1;

    /*****************************************************************************/

    /** Compute the Hamming distance between two bitstrings

        @param {String} n a bitstring of length "len".
        @param {String} m a bitstring of length "len".
        @param {Number} len the number of bits in n and m.
        @return {Number} The Hamming distance between n and m.
    */
    PrairieBinary.prototype.hammingDistance = function(n, m, len) {
        var hd = 0; 
        for (var i = 0 ; i < len ; i ++) { 
	    if (n[i] != m[i]) {
	       hd ++; 
	    }
	}
	return hd;
    }

    /** Generate a random bitstring of length "len"

        @param {PrairieRandom} rand a PrairieRandom random number generator.
        @param {Number} len the number of bits in the desired bitstring
        @return {String} A random bitstring
    */
    PrairieBinary.prototype.binaryString = function(rand, len) {
        var str = "";
        for (var i = 0 ; i < len ; i ++) { str += rand.randInt(0, 1); }
        return str;
    }

    /** Count 1's in a bitstring

        @param {PrairieRandom} rand a PrairieRandom random number generator.
        @param {Number} len the number of bits in the desired bitstring
        @return {Number} number 
    */
    PrairieBinary.prototype.ones = function(n) {
        var ones = 0;
        for (var i = 0 ; i < n.length ; i ++) { 
	    if (n[i] == "1") { ones ++; }
	}
        return ones;
    }

    /** do an operation on each bit position
        @param {String} n a bitstring
        @param {String} m a bitstring of the same length as n
        @param {Function} f a function that takes two binary characters and returns a binary character
        @return {String} a resulting bitstring
    */
    PrairieBinary.prototype.foreachbit = function(n, m, f) {
        var out = "";
        for (var i = 0 ; i < n.length ; i ++) { 
	    out += f(n[i], m[i]);
	}
        return out;
    }

    /** Convert a number to an array of zero-extended bits (as a string)
        Handles lengths of upto 32b

        @param {Number} n the number to convert to a bitstring
        @param {Number} len the number of bits in the desired bitstring
        @return {String} binary number 
    */
    PrairieBinary.prototype.asBinary = function(n, len) {
        var untrimmed = "00000000000000000000000000000000" + n.toString(2);
        return untrimmed.slice(-len);
    }

    /** Convert a bit string to a new length by zero-extending and truncating
        Handles lengths of upto 32b

        @param {String} bitString an existing bit string
        @param {Number} len the number of bits in the desired bitstring
        @return {String} binary number 
    */
    PrairieBinary.prototype.zeroExtend = function(bitString, len) {
        var untrimmed = "00000000000000000000000000000000" + bitString;
        return untrimmed.slice(-len);
    }

    /**
        Functions added by Ashwin
    */


    /** Converts a non-negative decimal number to binary.
        Returns exactly the bitstring that represents the number, without leading zeros.

        @param {Number} decNum - The number in decimal format.
        @return {String} binary number
    */

    PrairieBinary.prototype.toBinary = function(decNum) {
        return parseInt(decNum,10).toString(2);
    }


    /** Converts a non-negative (unsigned) binary number to decimal.

        @param {String} binaryNum - The number in binary format.
        @return {Number} decimal number
    */

    PrairieBinary.prototype.toDecimal = function(binaryNum) {
        return parseInt(parseInt(binaryNum,2).toString(10));
    }


    /** Generates a random non-negative integer between the given minimum, and the given maximum.
        Excluding the given maximum.

        @param {PrairieRandom} rand a PrairieRandom random number generator.
        @param {Number} The upper limit
        @param {Number} The lower limit

        @return {Number} decimal number
    */

    PrairieBinary.prototype.generateNumber = function(rand, givenMax, givenMin) {
            var randomNumber = rand.randInt(givenMin, givenMax-1);
            return randomNumber;
    }



    /** Pads a string and returns it, having the length of the padding string
        Used for padding negative binary numbers.
        
        @param {String} The string that will be the padder
        @param {String}  The string to be padded

        @return {String} The padded String
    */
    PrairieBinary.prototype.padder = function(padString, originalString) {
        var result = (padString+originalString).slice(-padString.length);
        return result;
    }


    /** Converts the given number to its reprsentation in Two's Complement Binary
    
        @param {Number} The number to be converted

        @return {String} The converted number in Bianry.
    */

    PrairieBinary.prototype.toTCBinary = function(givenNum) {
        var TCBinary = (givenNum >>> 0).toString(2);
        TCBinary = TCBinary.substring(TCBinary.length - this.bitsCalcTc(givenNum), TCBinary.length);
        TCBinary = (givenNum > 0)? ("0" + TCBinary) : ("1" + TCBinary);
        return TCBinary;
    }

    /** Generates a random integer between the negative of, and the given maximum.
        Excluding the given maximum on either side.

        @param {PrairieRandom} rand a PrairieRandom random number generator.
        @param {Number} The upper limit

        @return {Number} decimal number
    */


    PrairieBinary.prototype.generateTCNum = function(rand, givenMax) {
        var max = this.generateNumber(rand, givenMax, 2);
        var randomNumber = rand.randInt(0, 1);
        var num = rand.randInt(2, max - 1);
        return (randomNumber == 0)? (num) : (-1*num);
    }

    /** Generates the minimum value of a Two's Complement integer of given length
        Returns it in decimal

        @param {Number} The length
        @return {Number} the decimal minimum value

    */

    PrairieBinary.prototype.generateMinofTcLength = function(length) {
        return -Math.pow(2,length-1);
    }


    /** Calculates the length of the binary number required to display the given number.
        Works for Non-negative integers only.

        @param {Number} the decimal value        
        @return {Number} The length
    */

    PrairieBinary.prototype.bitsCalcUnsigned = function(number) {
        var tempStr = "" + this.toBinary(number);
        return tempStr.length;
    }


    /** Calculates the length of the binary number required to display the given number.
        Works for Non-negative integers only.

        @param {Number} the decimal value        
        @return {Number} The length
    */

    PrairieBinary.prototype.bitsCalcTc = function(number) {
        if (number > 0) {
            return 1 + this.bitsCalcUnsigned(number); 
        } else {
            var curMin = 0;
            var count = 0;            
            do {
                count++;
                curMin = this.generateMinofTcLength(count);
            } while(curMin > number)
            return count;
        }
    }


    /** Calculates the maximum number that can be represented by a binary number of given length
        In Unsigned Binary

        @param {Number} The length        
        @return {Number} The decimal value        
    */

    PrairieBinary.prototype.generateMaxofUnsignedLength = function(length) {
        return Math.pow(2,length) - 1;
    }


    /** Calculates the maximum number that can be represented by a binary number of given length
        In Signed Binary

        @param {Number} The length        
        @return {Number} The decimal value        
    */

    PrairieBinary.prototype.generateMaxofTcLength = function(length) {
        return Math.pow(2,length-1) - 1;
    }



    /*****************************************************************************/

    return new PrairieBinary();
});
