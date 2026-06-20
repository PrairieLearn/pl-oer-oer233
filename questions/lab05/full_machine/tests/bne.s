.text
main:
	bne	$10, $0, dont_skip
	li	$17, 17

dont_skip:
	bne	$2, $0, skip
	nop				# will cause test bench to terminate

skip:
	li	$16, 16
