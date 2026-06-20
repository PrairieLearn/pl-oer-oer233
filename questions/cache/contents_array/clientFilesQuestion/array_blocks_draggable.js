class ArrayBlocksDraggable {

    constructor(stage, arrayBlocks) {
        this.stage = stage;
        this.arrayBlocks = arrayBlocks;
    }

    render() {
        let self = this;
        
        let arrayContainer = self.createArrayContainer();
        self.stage.append(arrayContainer)
        _.forEach(self.arrayBlocks, (arrayBlock) => {
            arrayContainer.append(self.createArrayBlockElement(arrayBlock));
        });
    }

    createArrayContainer() {
        let self = this;
        let container = $(self.stage);
        container.addClass("container arrayContainer");
        container.css("text-align", "center");
        let label = $("<div><h4><b><code>myArray</code></b></h4></div>")
        container.append(label);
        return container;

    }

    createArrayBlockElement(arrayBlock) {
        let self = this;
        if (arrayBlock == null) {
            return null;
        }
        // Create the draggable elements and their containers
        let draggableElementContainer = $("<div></div>", {
            class: "col justify-content-md-center"
        });
        let draggableArrayBlock = self.createElement("Array Entries", arrayBlock);
        self.makeElementDraggable(draggableArrayBlock);
        draggableArrayBlock.data("value", arrayBlock);
        draggableElementContainer.append(draggableArrayBlock);
        return draggableElementContainer;
    }

    createElement(elementClass, elementContents) {
        let element = $("<div></div>", {
            class: "draggableElement",
            style: "text-align: center",
            text: elementContents
        });
        return element;
    }

    makeElementDraggable(element) {
        element.draggable({
            revert: true,
            revertDuration: 0
        });
    }
}