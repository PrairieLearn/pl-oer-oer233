define([], function() {
    
    // Initialized in coherence_init
    var canvas = null;                                                         
    // Canvas 2D context
    var context2D = null;   
    
    // The Coherence Control
    var MemoryCenter = null;                                                            
    // Processor List.
    var processorList = null;                                                  
    
    
    // The canvas dimensions
    var canvasX = 800;                                                          
    var canvasY = 600;
    
    // The border dimensions
    var borderX = 150;
    var borderY = 100;
    
    var memoryObjectNum = 0;
        
    function coherence_init(canvas_name, processorNum, mObjectNum, output_variables){

        // Initialize Canvas
        canvas = document.getElementById(canvas_name);
        // Get the 2D context for the Canvas.
        context2D = canvas.getContext("2d");                                    
        memoryObjectNum = mObjectNum;
        
        // Initialize the Memory
        MemoryCenter = new MCenter();
        // Draw the cache
        MemoryCenter.draw();
        
    
        // Initialize the empty array and put the processor ids.
        processorList = [];                                                     
        var i = 0;
        for(i = 0; i < processorNum; i++){
            p = new Processor();
            processorList.push(p);
            p.processorID = i;
        }
        
        // Place and draw the processors.
        place_processors();
        
    }
    
    function coherence_interpret_memory_center(mCent){
        var i = 0;
        for(i = 0; i < memoryObjectNum; i++){
            
            MemoryCenter.memoryObjectOverallList[i].setState(mCent["" + i]["State"]);
            MemoryCenter.memoryObjectOverallList[i].setValue(mCent["" + i]["Value"]);
            
        }
    }
    
    function coherence_interpret_process_list(pList){
        console.log(JSON.stringify(pList));
        var i = 0;
        var j =0;
        for(i = 0; i < processorList.length; i++){
            for(j = 0; j < memoryObjectNum; j++){
                processorList[i].memoryObjectList[j].setState(pList["" + i][j]["State"]);
                processorList[i].memoryObjectList[j].setValue(pList["" + i][j]["Value"]);
            }
        }
    }
    
    
    function place_processors(){
        // Hard coded to run for a maximum of 6 processors. 
        
        // The area that we will use to draw the processors
        var effectiveX = canvasX/1.2 - 2*borderX;                              
        var effectiveY = canvasY - 2*borderY;
        
        // Max out to 2 processors per column
        if(processorList.length < 2){
            // Special case for 1
            var indivY = (effectiveY - (borderY * (processorList.length - 1)))/processorList.length;
        } else {
            // var indivY = (effectiveY - (borderY * (columnNum - 1)))/columnNum;
            var indivY = (effectiveY - (borderY * (1)))/2;
        }
        
        // Works for 6 processors. Anymore tend to crowd out the screen.
        if(processorList.length <= 2){
            var xDiv = 0;
        }else if(processorList.length <= 4){
            var xDiv = Math.floor((processorList.length/3));
        }else if(processorList.length <= 6){
            var xDiv = Math.ceil((processorList.length/4));
        }else if(processorList.length <= 8){
            var xDiv = Math.ceil((processorList.length/5));
        }
        
        // Set the individual X for the processors
        var indivX = (effectiveX - (borderX * (xDiv)))/(xDiv + 1);
        
        // Counts for the rows and columns
        var countX = 0; 
        var countY = 0;
        
        var i =0;
        for( i = 0; i < processorList.length; i++){
            // Set the position of the center of the rectangle along the Y axis
            processorList[i].y = (countY*(indivY + borderY)) + indivY/2 + borderY;
            processorList[i].height = indivY;

            // Set the position of the center of the rectangel along the X axis
            processorList[i].x = (countX*(indivX + borderX)) + indivX/2 + borderX/2;
            processorList[i].width = indivX;
            
            // Draw
            processorList[i].draw();
            
            // Check to switch to the next ro
            if(i != 0 && (((i+1)%2) == 0)){
                countX++;
                countY = -1;
            }
            countY++;
        }
    }
    
    
    function clear_and_redraw(){
        // Clear the canvas
        context2D.clearRect(0, 0, canvasX, canvasY);
        //Draw the Memory
        MemoryCenter.draw();
        var i =0;
        for(i = 0; i < processorList.length; i++){
            // Draw the processors.
            processorList[i].draw();        
        }
        
    }
    
       
    function Processor(){
        this.processorID = -1;                                               // Set the default id to -1
        this.x = 100;                                                        // Set the default x position to 100
        this.y = 100;                                                        // Set the default y position to 100 
        this.width = 100;                                                    // Set the default width to 100
        this.height = 100;                                                   // Set the default height to 100
        this.memoryObjectList = [];
        
        /*
            Each index in the memory object list corresponds to the letter that will represent it when drawn.
            That is,
            0 -> A, 1 -> B, 2 -> C...
            
            Each entry will hold the string corresponding to the current state of the memory object in the processor.
            M -> Modified.
            S -> Saved.
            I -> Invalid.
        */
        
        var i = 0;
        this.mObj = null;
        for(i = 0; i < memoryObjectNum; i++){
            mObj = new MemoryObjectPair();
            mObj.setState('I');
            mObj.setValue(0);
            this.memoryObjectList.push(mObj);
        }
    }
    
    // Note: the draw is done with the x and y as the center of the rectangle
    // The rectanlge has width = width and height = height.

    Processor.prototype.draw = function(){
        context2D.strokeRect(this.x - (this.width/2), this.y - (this.height/2), this.width, this.height);              // Draw Border
        
        // Draw Processor ID
        context2D.font = '13px "Times New Roman", serif';
        var fontValue = 13;
        var oldFillStyle = context2D.fillStyle;
        var oldStrokeStyle = context2D.strokeStyle;
        context2D.fillStyle = context2D.strokeStyle = 'black';
        
        // Set up the width of the text and the position it so we can draw it neatly at the top center.
        var widthText = context2D.measureText(("Processor/Cache" + this.processorID)).width;                                     
        context2D.fillText("Processor/Cache" + this.processorID, (this.x - widthText/2), (this.y - this.height/2 + fontValue));

        // Count the number of memoryObjects drawn
        var countDrawn = 0;
        var correspondingText = "";
        // Draw Cache Contents.
        for(i = 0; i < memoryObjectNum; i++){
            var chr = String.fromCharCode(65 + i);
            chr = chr + " : ";
            correspondingText = this.memoryObjectList[i].getState() == 'M'? "Modified" : "Shared";
            if(this.memoryObjectList[i].getState() == 'I') continue;
            correspondingText = chr + " " + this.memoryObjectList[i].getValue() + " " + correspondingText;
            var widthText = context2D.measureText((correspondingText)).width;                                     
            context2D.fillText(correspondingText, (this.x - widthText/2), (this.y - this.height/2 + 3*fontValue + fontValue*countDrawn));
            countDrawn++;
        }
        
        context2D.fillStyle = oldFillStyle;
        context2D.strokeStyle = oldStrokeStyle;
    };
    
    function MCenter(){
        
        this.height = 150;                                                                     // Set the default height to be 150.     
        this.width = 150;                                                                      // Set the default width to be 150.
        this.x = canvasX - this.width/2 - borderX/2;                                             // Position it just off the edge of the canvas
        this.y = canvasY/2;                                                                    // Center it.
        this.memoryObjectOverallList = [];                                                     
        /*
            The overall state of each memory object.
            M - Modified
            S - Shared
            I - Free - not held by any cache.
        */
        
        var i = 0;
        for(i = 0; i < memoryObjectNum; i++){
            mObj = new MemoryObjectPair();
            mObj.setState('I');
            mObj.setValue(0);
            this.memoryObjectOverallList.push(mObj);
        }

    }
    
    MCenter.prototype.draw = function(){
        context2D.strokeRect(this.x - (this.width/2), this.y - (this.height/2), this.width, this.height);              // Draw Border
        
        // Draw Processor ID
        context2D.font = '15px "Times New Roman", serif';
        var fontValue = 15;
        var oldFillStyle = context2D.fillStyle;
        var oldStrokeStyle = context2D.strokeStyle;
        context2D.fillStyle = context2D.strokeStyle = 'black';

        // Set up the width of the text and the position it so we can draw it neatly at the top center.
        var widthText = context2D.measureText(("Memory")).width;                                     
        context2D.fillText("Memory", (this.x - widthText/2), (this.y - this.height/2 + fontValue));


        // Count the number of memoryObjects drawn
        var countDrawn = 0;
        var correspondingText = "";
        // Draw Cache Contents.
        for(i = 0; i < memoryObjectNum; i++){
            var chr = String.fromCharCode(65 + i);
            chr = chr + " : ";
            chr = chr + this.memoryObjectOverallList[i].getValue();
            var widthText = context2D.measureText((chr + correspondingText)).width; // Center it.                                     
            context2D.fillText(chr + correspondingText, (this.x - widthText/2), (this.y - this.height/2 + 3*fontValue + fontValue*countDrawn));
            countDrawn++;
        }

        
        context2D.fillStyle = oldFillStyle;
        context2D.strokeStyle = oldStrokeStyle;
    };
    

    // Memory Object - Holds both the state and the value of a Memory Object
    function MemoryObjectPair(){
        this.state = 'I';
        this.value = 0;
    }
    
    MemoryObjectPair.prototype.setState = function(newState){
        this.state = newState;
    };
    
    MemoryObjectPair.prototype.getState = function(){
        return (this.state);
    };

    MemoryObjectPair.prototype.setValue = function(newValue){
        this.value = newValue;
    };
    
    MemoryObjectPair.prototype.getValue = function(){
        return (this.value);
    };

    
    return{
        redraw: clear_and_redraw,
        interpret_memory: coherence_interpret_memory_center,
        interpret_processor_list: coherence_interpret_process_list,
        init: coherence_init,
    };

});