.text
.globl	linearize               # -- Begin function linearize
linearize:                              # @linearize
.set	noat
	beqz	$a0, BB0_5
	addiu	$v0, $zero, 16
BB0_2:                                 # =>This Loop Header: Depth=1
                                        #     Child Loop BB0_3 Depth 2
	addiu	$v1, $a0, 4
	addiu	$a2, $zero, 0
BB0_3:                                 #   Parent Loop BB0_2 Depth=1
                                        # =>  This Inner Loop Header: Depth=2
	addu	$at, $a1, $a2
	addu	$a3, $v1, $a2
	lw	$a3, 0($a3)
	sw	$a3, 0($at)
	addiu	$a2, $a2, 4
	bne	$a2, $v0, BB0_3
	lw	$a0, 0($a0)
	addiu	$a1, $a1, 16
	bnez	$a0, BB0_2
BB0_5:
	addiu	$v0, $zero, 0
	jr	$ra
.set	at
                                        # -- End function

