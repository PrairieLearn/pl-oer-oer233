.text
isPalindrome:
   blt $a0, $a1, isPal_recurse_elif  #branch to recursive case
#handle 1st base case
   li  $v0, 1
   jr  $ra
isPal_recurse_elif:
   lb  $t0, 0($a0)
   lb  $t1, 0($a1)
   bne $t0, $t1, isPal_base_else  #branch to else
   
   sub $sp, $sp, 4              #allocate stack
   sw  $ra, 0($sp)              #save return address to stack
   
   add $a0, $a0, 1              #calculate arguments
   sub $a1, $a1, 1
   jal isPalindrome                    #call recursion
   
   lw  $ra, 0($sp)              #restore return address from stack
   add $sp, $sp, 4              #deallocate stack
   jr  $ra                      #return recursive case
   
isPal_base_else:                #handle other base case
   li  $v0, 0                   #calculate return value
   jr $ra                       #return other base case








