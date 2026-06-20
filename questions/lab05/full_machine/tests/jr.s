.text
main:
	jr	$9	# pre-populated by test bench
	nop		# will cause test bench to terminate

skip:			# jr target
	li	$16, 16
