import random 
import string
import math

def generate(data): 

  #description, sets, addr, tabledata  
  hex_bits = ['0','1','2','3','4','5','6','7','8','9','A','B','C','D','E','F']
  v_addr_hex_bits = 8  # 32-bit virtual address
  p_addr_hex_bits = 7  # 28-bit virtual address
  rows_per = 5

  page_offset_hex_bits = random.randint(3,4)
  page_offset_bits = page_offset_hex_bits * 4
  page_size = 2**page_offset_bits

  data["params"]["page_size"] = str(2**(page_offset_bits - 10))

  #Generate 28-bit PTBRs
  ptbr0 = ''
  ptbr1 = ''
  for x in range(v_addr_hex_bits - page_offset_hex_bits):
    ptbr0 = ptbr0 + '0'
    ptbr1 = ptbr1 + '0'
  for x in range(p_addr_hex_bits - (v_addr_hex_bits - page_offset_hex_bits)):
    ptbr0 = random.choice(hex_bits) + ptbr0
    ptbr1 = random.choice(hex_bits) + ptbr1
  data["params"]["ptbr1"] = '0x' + ptbr0
  data["params"]["ptbr2"] = '0x' + ptbr1

  #Generate 32-bit virtual address
  v_addr = ''
  for x in range(v_addr_hex_bits):
    v_addr = v_addr + random.choice(hex_bits)
  data["params"]["virtualaddress"] = '0x' + v_addr

  #choose which ptbr
  processnum = random.randint(0,1)
  data["params"]["processnum"] = processnum + 1

#  PPN = ''
#  for x in range(p_addr_hex_bits - page_offset_hex_bits):
#    PPN = PPN + random.choice(hex_bits)

#  data["correct_answers"]["p_addr"] = '0x' + PPN + v_addr[v_addr_hex_bits - page_offset_hex_bits:]

  PPN_choice = random.randint(0,rows_per-1)
  ptbr0_int = int(ptbr0,16)
  ptbr1_int = int(ptbr1,16)
  v_addr_int = int(v_addr[:v_addr_hex_bits - page_offset_hex_bits],16)

  page_table_0 = ptbr0_int - PPN_choice + v_addr_int
  page_table_1 = ptbr1_int - PPN_choice + v_addr_int

  table_dict = {}
  tabledata = []
  for x in range(rows_per):
    PPN = ''
    for y in range(p_addr_hex_bits - page_offset_hex_bits):
      PPN = PPN + random.choice(hex_bits)
    page_table = format(page_table_0 + x,'07x')
    temp = random.randint(0,3)
    if temp == 0:
      valid = 0
    else:
      valid = 1

    if x == PPN_choice and processnum == 0:
      if valid == 0:
        data["correct_answers"]["p_addr"] = "page fault"
      else:
        data["correct_answers"]["p_addr"] = '0x' + PPN + v_addr[v_addr_hex_bits - page_offset_hex_bits:]
    table_dict = {"page": page_table.upper(), "PPN": PPN, "valid": valid}
    tabledata.append(table_dict)
  for x in range(rows_per):
    PPN = ''
    for y in range(p_addr_hex_bits - page_offset_hex_bits):
      PPN = PPN + random.choice(hex_bits)
    page_table = format(page_table_1 + x,'07x')
    temp = random.randint(0,3)
    if temp == 0:
      valid = 0
    else:
      valid = 1

    if x == PPN_choice and processnum == 1:
      if valid == 0:
        data["correct_answers"]["p_addr"] = "page fault"
      else:
        data["correct_answers"]["p_addr"] = '0x' + PPN + v_addr[v_addr_hex_bits - page_offset_hex_bits:]
    table_dict = {"page": page_table.upper(), "PPN": PPN, "valid": valid}
    tabledata.append(table_dict)

  bedbug = ''
  for x in range(2*rows_per):
    bedbug = bedbug + tabledata[x]["page"] + '   ' + tabledata[x]["PPN"] + '   ' + str(tabledata[x]["valid"]) + '\n'

#  data["params"]["tabledata"] = bedbug


  html_table='<tr>'+\
             '<th style = "text-align:center">Base + VPN</th>'+\
             '<th style = "text-align:center">PPN</th>'+\
             '<th style = "text-align:center">Valid</th></tr>'
  
  for a in range(rows_per):
    html_table = html_table + '<tr><td style = "text-align:center"> 0x'+ tabledata[a]["page"] + '</td>' + \
          '<td style = "text-align:center"> 0x'+ tabledata[a]["PPN"] + '</td>' + \
          '<td style = "text-align:center">'+ str(tabledata[a]["valid"]) + '</td></tr>'

  html_table = html_table + '<tr><td style = "text-align:center">...</td>' + \
        '<td style = "text-align:center">...</td>' + \
        '<td style = "text-align:center">...</td></tr>'


  for a in range(rows_per, 2*rows_per):
    html_table = html_table + '<tr><td style = "text-align:center"> 0x'+ tabledata[a]["page"] + '</td>' + \
          '<td style = "text-align:center"> 0x'+ tabledata[a]["PPN"] + '</td>' + \
          '<td style = "text-align:center">'+ str(tabledata[a]["valid"]) + '</td></tr>'

#  data["params"]["size"] = addr_size
#  data["params"]["sets"] = cache_sets 
  data["params"]["tabledata"] = html_table

  return data