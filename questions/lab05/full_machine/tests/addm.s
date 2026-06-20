.data
array:	.word 127

.text
main:
	la		$6, array
	addm	$31, $6, $3
