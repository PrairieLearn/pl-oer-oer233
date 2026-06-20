/*
 Finite State Machine Designer (http://madebyevan.com/fsm/)
 License: MIT License (see below)

 Copyright (c) 2010 Evan Wallace

 Permission is hereby granted, free of charge, to any person
 obtaining a copy of this software and associated documentation
 files (the "Software"), to deal in the Software without
 restriction, including without limitation the rights to use,
 copy, modify, merge, publish, distribute, sublicense, and/or sell
 copies of the Software, and to permit persons to whom the
 Software is furnished to do so, subject to the following
 conditions:

 The above copyright notice and this permission notice shall be
 included in all copies or substantial portions of the Software.

 THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
 EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES
 OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
 NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT
 HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY,
 WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
 FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR
 OTHER DEALINGS IN THE SOFTWARE.
*/

define(["underscore"], function(_) {

  var linkCharSet = "";
  var outputVariables = "";

  function Link(a_ID, b_ID) {
    this.type = "Link";
    this.text = "";
    this.nodeA = a_ID;
    this.nodeB = b_ID;
    this.lineAngleAdjust = 0; // value to add to textAngle when link is straight line
  
    // make anchor point relative to the locations of nodeA and nodeB
    this.parallelPart = 0.5; // percentage from nodeA to nodeB
    this.perpendicularPart = 0; // pixels from line between nodeA and nodeB
  }

  Link.prototype.getAnchorPoint = function() {
    var _nodeA = getNodeByID(this.nodeA);
    var _nodeB = getNodeByID(this.nodeB);
    var dx = _nodeB.x - _nodeA.x;  
    var dy = _nodeB.y - _nodeA.y;
    var scale = Math.sqrt(dx * dx + dy * dy);
    return {
      'x': _nodeA.x + dx * this.parallelPart - dy * this.perpendicularPart / scale,
      'y': _nodeA.y + dy * this.parallelPart + dx * this.perpendicularPart / scale
    };
  };
  
  Link.prototype.setAnchorPoint = function(x, y) {
    var _nodeA = getNodeByID(this.nodeA);
    var _nodeB = getNodeByID(this.nodeB);
    var dx = _nodeB.x - _nodeA.x;
    var dy = _nodeB.y - _nodeA.y;
    var scale = Math.sqrt(dx * dx + dy * dy);
    this.parallelPart = (dx * (x - _nodeA.x) + dy * (y - _nodeA.y)) / (scale * scale);
    this.perpendicularPart = (dx * (y - _nodeA.y) - dy * (x - _nodeA.x)) / scale;
    // snap to a straight line
    if (this.parallelPart > 0 && this.parallelPart < 1 && Math.abs(this.perpendicularPart) < snapToPadding) {
      this.lineAngleAdjust = (this.perpendicularPart < 0) * Math.PI;
      this.perpendicularPart = 0;
    }
  };
  
  Link.prototype.getEndPointsAndCircle = function() {
    var _nodeA = getNodeByID(this.nodeA);
    var _nodeB = getNodeByID(this.nodeB);
    if (this.perpendicularPart == 0) {
      var midX = (_nodeA.x + _nodeB.x) / 2;
      var midY = (_nodeA.y + _nodeB.y) / 2;
      var start = _nodeA.closestPointOnCircle(midX, midY);
      var end = _nodeB.closestPointOnCircle(midX, midY);
      return {
        'hasCircle': false,
        'startX': start.x,
        'startY': start.y,
        'endX': end.x,
        'endY': end.y
      };
    }
    var anchor = this.getAnchorPoint();
    var circle = circleFromThreePoints(_nodeA.x, _nodeA.y, _nodeB.x, _nodeB.y, anchor.x, anchor.y);
    var isReversed = (this.perpendicularPart > 0);
    var reverseScale = isReversed ? 1 : -1;
    var startAngle = Math.atan2(_nodeA.y - circle.y, _nodeA.x - circle.x) - reverseScale * nodeRadius / circle.radius;
    var endAngle = Math.atan2(_nodeB.y - circle.y, _nodeB.x - circle.x) + reverseScale * nodeRadius / circle.radius;
    var startX = circle.x + circle.radius * Math.cos(startAngle);
    var startY = circle.y + circle.radius * Math.sin(startAngle);
    var endX = circle.x + circle.radius * Math.cos(endAngle);
    var endY = circle.y + circle.radius * Math.sin(endAngle);
    return {
      'hasCircle': true,
      'startX': startX,
      'startY': startY,
      'endX': endX,
      'endY': endY,
      'startAngle': startAngle,
      'endAngle': endAngle,
      'circleX': circle.x,
      'circleY': circle.y,
      'circleRadius': circle.radius,
      'reverseScale': reverseScale,
      'isReversed': isReversed
    };
  };
  
  Link.prototype.draw = function(c) {
    var stuff = this.getEndPointsAndCircle();
    // draw arc
    c.beginPath();
    if (stuff.hasCircle) {
      c.arc(stuff.circleX, stuff.circleY, stuff.circleRadius, stuff.startAngle, stuff.endAngle, stuff.isReversed);
    } else {
      c.moveTo(stuff.startX, stuff.startY);
      c.lineTo(stuff.endX, stuff.endY);
    }
    c.stroke();
    // draw the head of the arrow
    if (stuff.hasCircle) {
      drawArrow(c, stuff.endX, stuff.endY, stuff.endAngle - stuff.reverseScale * (Math.PI / 2));
    } else {
      drawArrow(c, stuff.endX, stuff.endY, Math.atan2(stuff.endY - stuff.startY, stuff.endX - stuff.startX));
    }
    // draw the text
    var isSelected = isSelectedLink(this);
    if (stuff.hasCircle) {
      var startAngle = stuff.startAngle;
      var endAngle = stuff.endAngle;
      if (endAngle < startAngle) {
        endAngle += Math.PI * 2;
      }
      var textAngle = (startAngle + endAngle) / 2 + stuff.isReversed * Math.PI;
      var textX = stuff.circleX + stuff.circleRadius * Math.cos(textAngle);
      var textY = stuff.circleY + stuff.circleRadius * Math.sin(textAngle);
      drawText(c, this.text, textX, textY, textAngle, isSelected);
    } else {
      var textX = (stuff.startX + stuff.endX) / 2;
      var textY = (stuff.startY + stuff.endY) / 2;
      var textAngle = Math.atan2(stuff.endX - stuff.startX, stuff.startY - stuff.endY);
      drawText(c, this.text, textX, textY, textAngle + this.lineAngleAdjust, isSelected);
    }
  };
  
  Link.prototype.containsPoint = function(x, y) {
    var stuff = this.getEndPointsAndCircle();
    if (stuff.hasCircle) {
      var dx = x - stuff.circleX;
      var dy = y - stuff.circleY;
      var distance = Math.sqrt(dx*dx + dy*dy) - stuff.circleRadius;
      if (Math.abs(distance) < hitTargetPadding) {
        var angle = Math.atan2(dy, dx);
        var startAngle = stuff.startAngle;
        var endAngle = stuff.endAngle;
        if (stuff.isReversed) {
          var temp = startAngle;
          startAngle = endAngle;
          endAngle = temp;
        }
        if (endAngle < startAngle) {
          endAngle += Math.PI * 2;
        }
        if (angle < startAngle) {
          angle += Math.PI * 2;
        } else if (angle > endAngle) {
          angle -= Math.PI * 2;
        }
        return (angle > startAngle && angle < endAngle);
      }
    } else {
      var dx = stuff.endX - stuff.startX;
      var dy = stuff.endY - stuff.startY;
      var length = Math.sqrt(dx*dx + dy*dy);
      var percent = (dx * (x - stuff.startX) + dy * (y - stuff.startY)) / (length * length);
      var distance = (dx * (y - stuff.startY) - dy * (x - stuff.startX)) / length;
      return (percent > 0 && percent < 1 && Math.abs(distance) < hitTargetPadding);
    }
    return false;
  };
  
  Link.prototype.keypress = function(keyCode) {
    var character = String.fromCharCode(keyCode);
    if (linkCharSet.indexOf(character) != -1) { 
      this.text += character;
    }
  }

//   function NodeLabel(nodeId) {
//     this.text = 'label';
//     this.nodeId = nodeId;
//   }

  function Node(x, y) {
    this.nodeId = nodeId++;
    this.x = x;
    this.y = y;
    this.mouseOffsetX = 0;
    this.mouseOffsetY = 0;
    // this.isAcceptState = false;
    this.isStartState = false;
    this.text = '';
    this.label = 'label';
  }

  Node.prototype.labelDraw = function(c, x, y) {
    var isSelected = isSelectedNodeLabel(this);
    if (isSelected) {
      c.fillStyle = c.strokeStyle = 'blue';
    }
    drawText(c, this.label, x, y, null, isSelected);
    if (isSelected) {
      c.fillStyle = c.strokeStyle = 'black';
    }
  };

  Node.prototype.labelKeypress = function(keyCode) {
    if (this.label.length > 10){
      return;
    }
    var character = String.fromCharCode(keyCode);
    this.label += character;
  };

  
  Node.prototype.setMouseStart = function(x, y) {
    this.mouseOffsetX = this.x - x;
    this.mouseOffsetY = this.y - y;
  };
  
  Node.prototype.setAnchorPoint = function(x, y) {
    if (!this.isStartState) {
      this.x = x + this.mouseOffsetX;
      this.y = y + this.mouseOffsetY;
    }
  };
  
  Node.prototype.draw = function(c) {
    // draw the circle
    c.beginPath();
    c.arc(this.x, this.y, nodeRadius, 0, 2 * Math.PI, false);
    c.stroke();
  
    // draw the text
    var isSelected = isSelectedNode(this);
    if ((this.text.length === 0) && !isSelected) {
       drawDefaultNodeText(c, this.x, this.y, null /* 'this' doesn't seem used */);
    } else { 
       var textToDraw = this.text; 
       if ((textToDraw.length >= 3) && (outputVariables.length > 1)) { 
       	   textToDraw = textToDraw.slice(0,3) + "; " + textToDraw.slice(3); 
       }
       drawText(c, textToDraw, this.x, this.y, null, isSelected);
    }

    this.labelDraw(c, this.x, this.y + nodeRadius * 1.25);
  
    if (this.isStartState) {  //  THIS IS START STATE !!!!
      c.beginPath();
      c.moveTo(this.x - nodeRadius - 20, this.y);
      c.lineTo(this.x - nodeRadius, this.y);
      c.stroke();
      drawArrow(c, this.x - nodeRadius, this.y, 0);
    }
  };
  
  Node.prototype.closestPointOnCircle = function(x, y) {
    var dx = x - this.x;
    var dy = y - this.y;
    var scale = Math.sqrt(dx * dx + dy * dy);
    return {
      'x': this.x + dx * nodeRadius / scale,
      'y': this.y + dy * nodeRadius / scale
    };
  };
  
  Node.prototype.containsPoint = function(x, y) {
    return (x - this.x)*(x - this.x) + (y - this.y)*(y - this.y) < nodeRadius*nodeRadius;
  };
  
  Node.prototype.keypress = function(keyCode) {
      var maxChars = 3*outputVariables.length;
      if (this.text.length >= maxChars) { return; }

      var character = String.fromCharCode(keyCode);
      var mod = this.text.length % 3;
      if (((mod === 0) && (outputVariables.indexOf(character) != -1)) ||
          ((mod === 1) && character === "=") ||
          ((mod === 2) && (character === "0" || character === "1" || character === "2" || character === "3"))) {
          this.text += character;
      }
  }
  
  function SelfLink(nodeID, mouse) {
    this.type = "SelfLink";
    this.text = "";
    this.node = nodeID;
    this.nodeA = nodeID;
    this.nodeB = nodeID;
    this.anchorAngle = 0;
    this.mouseOffsetAngle = 0;
  
    if (mouse) {
      this.setAnchorPoint(mouse.x, mouse.y);
    }
  }
  
  SelfLink.prototype.setMouseStart = function(x, y) {
    var _node = getNodeByID(this.node);
    this.mouseOffsetAngle = this.anchorAngle - Math.atan2(y - _node.y, x - _node.x);
  };
  
  SelfLink.prototype.setAnchorPoint = function(x, y) {
    var _node = getNodeByID(this.node);
    this.anchorAngle = Math.atan2(y - _node.y, x - _node.x) + this.mouseOffsetAngle;
    // snap to 90 degrees
    var snap = Math.round(this.anchorAngle / (Math.PI / 2)) * (Math.PI / 2);
    if (Math.abs(this.anchorAngle - snap) < 0.1) this.anchorAngle = snap;
    // keep in the range -pi to pi so our containsPoint() function always works
    if (this.anchorAngle < -Math.PI) this.anchorAngle += 2 * Math.PI;
    if (this.anchorAngle > Math.PI) this.anchorAngle -= 2 * Math.PI;
  };
  
  SelfLink.prototype.getEndPointsAndCircle = function() {
    var _node = getNodeByID(this.node);
    var circleRadius = 0.5 * nodeRadius;
    var circleX = _node.x + (1 + 1/3) * nodeRadius * Math.cos(this.anchorAngle);
    var circleY = _node.y + (1 + 1/3) * nodeRadius * Math.sin(this.anchorAngle);
    var startAngle = this.anchorAngle - Math.PI * 0.8;
    var endAngle = this.anchorAngle + Math.PI * 0.8;
    var startX = circleX + circleRadius * Math.cos(startAngle);
    var startY = circleY + circleRadius * Math.sin(startAngle);
    var endX = circleX + circleRadius * Math.cos(endAngle);
    var endY = circleY + circleRadius * Math.sin(endAngle);
    return {
      'hasCircle': true,
      'startX': startX,
      'startY': startY,
      'endX': endX,
      'endY': endY,
      'startAngle': startAngle,
      'endAngle': endAngle,
      'circleX': circleX,
      'circleY': circleY,
      'circleRadius': circleRadius
    };
  };
  
  SelfLink.prototype.draw = function(c) {
    var stuff = this.getEndPointsAndCircle();
    // draw arc
    c.beginPath();
    c.arc(stuff.circleX, stuff.circleY, stuff.circleRadius, stuff.startAngle, stuff.endAngle, false);
    c.stroke();
    // draw the text on the loop farthest from the node
    var textX = stuff.circleX + stuff.circleRadius * Math.cos(this.anchorAngle);
    var textY = stuff.circleY + stuff.circleRadius * Math.sin(this.anchorAngle);
    drawText(c, this.text, textX, textY, this.anchorAngle, isSelectedLink(this));
    // draw the head of the arrow
    drawArrow(c, stuff.endX, stuff.endY, stuff.endAngle + Math.PI * 0.4);
  };
  
  SelfLink.prototype.containsPoint = function(x, y) {
    var stuff = this.getEndPointsAndCircle();
    var dx = x - stuff.circleX;
    var dy = y - stuff.circleY;
    var distance = Math.sqrt(dx*dx + dy*dy) - stuff.circleRadius;
    return (Math.abs(distance) < hitTargetPadding);
  };
  
  SelfLink.prototype.keypress = function(keyCode) {
    var character = String.fromCharCode(keyCode);
    if (linkCharSet.indexOf(character) != -1) { 
      this.text += character;
    }
  }
  
  function TemporaryLink(from, to) {
    this.from = from;
    this.to = to;
  }
  
  TemporaryLink.prototype.draw = function(c) {
    // draw the line
    c.beginPath();
    c.moveTo(this.to.x, this.to.y);
    c.lineTo(this.from.x, this.from.y);
    c.stroke();
  
    // draw the head of the arrow
    drawArrow(c, this.to.x, this.to.y, Math.atan2(this.to.y - this.from.y, this.to.x - this.from.x));
  };
  
  function drawArrow(c, x, y, angle) {
    var dx = Math.cos(angle);
    var dy = Math.sin(angle);
    c.beginPath();
    c.moveTo(x, y);
    c.lineTo(x - 8 * dx + 5 * dy, y - 8 * dy - 5 * dx);
    c.lineTo(x - 8 * dx - 5 * dy, y - 8 * dy + 5 * dx);
    c.fill();
  }
  
  function canvasHasFocus() {
    return (document.activeElement || document.body) == document.body;
  }

  function drawDefaultNodeText(c, x, y, object) {
    c.font = '20px "Times New Roman", serif';
    var oldFillStyle = c.fillStyle;
    var oldStrokeStyle = c.strokeStyle;
    c.fillStyle = c.strokeStyle = 'gray';

    var text = ""; 
    _.each(outputVariables, function(o, i) { text += ((i > 0) ? "; " : "") + o + "=?"; });

    // center the text
    var width = c.measureText(text).width;
    x -= width / 2;
    c.fillText(text, x, y + 6);

    c.fillStyle = oldFillStyle;
    c.strokeStyle = oldStrokeStyle;
  }
  
  function drawText(c, originalText, x, y, angleOrNull, selected) {
    var isSelected = selected && !shift;
    text = originalText;
    c.font = '20px "Times New Roman", serif';
    var width = c.measureText(text).width;
  
    // center the text
    x -= width / 2;
  
    // position the text intelligently if given an angle
    if (angleOrNull != null) {
      var cos = Math.cos(angleOrNull);
      var sin = Math.sin(angleOrNull);
      var cornerPointX = (width / 2 + 5) * (cos > 0 ? 1 : -1);
      var cornerPointY = (10 + 5) * (sin > 0 ? 1 : -1);
      var slide = sin * Math.pow(Math.abs(sin), 40) * cornerPointX - cos * Math.pow(Math.abs(cos), 10) * cornerPointY;
      x += cornerPointX - sin * slide;
      y += cornerPointY + cos * slide;
    }
  
    // draw text and caret (round the coordinates so the caret falls on a pixel)
    if ('advancedFillText' in c) {
      c.advancedFillText(text, originalText, x + width / 2, y, angleOrNull);
    } else {
      x = Math.round(x);
      y = Math.round(y);
      c.fillText(text, x, y + 6);
      if (isSelected && caretVisible && canvasHasFocus() && document.hasFocus()) { 
        x += width;
        c.beginPath();
        c.moveTo(x, y - 10);
        c.lineTo(x, y + 10);
        c.stroke();
      }
    }
  }
  
  var caretTimer;
  var caretVisible = true;
  
  function resetCaret() {
    clearInterval(caretTimer);
    caretTimer = setInterval(function() { caretVisible = !caretVisible; draw() }, 500);
    caretVisible = true;
  }

  var canvas = null;
  var nodeRadius = 60;
  var snapToPadding = 6; // pixels
  var hitTargetPadding = 6; // pixels

  var active = false;

  var answer;
  var nodeId;
  var nodes;
  var links;
  
  function unpackState() {
    nodeId = answer.has("id") ? JSON.parse(answer.get("id")) : 0;
    nodes = answer.has("nodes") ? JSON.parse(answer.get("nodes")) : [];
    if (nodes.length === 0) {
      var node = new Node(70, canvas.height / 2);
      node.isStartState = true;
      node.label = "start";
      nodes.push(node);
    } else {
      _.each(nodes, function(node) { node.__proto__ = Node.prototype; });
    }
    links = answer.has("links") ? JSON.parse(answer.get("links")) : [];
    _.each(links, function(link) { 
      if (link.type === "Link") { link.__proto__ = Link.prototype; }
      else if (link.type === "SelfLink") { link.__proto__ = SelfLink.prototype; }
      else { console.log("unknown type: ", link.type); }
    });
  }

  function serialize() {
    var nodesStr = JSON.stringify(nodes);
    answer.set({'nodes': nodesStr, 'id': JSON.stringify(nodeId), 'links': JSON.stringify(links)});
  }

  var cursorVisible = true;
  var selectedObject = null; // either a Link or a Node
  var currentLink = null; // a Link
  var movingObject = false;

  function isSelectedNode(node) {
    return selectedObject && (selectedObject.type === "node") && (selectedObject.id === node.nodeId);
  }
  function isSelectedNodeLabel(nodelabel) {
    return selectedObject && (selectedObject.type === "label") && (selectedObject.id === nodelabel.nodeId);
  }
  function isSelectedLink(link) {
    return selectedObject && (selectedObject.type === "link") && 
        (selectedObject.nodeA === link.nodeA) && (selectedObject.nodeB === link.nodeB);
  }
  function getSelectedObject() {
    if (selectedObject.type === "link") {
      return _.find(getLinks(), function (link) { 
          return (selectedObject.nodeA === link.nodeA) && (selectedObject.nodeB === link.nodeB); 
        });
    }
    // type === "node" or type === "label"
    return _.find(getNodes(), function (node) { return node.nodeId === selectedObject.id; });
  }
  function getLinks() {
    return links;
  }
  function getLink(index) {
    return links[index];
  }
  function getNodes() {
    return nodes;
  }
  function getNode(index) {
    return nodes[index];
  }
  function getNodeByID(ID) {
    return _.find(nodes, function(node) { return node.nodeId === ID; });
  }

  function drawUsing(c) {
    c.clearRect(0, 0, canvas.width, canvas.height);
    c.save();
    c.translate(0.5, 0.5);
  
    _.each(getNodes(), function (node) {    
      c.lineWidth = 1;
      c.fillStyle = c.strokeStyle = isSelectedNode(node) ? 'blue' : 'black';
      node.draw(c);
    });
    _.each(getLinks(), function (link) {    
      c.lineWidth = 1;
      c.fillStyle = c.strokeStyle = isSelectedLink(link) ? 'blue' : 'black';
      link.draw(c);
    });
    if (currentLink != null) {
      c.lineWidth = 1;
      c.fillStyle = c.strokeStyle = 'black';
      currentLink.draw(c);  
    }
  
    c.restore();
  }

  var callback = null;
  function registerExportCallback(_callback) {
      callback = _callback;
  }
  
  function draw(updated) {
    if (updated) { serialize(); }
    unpackState();  
    drawUsing(canvas.getContext('2d'));
  }
  
  function selectObject(x, y) {
    var selectedNode = _.find(getNodes(), function (node) {    
      return node.containsPoint(x, y);
    });
    if (selectedNode) { 
      return { type: "node", id: selectedNode.nodeId }; 
    }
    selectedNode = _.find(getNodes(), function (node) {    
      return node.containsPoint(x, y - nodeRadius * .25 - 20);
    });
    if (selectedNode) { 
      return { type: "label", id: selectedNode.nodeId }; 
    }
    var selectedLink = _.find(getLinks(), function (link) {    
      return link.containsPoint(x, y);
    });
    if (selectedLink) {
      return { type: "link", nodeA: selectedLink.nodeA, nodeB: selectedLink.nodeB }; 
    }
    return null;
  }
  
  function snapNode(nodeId) {	
    var nodes = getNodes();
    var _node = _.find(nodes, function (node) { return node.nodeId === nodeId; });
    _.each(nodes, function (node) {    
      if (node.nodeId === nodeId) return;
  
      if (Math.abs(_node.x - node.x) < snapToPadding) {
        _node.x = node.x;
      }

      if (Math.abs(_node.y - node.y) < snapToPadding) {
        _node.y = node.y;
      }
    });
  }

  function removeNode(arr, index){
      if (!arr[index].isStartState) {
          arr.splice(index--, 1);
      }
  }
  
  function fsm_init(canvas_name, input_variables, output_variables, submittedAnswer) {
    answer = submittedAnswer
    // console.log(JSON.stringify(arguments));
    canvas = document.getElementById(canvas_name);
    linkCharSet = input_variables + "()*+'1";
    outputVariables = output_variables;

    active = true;
    draw();
    
    canvas.onmousedown = function(e) {
      if (!active) { return; }
      var mouse = crossBrowserRelativeMousePos(e);
      selectedObject = selectObject(mouse.x, mouse.y);
      movingObject = false;
    
      if (!shift && selectedObject != null) {
        movingObject = true;
        deltaMouseX = deltaMouseY = 0;
	var _selectedObject = getSelectedObject();
	if (_selectedObject.setMouseStart) {
          _selectedObject.setMouseStart(mouse.x, mouse.y);
        }
        resetCaret();
      } else if (shift && selectedObject != null && selectedObject.type === "node") {
        currentLink = new SelfLink(selectedObject.id, mouse);
      }
    
      draw("updated");
    
      if (canvasHasFocus()) {
        // disable drag-and-drop only if the canvas is already focused
        return false;
      } else {
        // otherwise, let the browser switch the focus away from wherever it was
        resetCaret();
        return true;
      }
    };
    
    canvas.ondblclick = function(e) {
      if (!active) { return; }
      var mouse = crossBrowserRelativeMousePos(e);
      selectedObject = selectObject(mouse.x, mouse.y);
    
      if (selectedObject === null) {
        var newNode = new Node(mouse.x, mouse.y);
        getNodes().push(newNode);
	selectedObject = { type: "node", id: newNode.nodeId }; 
        resetCaret();
        draw("updated");
      }
    };
    
    canvas.onmousemove = function(e) {
      if (!active) { return; }
      var mouse = crossBrowserRelativeMousePos(e);
    
      if ((currentLink != null) &&
          (selectedObject !== null) && (selectedObject.type === "node")) {

        var targetNode = selectObject(mouse.x, mouse.y);
        if (targetNode && targetNode.type === "node") {
          if (targetNode.id == selectedObject.id) {
            currentLink = new SelfLink(selectedObject.id, mouse);
          } else {
            currentLink = new Link(selectedObject.id, targetNode.id);
          }
        } else {
          currentLink = new TemporaryLink(getSelectedObject().closestPointOnCircle(mouse.x, mouse.y), mouse);
        }
        draw("updated");
      }
    
      if (movingObject) {
	getSelectedObject().setAnchorPoint(mouse.x, mouse.y);
        if (selectedObject.type === "node") {
          snapNode(selectedObject.id);
        }
        draw("updated");
      }
    };
    
    canvas.onmouseup = function(e) {
      if (!active) { return; }
      movingObject = false;
    
      if (currentLink != null) {
        if (!(currentLink instanceof TemporaryLink)) {
          selectedObject = { type: "link", nodeA: currentLink.nodeA, nodeB: currentLink.nodeB }; 

          var exists = false;
	  _.each(getLinks(), function (link) {
            if (link.nodeA == currentLink.nodeA && link.nodeB == currentLink.nodeB)
            	exists = true;
          });
          if (!exists)
            getLinks().push(currentLink);
          resetCaret();
        }
        currentLink = null;
        draw("updated");
      }
    };
  };
  
  var shift = false;
  
  document.onkeydown = function(e) {
    var key = crossBrowserKey(e);
  
    if (key == 16) {
      shift = true;
    } else if (!canvasHasFocus()) {
      // don't read keystrokes when other things have focus
      return true;
    } else if (active && (selectedObject != null)) {

      var _selectedObject = getSelectedObject();

      if (!shift && (key == 8)) { // backspace key
	if (selectedObject.type === "label") {
          if (_selectedObject.label.length > 0) {
            _selectedObject.label = _selectedObject.label.substr(0, _selectedObject.label.length - 1);
          }
        } else {
          if (_selectedObject.text.length > 0) {
            _selectedObject.text = _selectedObject.text.substr(0, _selectedObject.text.length - 1);
          }
        }
        resetCaret();
        draw("updated");
      } 

      if (shift && (key == 8 || key == 46) && !_selectedObject.isStartState) { // delete key
        var _links = getLinks();
        if (selectedObject.type === "node") {
	  var _nodes = getNodes();
          for (var i = 0; i < _nodes.length; i++) {  // remove the node
            if (_nodes[i] == _selectedObject) {
              removeNode(nodes, i--);  
              break;
            }
          }
          for (var i = 0; i < _links.length; i++) {  // remove connected edges
    	    var link = _links[i];
            if (link.nodeA === selectedObject.id || link.nodeB === selectedObject.id) {
              _links.splice(i--, 1);
            }
          }
        } else if (selectedObject.type === "link") {
          for (var i = 0; i < _links.length; i++) {
  	  var link = _links[i];
            if ((link.nodeA === selectedObject.nodeA) && (link.nodeB === selectedObject.nodeB)) {
              _links.splice(i--, 1);
            }
          }
        }
        selectedObject = null;
        draw("updated");
      }
    }
  
    // backspace is a shortcut for the back button, but do NOT want to change pages
    if (key == 8) return false;
  };
  
  document.onkeyup = function(e) {
    var key = crossBrowserKey(e);
  
    if (key == 16) {
      shift = false;
    }
  };
  
  document.onkeypress = function(e) {
    // don't read keystrokes when other things have focus
    var key = crossBrowserKey(e);
    if (!canvasHasFocus()) {
      // don't read keystrokes when other things have focus
      return true;
    } else if (active && 
               (key >= 0x20 && key <= 0x7E && !e.metaKey && !e.altKey && !e.ctrlKey && selectedObject != null)) { 
      if (selectedObject.type === "label") {
        getSelectedObject().labelKeypress(key);
      } else {
        getSelectedObject().keypress(key);
      }
      resetCaret();
      draw("updated");
  
      // don't let keys do their actions (like space scrolls down the page)
      return false;
    } else if (key == 8) {
      // backspace is a shortcut for the back button, but do NOT want to change pages
      return false;
    }
  };
  
  function crossBrowserKey(e) {
    e = e || window.event;
    return e.which || e.keyCode;
  }
  
  function crossBrowserElementPos(e) {
    e = e || window.event;
    var obj = e.target || e.srcElement;
    var x = 0, y = 0;
    while(obj.offsetParent) {
      x += obj.offsetLeft;
      y += obj.offsetTop;
      obj = obj.offsetParent;
    }
    return { 'x': x, 'y': y };
  }
  
  function crossBrowserMousePos(e) {
    e = e || window.event;
    return {
      'x': e.pageX || e.clientX + document.body.scrollLeft + document.documentElement.scrollLeft,
      'y': e.pageY || e.clientY + document.body.scrollTop + document.documentElement.scrollTop
    };
  }
  
  function crossBrowserRelativeMousePos(e) {
    var element = crossBrowserElementPos(e);
    var mouse = crossBrowserMousePos(e);
    return {
      'x': mouse.x - element.x,
      'y': mouse.y - element.y
    };
  }
  
  function output(text) {
    var element = document.getElementById('output');
    element.style.display = 'block';
    element.value = text;
  }
  
  function det(a, b, c, d, e, f, g, h, i) {
    return a*e*i + b*f*g + c*d*h - a*f*h - b*d*i - c*e*g;
  }
  
  function circleFromThreePoints(x1, y1, x2, y2, x3, y3) {
    var a = det(x1, y1, 1, x2, y2, 1, x3, y3, 1);
    var bx = -det(x1*x1 + y1*y1, y1, 1, x2*x2 + y2*y2, y2, 1, x3*x3 + y3*y3, y3, 1);
    var by = det(x1*x1 + y1*y1, x1, 1, x2*x2 + y2*y2, x2, 1, x3*x3 + y3*y3, x3, 1);
    var c = -det(x1*x1 + y1*y1, x1, y1, x2*x2 + y2*y2, x2, y2, x3*x3 + y3*y3, x3, y3);
    return {
      'x': -bx / (2*a),
      'y': -by / (2*a),
      'radius': Math.sqrt(bx*bx + by*by - 4*a*c) / (2*Math.abs(a))
    };
  }
  
  function fixed(number, digits) {
    return number.toFixed(digits).replace(/0+$/, '').replace(/\.$/, '');
  }
  
  function exportTransitions() {
  //   var fsm = {}; 
  //   for (var i = 0 ; i < nodes.length ; i ++) {
  //     var node = nodes[i];
  //     node.nodeId = i;
  //     var outputs = {};
  //     var text = node.text;
  //     while (text.length >= 3) {
  //         outputs[text[0]] = parseInt(text[2]); 
  // 	  text = text.slice(3);
  //     }
  //     fsm[i] = { transitions: [], outputs: outputs };
  //   }
  //   for (var i = 0 ; i < links.length ; i ++) {
  //     var link = links[i];
  //     var string = link.text;
  //     fsm[link.nodeA].transitions.push([string, link.nodeB]);
  //   }
  //   for (var i in fsm) {
  //     if (fsm[i].transitions.length === 0) {
  //       return null;
  //     }
  //   }
  //   var fsm_obj = {fsm: fsm, nodeID: nodeId, nodes: nodes, links: links};
  //   return JSON.stringify(fsm_obj);
  }

  return {
    deactivate: function() { active = false; clearInterval(caretTimer); caretVisible = false; selectedObject = null; },
    draw: draw,
    init: fsm_init,
    registerExportCallback: registerExportCallback,
  };
});
