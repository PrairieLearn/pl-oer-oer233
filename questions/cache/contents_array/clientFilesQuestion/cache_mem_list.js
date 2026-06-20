class MemoryInstructionList {

    constructor(stage, memInstructions) {
        this.stage = stage;
        this.memInstructions = memInstructions;
        this.sourceContainers = [];
        this.addressHandler = {
            "addressComponents": this.getComponents,
            "rawAddress": this.parseAddressToComponents,
            "generated": this.generateAddressComponents
        };
    }

    render() {
        var sourceContainers = [];
        _.forEach(this.memInstructions, (instruction) => {
            // Create the instruction element, note it down, and add it to the stage
            let instructionElement = this.createInstructionElement(instruction);
            sourceContainers.push(instructionElement);
            this.stage.append(instructionElement);
            this.stage.append($("<br>"));
        });
        // Save the list of source containers when done. 
        this.containers = sourceContainers;
    }

    createInstructionElement(instruction) {
        if (instruction == null) {
            return null; // Broken instruction...
        }

        // Container holding content for this particular instruction.
        let instructionName = instruction.instruction.substring(0, 3);
        let instructionParams = instruction.instruction.substring(3);
        let instructionContainer = $("<div></div>", {
            class: "row instructionContainer text-center",
            text: instructionName + "$" + instructionParams.replace(/\$/g, "\\$") + "$"
        });
        // Create the draggable elements and their containers
        let draggableElementContainer = $("<div></div>", {
            class: "row"
        });
        let draggableTag = this.createElement("Tag", instruction.tag);
        this.makeElementDraggable(draggableTag)
        let setIndex = this.createElement("Set Index", instruction.setIndex);

        instructionContainer.append(draggableElementContainer);

        // Associate each cell with their value and add to the corresponding containers
        draggableTag.data("value", instruction.tag);
        setIndex.data("value", instruction.setIndex);
        draggableElementContainer.append(draggableTag, setIndex);
        return instructionContainer;
    }

    createElement(elementClass, elementContents) {
        let element = $("<div></div>", {
            class: "draggableElement col-md-3 col-md-offset-2",
            text: elementClass + ": " + elementContents
        });
        return element;
    }

    makeElementDraggable(element) {
        element.draggable({
            revert:true,
            revertDuration: 0
        });
    }
}