.data
array:	.word	5	1	-1	label	label2

# every register starts holding the address of "array"
#
# this is a cheat so that we don't need to implement addi and lui in
# our machine.

.text
main:   
	lw	$2,  0($20)	# $2 = 5	(0x5)
	lw	$3,  4($20)	# $3 = 1	(0x1)
	add	$4, $0, $0
	lw	$5, 12($20)	# $5 = label

label:	add	$4, $4, $3
	loop	$2, $5	

	add	$6, $4, $0

	lw	$7,  8($20)	# $7 = -1
	lw	$8, 16($20)	# $8 = label2
label2:	add	$6, $6, $3
	loop	$7, $8

	add	$9, $7, $0	
