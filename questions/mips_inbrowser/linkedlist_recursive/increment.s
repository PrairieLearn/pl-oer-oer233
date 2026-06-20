# Example solution is helpful for debugging your question
.globl  increment
increment: # handle base case
	bne $a0, $zero, ri_recursive
	jr $ra
ri_recursive: # handle recursive case
	sub $sp, $sp, 4 # allocate stack
	sw $ra, 0($sp) # save $ra to stack
	lw $t0, 0($a0) # perform increments
	lw $t1, 0($t0)
	add $t1, $t1, $a1
	sw $t1, 0($t0)
	lw $a0, 4($a0) # calculate recursive argument(s)
	jal increment
	lw $ra, 0($sp) # restore $ra from stack
	add $sp, $sp, 4 # deallocate stack
	jr $ra