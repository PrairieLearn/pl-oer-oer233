.text
main:
	beq	$2, $0, dont_skip
	li	$17, 17

dont_skip:
	beq	$10, $0, skip
	nop				# will cause test bench to terminate

skip:
	li	$16, 16
