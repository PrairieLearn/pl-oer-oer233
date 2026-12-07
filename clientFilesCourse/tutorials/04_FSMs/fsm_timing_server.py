def generate(data):

  wave ='''{"signal": [
{"name": ["tspan", {"class": "h4"}, "clk"],  "wave": "P........"},
{"name": "reset",  "wave": "10................", "period": 0.5},
{"name": "i", "wave": "01.01.010....1.0..", "period": 0.5},
{ "name": "State",  "wave": "=.==.====", "data": ["Seen -", "Seen 0", "Seen -", "Seen 0", "Seen 00", "Seen 001", "Seen 0"]},
{ "name": "o",  "wave": "0......10"},
],  "config" : {"hscale":1.5}, "head": {"tick": 0} }
'''

  data["params"]["waveform"] = wave

  print(wave)
    
