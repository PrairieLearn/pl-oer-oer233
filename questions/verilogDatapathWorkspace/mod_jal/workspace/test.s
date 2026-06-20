# feel free to add or change any of the test cases to compile

.text
main:
   addi  $7, $0, -50        # $7  =   -50 (0xffffffce)
   ori   $6, $0, 100        # $6  =   100 (0x64)
   jal   skip1              # $31 =   0x0000000C
   xor   $8, $7, $6         # skip
skip1:                      # mem address = 0x00400010
   add   $9, $0, $31        # $9  =   0x0000000C
   jal   skip2              # 31  =   0x00400018
   xori  $10, $0, 0xaaaa    # skip
skip2:
   sub   $11, $31, $9       # 11 =    0x0040000C