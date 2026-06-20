class CacheContainerTable {
    constructor(stage, inputTarget, cacheSpecs) {
        this.stage = stage; // Where to render the table
        this.inputTarget = inputTarget; // Where to place the serialized JSON for submission to server
        this.cacheSpecs = cacheSpecs; // Cache specifications
        this.cacheState = {};
    }

    render(cacheState) {
        if (cacheState) {
            this.cacheState = cacheState;
            this.renderProvidedData = true;
        } else {
            this.cacheState = {};
            this.renderProvidedData = false;
        }
        this.table = this.createCacheContainerTable();
        this.stage.append(this.table);
    }

    createCacheContainerTable() {
        let table = $("<table class='table text-center' style='width: 100%;'></table>");
        table.append(this.createHeaderRow());
        for (let i = 0; i < this.cacheSpecs.num_sets; i++) {
            table.append(this.createCacheTableRow(i));
        }
        return table;
    }

    createHeaderRow() {
        let headerString = "<td></td>";
        for (let i = 0; i < this.cacheSpecs.associativity; i++) {
            headerString += "<td>Way " + i.toString() + "</td>";
        }
        return $("<tr>" + headerString + "</tr>");
    }

    createCacheTableRow(setIndex) {
        let self = this;
        let tableCells = [];
        for (let i = 0; i < self.cacheSpecs.associativity; i++) {
            // Create the table cell with an input inside
            let tableCell = self.renderProvidedData ? self.createNormalCell(setIndex, i) : self.createInputField(setIndex, i);
            tableCells.push(tableCell);
        }

        let setIndexLabel = $("<td><b>Set " + setIndex + " </b></td>");
        return $("<tr></tr>").append(setIndexLabel, tableCells);
    }

    createNormalCell(setIndex, way) {
        let self = this;
        if (!self.cacheState[setIndex] || !self.cacheState[setIndex][way]) {
            return $("<td></td>");
        }
        let tableCell = $("<td></td>").text(self.cacheState[setIndex][way]);
        return tableCell;
    }

    createInputField(setIndex, way) {
        let self = this;
        let inputField = $("<input>", {
            type: "text",
            class: "form-control" 
        });
        // Have the input field detect when the tag or set index has been dropped
        // onto it, take the value and make it the value in the input box itself

        inputField.droppable({
            drop: function (event, ui) {
                let draggedItem = $(ui.draggable);
                $(this).val(draggedItem.data("value"));
                self.parseTable();
            }
        });
        inputField.data("way", way);
        inputField.data("setIndex", setIndex);
        inputField.on("input", () => self.parseTable());
        let tableCell = $("<td></td>").append(inputField)
        return tableCell;
    }

    parseTable() {
        let self = this;
        let cacheTagEntries = self.table.find("input")
            .filter((index, item) => item.value.length > 0);

        cacheTagEntries.each((index, item) => {
            let entry = $(item);
            let setIndex = entry.data("setIndex");
            let way = entry.data("way");
            // Update the cache state
            self.cacheState[setIndex] = self.cacheState[setIndex] || {}; // Initialize for set if not already set
            self.cacheState[setIndex][way] = entry.val();
        });
        self.inputTarget.val(JSON.stringify(self.cacheState));
    }
}