# feel free to add or change any of the test cases to compile

.text
main:
   addi  $7, $0, -50        # $7  =   -50 (0xffffffce)
   ori   $6, $0, 100        # $6  =   100 (0x64)
   blez  $7, skip1
   xor   $8, $7, $6         # skip
skip1:
   blez  $6, dont_skip1
   xori  $9, $0, 0xaaaa     # $9  =   43690 (0xaaaa)
dont_skip1:
   blez  $0, skip2
   nor   $10, $6, $7        # skip
skip2:
   bgtz  $0, dont_skip2
   sub   $11, $0, $7        # $11 =   50 (0x32) 
dont_skip2:
   bgtz  $7, dont_skip3
   or    $12, $0, $6        # $12 =   100 (0x64)
dont_skip3:
   bgtz  $6, skip3
   and   $13, $0, $7        # skip
skip3:
   nop                      # no operation (do nothing)