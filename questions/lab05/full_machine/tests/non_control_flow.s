.data
array:	.word 127 0xbaadf00d 0

.text
main:
	add	$10, $2, $3
	addu $31, $2, $3
	sub	$11, $2, $3
	and	$12, $2, $4
	or	$13, $4, $5
	nor	$14, $0, $0
	xor	$15, $2, $5
	addi	$16, $3, -1
	addiu	$25, $2, 5
	andi	$17, $4, 0x0f
	ori	$18, $5, 0xf0
	xori	$19, $2, 0x7fff

	lui	$20, 0xdead
	slt	$21, $4, $5
	slt	$22, $5, $5
	slt	$23, $5, $4
	lbu	$24, 4($6)
	# lbu	$25, 5($6)
	lbu	$26, 6($6)
	lbu	$27, 7($6)
	lw	$28, 4($6)
	sw	$2, 4($6)
	lw	$29, 4($6)
	sb	$2, 8($6)
	sb	$3, 9($6)
	sb	$4, 10($6)
	sb	$5, 11($6)
	lw	$30, 8($6)

	slt	$9, $8, $7
	slt	$8, $7, $8
