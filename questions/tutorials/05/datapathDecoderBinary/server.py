import random

def generate(data):
    size = random.randint(0,1)
    if size == 1:
        enable = random.randint(0, 3)
        addr0 = random.randint(0, 1)
        addr1 = random.randint(0, 1)
        addr = 2*addr1 + addr0

        if enable > 0:
            enable = 1

        bit_addr = "2'b" + str(addr1) + str(addr0)

        data["correct_answers"]["output0"] = '0'
        data["correct_answers"]["output1"] = '0' 
        data["correct_answers"]["output2"] = '0'
        data["correct_answers"]["output3"] = '0' 

        if enable == 1:
            data["correct_answers"][f"output{addr}"] = '1'

        data['params']['prompt'] = f'''<pl-overlay width="750" height="300">
  <pl-location left="260" top="128">
    {bit_addr}
  </pl-location>

  <pl-location left="370" top="270">
    {enable}
  </pl-location>

  <pl-background>
    <pl-figure file-name="decoder4.png" directory="clientFilesQuestion" alt="The binary decoder takes a two bit input ({bit_addr}) and an enable bit ({enable}). It has a four-bit output."></pl-figure>
  </pl-background>

  <pl-location left="470" top="50">
    <pl-string-embed answers-name="output0" size="25" placeholder="?" remove-spaces="true" show-help-text="False"></pl-string-embed>
  </pl-location>

  <pl-location left="470" top="95">
    <pl-string-embed answers-name="output1" size="25" placeholder="?" remove-spaces="true" show-help-text="False"></pl-string-embed>
  </pl-location>

  <pl-location left="470" top="140">
    <pl-string-embed answers-name="output2" size="25" placeholder="?" remove-spaces="true" show-help-text="False"></pl-string-embed>
  </pl-location>

  <pl-location left="470" top="185">
    <pl-string-embed answers-name="output3" size="25" placeholder="?" remove-spaces="true" show-help-text="False"></pl-string-embed>
  </pl-location>
</pl-overlay>
'''

    else:
        enable = random.randint(0, 3)
        addr = random.randint(0, 1)
        if enable > 0:
            enable = 1

        bit_addr = "1'b" + str(addr)

        data["correct_answers"]["output0"] = '0'
        data["correct_answers"]["output1"] = '0' 

        if enable == 1:
            data["correct_answers"][f"output{addr}"] = '1'

        data['params']['prompt'] = f'''<pl-overlay width="750" height="250">
  <pl-background>
    <pl-figure file-name="decoder2.png" directory="clientFilesQuestion" alt="The binary decoder takes an one bit input ({bit_addr}) and an enable bit ({enable}). It has a two-bit output."></pl-figure>
  </pl-background>

  <pl-location left="260" top="79">
    {bit_addr}
  </pl-location>

  <pl-location left="370" top="212">
    {enable}
  </pl-location>

  <pl-location left="470" top="40">
    <pl-string-embed answers-name="output0" size="25" placeholder="?" remove-spaces="true" show-help-text="False"></pl-string-embed>
  </pl-location>

  <pl-location left="470" top="110">
    <pl-string-embed answers-name="output1" size="25" placeholder="?" remove-spaces="true" show-help-text="False"></pl-string-embed>
  </pl-location>
</pl-overlay>
'''
