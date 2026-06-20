class PLCacheVis {
    constructor(uuid, options, data) {
        this.uuid = uuid;
        var elementId = '#cachevis-' + uuid;
        this.element = $(elementId);
        if (!this.element) {
            throw new Error('Cache Visualizer ' + elementId + ' was not found!');
        }

        this.startAutoplayButton = this.element.find('.autoplay-btn');
        this.stopAutoplayButton = this.element.find('.autoplay-stop');
        this.nextAccessButton = this.element.find('.next-access');
        this.resetDataButton = this.element.find('.reset-data');
        this.accessHistoryText = this.element.find('.accessHistory');
        this.curAccess = this.element.find('.curAccess');
        this.accessHistoryButton = this.element.find('.accessHistoryBtn');

        // initialize data
        this.vis_data = data;
        this.bsize = options.bsize;
        this.sets = options.sets;
        this.asso = options.asso;
        this.varDims = JSON.parse(options.varDims);
        this.varSizes = JSON.parse(options.varSizes);
        // var this.minElemSize;
        this.maxNumHistory = 50;

        this.color_block_highlight = '#99ccff';
        this.color_background = '#e9ecef';
        this.color_hit = 'green';
        this.color_miss = 'red';
        this.color_set = 'white';
        this.length = 50;
        // var height, width, maxWidth;

        this.init_buttons();
        this.init_chart();
    };

    init_buttons() {
        var that = this;
        this.startAutoplayButton.click(function () {
            that.start_autoplay()
        });

        this.stopAutoplayButton.click(function () {
            that.stop_autoplay()
        });

        this.nextAccessButton.click(function () {
            that.next_access()
        });

        this.resetDataButton.click(function () {
            that.cachevis_reset()
        });

        this.accessHistoryButton.click(function () {
            that.accessHistoryButton.toggleClass("collapsed");
        });
    };

    start_autoplay() {
        this.startAutoplayButton.hide();
        this.stopAutoplayButton.show();
        this.nextAccessButton.addClass('disabled');
        var that = this;
        this.cachevisAutoplay = setInterval(function(){ that.next_access() }, 2000);
        this.next_access();
    };

    stop_autoplay() {
        this.stopAutoplayButton.hide();
        this.startAutoplayButton.show();
        this.nextAccessButton.removeClass('disabled');
        clearInterval(this.cachevisAutoplay);
    }

    reset_history() {
        this.accessHistoryText.html("No History Yet.");
        this.curAccess.html("N/A");
    }

    cachevis_reset() {
        this.stop_autoplay();
        this.reset_chart();
        this.reset_history();
        this.visualize();
    };

    init_chart() {
        // reset visualization
        this.reset_chart();

        // get this.minElemSize
        if (this.bsize > 16) {
            this.minElemSize = 1024;
            Object.keys(this.varSizes).forEach(function (key) {
                this.minElemSize = Math.min(this.varSizes[key], this.minElemSize);
                // make sure this.minElemSize is a pow of 2
                this.minElemSize = (this.minElemSize & (this.minElemSize - 1)) ? (this.minElemSize & (this.minElemSize - 1)) : this.minElemSize;
            });
        } else {
            this.minElemSize = 1;
        }
        this.bsize = parseInt(this.bsize / this.minElemSize);
        // set height and width
        this.height = (this.sets + 0.8) * this.length * this.asso + 2 * this.length;
        this.width = (this.bsize + 3) * this.length;
        this.maxWidth = document.getElementById('cachevis-'+this.uuid).clientWidth;
        // Call our visualize function
        this.visualize();
    };

    reset_chart() {
        // clean all
        d3.select("#chart-" + this.uuid).selectAll("*").remove();
    }

    visualize() {
        var that = this;
        // Boilerplate:
        var svg = d3.select("#chart-" + that.uuid)
            .append("svg")
            .attr("id", "svgContainer-" + that.uuid)
            .attr("class", "svg")
            .attr("viewBox", 0 + " " + 0 + " " + that.width + " " + that.height)
            .attr("width", Math.min(that.maxWidth, that.width))
            .append("g")
            .attr("transform", "translate(" + 0.8 * that.length + "," + 1.8 * that.length + ")");

        // Visual Encoding:
        // Cache blocks
        for (var way_num = 0; way_num < that.asso; way_num++) {
            var loc = []
            for (var i = 0; i < that.bsize; i++) {
                for (var j = 0; j < that.sets; j++) {
                    loc.push([i, j]);
                }
            }
            var blocksEnter = svg.selectAll()
                .data(loc)
                .enter()
                .append("g")
                .attr("transform", function (d) {
                    return "translate(" + (d[0] + 1) * that.length + "," + (d[1] * that.length + way_num * (that.sets + 1) * that.length) + ")"
                });
            blocksEnter
                .append('rect')
                .attr("opacity", 0.5)
                .attr("stroke", 'black')
                .attr("fill", '#e9ecef')
                .attr("width", that.length)
                .attr("height", that.length)
                .attr("class", function (d) {
                    return "blocks block" + d[0] + '_' + d[1] + ' set' + d[1];
                })
                .attr("id", function (d) {
                    return "block" + d[0] + '_' + d[1] + '_' + way_num + '-' + that.uuid;
                });
            blocksEnter
                .append('text')
                .attr("class", "texts")
                .attr('x', that.length / 2)
                .attr('y', that.length / 1.7)
                .attr('font-size', '87.5%')
                .attr("text-anchor", "middle")
                .attr("id", function (d) {
                    return "text" + d[0] + '_' + d[1] + '_' + way_num + '-' + that.uuid;
                });
            // LRU
            loc = []
            for (var i = 0; i < that.sets; i++) {
                loc.push([that.bsize, i]);
            }
            var LRUEnter = svg.selectAll()
                .data(loc)
                .enter()
                .append("g")
                .attr("transform", function (d) {
                    return "translate(" + (d[0] + 1) * that.length + "," + (d[1] * that.length + way_num * (that.sets + 1) * that.length) + ")"
                });
            LRUEnter
                .append('foreignObject')
                .attr('class', function (d) {
                    return 'LRUr' + d[1] + '-' + that.uuid;
                })
                .attr('id', function (d) {
                    return 'LRU' + d[1] + '_' + way_num + '-' + that.uuid;
                })
                .attr("width", that.length)
                .attr("height", that.length)
                .attr("visibility", 'hidden')
                .append('xhtml:div')
                .attr('align', 'center')
                .attr("style", "display: table-cell; text-align: center; vertical-align: middle; width: " + that.length + 'px;' + "height:" + that.length + 'px;')
                .append('xhtml:span')
                .attr('class', "badge color-purple1")
                .html('LRU');

            // x-axis
            loc = []
            for (var i = 0; i < that.bsize; i++) {
                loc.push([i, -1]);
            }
            var fontSize = Math.min(4 / parseInt(Math.log2(that.bsize * that.minElemSize)), 1);
            svg.selectAll()
                .data(loc)
                .enter()
                .append("g")
                .attr("transform", function (d) {
                    return "translate(" + (d[0] + 1) * that.length + "," + (d[1] * that.length + way_num * (that.sets + 1) * that.length) + ")"
                })
                .append('text')
                .attr('x', that.length / 2)
                .attr('y', that.length / 1.25)
                .attr('font-family', 'SFMono-Regular,Menlo,Monaco,Consolas,"Liberation Mono","Courier New",monospace')
                .attr('font-size', fontSize + 'em')
                .attr("text-anchor", "middle")
                .text(function (d) {
                    return (d[0] * that.minElemSize).toString(2).padStart(Math.log2(that.bsize * that.minElemSize), '0');
                });
            // y-axis
            loc = []
            for (var i = 0; i < that.sets; i++) {
                loc.push([-1, i]);
            }
            var fontSize = Math.min(4 / parseInt(Math.log2(that.sets)), 1);
            svg.selectAll()
                .data(loc)
                .enter()
                .append("g")
                .attr("transform", function (d) {
                    return "translate(" + (d[0] + 1) * that.length + "," + (d[1] * that.length + way_num * (that.sets + 1) * that.length) + ")"
                })
                .append('text')
                .attr('x', that.length / 2)
                .attr('y', that.length / 1.6)
                .attr('font-family', 'SFMono-Regular,Menlo,Monaco,Consolas,"Liberation Mono","Courier New",monospace')
                .attr('font-size', fontSize + 'em')
                .attr("text-anchor", "middle")
                .text(function (d) {
                    return d[1].toString(2).padStart(Math.log2(that.sets), '0');
                });
            // y-axis label
            svg.append('g')
                .attr("transform", "translate(0," + (way_num * (that.sets + 1) * that.length + that.length * that.sets) + ") rotate(270)")
                .append('text')
                .attr('x', that.length * that.sets / 2)
                .attr('font-weight', 'bold')
                .attr("text-anchor", "middle")
                .text('Set Index');
        }

        // x-axis label
        svg.append('g')
            .attr("transform", "translate(" + that.length + ",-" + that.length + ")")
            .append('text')
            .attr('x', that.length * that.bsize / 2)
            .attr('y', that.length / 4)
            .attr('font-weight', 'bold')
            .attr("text-anchor", "middle")
            .text('Block Offset');

        // mark LRU
        if (that.asso > 1) {
            for (var i = 0; i < that.sets; i++) {
                d3.select('#LRU' + i + '_' + (way_num - 1) + '-' + that.uuid)
                    .attr("visibility", "visible");
            }
        }

        // initialize data index
        that.idx = 0;

        // initialize access history
        that.accessHistory = new Array();
    };

    update_history(data) {
        var that = this;
        var isOverflowed = false;
        var historyList = new Object();
        Object.keys(that.varDims).forEach(function (d) {
            historyList[d] = "";
        });
        that.accessHistory.forEach(function (d) {
            let _string = d['hit'] ? `<span style="color:${that.color_hit};">H</span>` : `<span style="color:${that.color_miss};">M</span>`;
            historyList[d['varname']] += _string;
        });
        // add current access
        that.accessHistory.push(data);
        if (that.accessHistory.length >= that.maxNumHistory) {
            that.accessHistory.shift();
            isOverflowed = true;
        }
        let _string = data['hit'] ? `<span style="color:${that.color_hit};background-color:${that.color_background};">H</span>` :
            `<span style="color:${that.color_miss};background-color:${that.color_background};">M</span>`;
        historyList[data['varname']] += _string;
        let divText = `History of the latest ${that.maxNumHistory} accesses:<br><div style="font-family: monospace; letter-spacing:2px">`;
        Object.keys(that.varDims).forEach(function (d) {
            divText += `<code>${d}</code>:` + (isOverflowed ? '&#8230;' : ' ') + historyList[d] + '<br>';
        });
        divText += '</div>';
        that.accessHistoryText.html(divText);
    };

    next_access() {
        var self = this;

        var idx = self.idx;
        var d = self.vis_data;
        var varname = d[idx]['varname'];
        var elem_size = d[idx]['elem_size'];
        var hit = d[idx]['hit'];
        var index_bits = d[idx]['index_bits'];
        var offset_bits = parseInt(d[idx]['offset_bits'] / self.minElemSize);
        var block_num = d[idx]['block_num'];
        var elem_index = d[idx]['elem_index'];
        var LRU = d[idx]['LRU'];

        // select set
        d3.selectAll(".set" + index_bits)
            .transition()
            .delay(0)
            .attr('fill', self.color_set);
        // select block
        for (var i = 0; i < elem_size / self.minElemSize; i++) {
            d3.selectAll(".block" + (offset_bits + i) + '_' + index_bits)
                .transition()
                .delay(0)
                .attr('fill', self.color_block_highlight);
            d3.select("#block" + (offset_bits + i) + '_' + index_bits + '_' + block_num + '-' + self.uuid)
                .transition()
                .delay(500)
                .attr('fill', hit == true ? self.color_hit : self.color_miss);
        }
        // bring block into cache
        if (hit == false) {
            for (var i = 0; i < self.bsize; i++) {
                let elem_idx = elem_index.slice();
                // calculate current element index
                elem_idx[elem_idx.length - 1] += (~~(i * self.minElemSize / elem_size)) - (~~(offset_bits * self.minElemSize / elem_size))
                // hide invalid elements
                for (var _idx = elem_idx.length - 1; _idx >= 0; _idx--) {
                    let elem_dim = self.varDims[varname][_idx];
                    if (elem_idx[_idx] >= elem_dim) {
                        if (_idx != 0) {
                            elem_idx[_idx - 1] += ~~(elem_idx[_idx] / elem_dim);
                            elem_idx[_idx] = (elem_idx[_idx] % elem_dim);
                        }
                    } else if (elem_idx[_idx] < 0) {
                        if (_idx != 0) {
                            elem_idx[_idx - 1] += (~~(elem_idx[_idx] / (elem_dim + 1)) - 1);
                            elem_idx[_idx] = (elem_dim + (elem_idx[_idx] % elem_dim)) % elem_dim;
                        }
                    }
                }
                name = varname + '[' + elem_idx + ']';
                self.varDims[varname].forEach(function (elem_dim, index) {
                    if (elem_idx[index] >= elem_dim || elem_idx[index] < 0) {
                        name = '';
                    }
                });

                d3.select("#text" + i + '_' + index_bits + '_' + block_num + '-' + self.uuid)
                    .transition()
                    .delay(500)
                    .text(name)
                    .attr("font-style", 'italic');
            }
        }
        // mark LRU
        if (self.asso > 1) {
            d3.selectAll('.LRUr' + index_bits + '-' + self.uuid)
                .transition()
                .delay(1500)
                .attr("visibility", "hidden");
            d3.select('#LRU' + index_bits + '_' + LRU + '-' + self.uuid)
                .transition()
                .delay(1500)
                .attr("visibility", "visible");
        }
        // restore colors
        d3.selectAll(".blocks")
            .transition()
            .delay(1500)
            .attr("fill", self.color_background);
        // restore fonts
        d3.selectAll(".texts")
            .transition()
            .delay(1500)
            .attr("font-style", 'normal');

        // Current Access
        self.curAccess.html(varname + '[' + elem_index + ']');

        // Update History
        self.update_history(d[idx]);

        // increase data index
        self.idx++;
    }
};