.text
.globl	encrypt               # -- Begin function encrypt
encrypt:                              # @encrypt
   li    $t5, 4               
   and   $t0, $a3, 3          # length % 4
   sub   $t0, $t5, $t0        # 4 - (length % 4)
   add   $t0, $t0, $a3        # length + 4 - (length % 4)
   li    $t1, 0               # i = 0
first_for:
   bge   $t1, $a3, first_for_done
   and   $t2, $t1, 3          # i % 4
   add   $t3, $a2, $t2        # & key[i % 4]
   lb    $t3, 0($t3)          # key [i % 4]
   lb    $t4, 0($a0)          # src[i]
   xor   $t4, $t4, $t3        # src[i] ^ key[i % 4]
   sb    $t4, 0($a1)          # dst[i]
   add   $a0, $a0, 1          # increment src[i]
   add   $a1, $a1, 1          # increment dst[i]
   add   $t1, $t1, 1          # i ++
   j     first_for
first_for_done:
second_for:
   bge   $t1, $t0, second_for_done
   and   $t2, $t1, 3          # i % 4
   add   $t3, $a2, $t2        # & key[i % 4]
   lb    $t3, 0($t3)          # key [i % 4]
   sb    $t3, 0($a1)          # dst[i]
   add   $a1, $a1, 1          # increment dst[i]
   add   $t1, $t1, 1          # i ++
   j     second_for
second_for_done:
   jr    $ra
                                        # -- End function
