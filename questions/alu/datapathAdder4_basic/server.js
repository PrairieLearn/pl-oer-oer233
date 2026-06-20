define(["underscore", "PrairieRandom", "PrairieGeom", "renderer"], function(_, PrairieRandom, PrairieGeom, renderer) {

    var server = {};

    server.getData = function(vid, info) {
        var rand = new PrairieRandom.RandomGenerator(vid);
	var sub = 0;
	var inputs = [{pos: 'left:615px; top:105px;', val: sub}];
	var outputs = [];
	var A = [], B = [], Bprime = [], Cin = [sub], Sum = [];
	var outputlocs = [];

	for (var i = 0 ; i < 4 ; i ++) { 
	  var a = rand.randInt(0, 1);
	  A.push(a);
	  var b = rand.randInt(0, 1); 
	  B.push(b);
	  var bprime = ((sub ? !b : b) ? 1 : 0);
	  // Bprime.push(bprime ? 1 : 0);
	  var sum = a + bprime + Cin[i];
	  Sum.push((sum % 2) ? 1 : 0);
	  Cin.push((sum >= 2) ? 1 : 0);
	  inputs.push({pos: 'left:' + (550 - i*138) + 'px; top:0px;', val: A[i]});
	  inputs.push({pos: 'left:' + (490 - i*138) + 'px; top:0px;', val: B[i]});
	  // inputs.push({pos: 'left:' + (465 - i*133) + 'px; top:136px;', val: bprime});
	  // inputs.push({pos: 'left:' + (507 - i*133) + 'px; top:220px;', val: Sum[i]});
	  // inputs.push({pos: 'left:' + (444 - i*133) + 'px; top:169px;', val: Cin[i+1]});
        }
	
        var params = {
	    inputs: inputs, 
	    outputlocs: outputlocs,
        };
        var trueAnswer = {
	    output1: Sum[0],
	    output2: Sum[1],
	    output3: Sum[2],
	    output4: Sum[3],
	    carry1: Cin[1],  
	    carry2: Cin[2],  
	    carry3: Cin[3],  
        };
        var questionData = {
            params: params,
            trueAnswer: trueAnswer,
        };
        return questionData;
    }

    server.gradeAnswer = function(vid, params, trueAnswer, submittedAnswer, options) {
        var score = .125;
	for (var x in trueAnswer) {
            if (trueAnswer[x] == submittedAnswer[x]) {
	        score += .125;
            }
        }
        var msg = "Sum: " + trueAnswer.output4 + trueAnswer.output3 + trueAnswer.output2 + trueAnswer.output1 + "   ";
	msg += "Carries: " + trueAnswer.carry3 + trueAnswer.carry2 + trueAnswer.carry1 + "   ";
        return {score: score, feedback: { msg: msg }};
    };

    return server;
});
