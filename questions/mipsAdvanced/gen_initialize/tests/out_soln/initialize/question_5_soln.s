.text
.globl	initialize              # -- Begin function initialize
initialize:                             # @initialize
.set	noat
	addiu	$sp, $sp, -32
	sw	$ra, 28($sp)            # 4-byte Folded Spill
	sw	$s1, 24($sp)            # 4-byte Folded Spill
	sw	$s0, 20($sp)            # 4-byte Folded Spill
	move	$s0, $a1
	move	$s1, $a0
	beqz	$s1, BB0_6
BB0_1:                                 # =>This Inner Loop Header: Depth=1
	lw	$v0, 8($s1)
	beqz	$v0, BB0_3
	sw	$s0, 0($v0)
BB0_3:                                 #   in Loop: Header=BB0_1 Depth=1
	lw	$a0, 0($s1)
	beqz	$a0, BB0_5
	move	$a1, $s0
	jal	initialize
BB0_5:                                 #   in Loop: Header=BB0_1 Depth=1
	lw	$s1, 4($s1)
	bnez	$s1, BB0_1
BB0_6:
	lw	$s0, 20($sp)            # 4-byte Folded Reload
	lw	$s1, 24($sp)            # 4-byte Folded Reload
	lw	$ra, 28($sp)            # 4-byte Folded Reload
	addiu	$sp, $sp, 32
	jr	$ra
.set	at
                                        # -- End function

