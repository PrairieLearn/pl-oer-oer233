
// define(['underscore', "PrairieRandom", "PrairieGeom", 'serverCode/mustache'], function(_, PrairieRandom, PrairieGeom, mustache) {

//     var server = {};

//     server.facts = {ipc: "The program executes {{ipc}} instructions per cycle on average.", cpi: "When the program executes, each instruction takes {{cpi}} cycles on average.", instructions: "The program executes {{instructions}} dynamic instructions during its execution.", cycles: "The program takes {{cycles}} cycles to execute.", period: "The processor clock period is {{period}}.", frequency: "The processor runs at {{frequency}}."};

//     server.templates = [{freq: 1.0, facts: ["ipc", "instructions", "period"], valid: true}, 
//     		        {freq: 1.0, facts: ["cpi", "instructions", "period"], valid: true}, 
//     		        {freq: 1.0, facts: ["ipc", "instructions", "frequency"], valid: true}, 
//     		        {freq: 1.0, facts: ["cpi", "instructions", "frequency"], valid: true}, 
// 			{freq: 0.6, facts: ["ipc", "cycles", "period"], valid: true}, 
//     		        {freq: 0.6, facts: ["cpi", "cycles", "period"], valid: true}, 
//     		        {freq: 0.6, facts: ["ipc", "cycles", "frequency"], valid: true}, 
//     		        {freq: 0.6, facts: ["cpi", "cycles", "frequency"], valid: true}, 
//     		        {freq: 0.6, facts: ["cycles", "period"], valid: true}, 
//     		        {freq: 0.6, facts: ["cycles", "frequency"], valid: true}, 
//     		        {freq: 0.2, facts: ["cycles", "cpi"], valid: false}, 
//     		        {freq: 0.2, facts: ["cycles", "ipc"], valid: false}, 
//     		        {freq: 0.2, facts: ["cpi", "period"], valid: false}, 
//     		        {freq: 0.2, facts: ["ipc", "frequency"], valid: false}, 
//     		        {freq: 0.2, facts: ["instructions", "cpi"], valid: false}, 
//     		        {freq: 0.2, facts: ["instructions", "ipc"], valid: false}, 
//     		        {freq: 0.2, facts: ["instructions", "period"], valid: false}, 
//     		        {freq: 0.2, facts: ["instructions", "frequency"], valid: false}, 
//     		        {freq: 0.2, facts: ["instructions", "cycles"], valid: false}];

//     server.frequencies = ["kHz", "MHz", "GHz"];  // 10^3, 10^6, 10^9
//     server.periods = ["microseconds", "nanoseconds", "picoseconds"];  // 10^-6, 10^-9, 10^-12
//     server.periodValues = [.000001, .000000001, .000000000001]
//     server.freqNumbers = [1, 2, 2.5, 4, 5];
//     server.freqPowers = [1, 10, 100];

//     server.millions = [" million", " billion", " trillion"];  // 10^6, 10^9, 10^12
//     server.millionValues = [1000000, 1000000000, 1000000000000]

//     server.getData = function(vid) {
//         var rand = new PrairieRandom.RandomGenerator(vid);

// 	// -----   compute frequency / periods ---------------------------
// 	var freqNumber = rand.randElem(this.freqNumbers) * rand.randElem(this.freqPowers);
// 	var periodNumber = 1000.0 / freqNumber;
// 	var fIndex = rand.randInt(0, this.frequencies.length - 1);
// 	var frequency = freqNumber + " " + this.frequencies[fIndex];
// 	var period = periodNumber + " " + this.periods[fIndex];
// 	var periodValue = periodNumber * this.periodValues[fIndex];

//         var cpi = rand.randReal(0.5, 2.0);
// 	var ipc = 1.0 / cpi;

// 	// -----   compute # instructions / cycles  ----------------------
// 	var instructionsNumber = rand.randInt(1, 1000);
// 	var iIndex = rand.randInt(0, this.millions.length - 1);
// 	var instructions = instructionsNumber + this.millions[iIndex];
// 	var cycles = instructionsNumber * cpi;
// 	cycles = ((cycles > 100) ? cycles.toFixed(0) : cycles.toPrecision(3)) + this.millions[iIndex];
// 	var cyclesValue = instructionsNumber * cpi * this.millionValues[iIndex];
// 	var timeInSeconds = cyclesValue * periodValue;
		
// 	var data = {ipc: ipc.toPrecision(3), cpi: cpi.toPrecision(3), 
// 	    	    frequency: frequency, instructions: instructions, 
// 		    cycles: cycles, period: period};
//         var template = rand.randElem(this.templates, _.map(this.templates, function(x) { return x.freq; }));
// 	var facts = _.map(template.facts, function (fact) { 
// 	    var factTemplate = server.facts[fact];
// 	    var executedTemplate = mustache.to_html(factTemplate, data);
// 	    var fact = '<li>' + executedTemplate + '</li>';
// 	    return fact;
//         });
// 	rand.shuffle(facts);

//         var params = {
// 	    facts: facts.join(''), // JSON.stringify(data),
//         };
//         var trueAnswer = {
// 	    execTime: template.valid ? timeInSeconds.toPrecision(3) : "indeterminate number of",
//         };
//         var questionData = {
//             params: params,
//             trueAnswer: trueAnswer,
//         };
//         return questionData;
//     };

//     server.gradeAnswer = function(vid, params, trueAnswer, submittedAnswer, options) {
//         var score = 0, feedback = {};
// 	if (trueAnswer.execTime == "indeterminate number of") { 
// 	    if (submittedAnswer.execTime == "NA") { 
// 	        score = 1; 
//             }
// 	} else if (PrairieGeom.checkEqual(trueAnswer.execTime, submittedAnswer.execTime, 2e-2, 1e-8)) {
//             score = 1;
//         }
//         return {score: score, feedback: feedback};
//     };

//     return server;
// });
